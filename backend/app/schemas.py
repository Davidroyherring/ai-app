from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class DocumentCreate(BaseModel):
    title: str
    content: str

class DocumentOut(BaseModel):
    id: UUID
    title: str
    content: str
    created_at: datetime
    class Config:
        from_attributes = True
