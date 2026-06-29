from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database import get_db
from app.models import Document
from app.schemas import DocumentCreate, DocumentOut
from app.embeddings import embed
from app.tasks.celery_tasks import process_document

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("", response_model=DocumentOut)
def create_document(payload: DocumentCreate, db: Session = Depends(get_db)):
    doc = Document(
        title=payload.title,
        content=payload.content,
        embedding=embed(payload.content),
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc

@router.get("", response_model=list[DocumentOut])
def list_documents(db: Session = Depends(get_db)):
    return db.query(Document).order_by(Document.created_at.desc()).all()

@router.post("/{document_id}/process")
def trigger_processing(document_id: str):
    task = process_document.delay(document_id)
    return {"task_id": task.id, "status": "queued"}

class SearchQuery(BaseModel):
    query: str
    limit: int = 5

@router.post("/search")
def search_documents(payload: SearchQuery, db: Session = Depends(get_db)):
    vec = embed(payload.query)
    results = (
        db.query(Document)
        .order_by(Document.embedding.l2_distance(vec))
        .limit(payload.limit)
        .all()
    )
    return [{"id": str(d.id), "title": d.title} for d in results]
