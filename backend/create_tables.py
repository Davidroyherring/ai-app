from sqlalchemy import text
from app.database import engine, Base
import app.models  # registers the models on Base

# Ensure pgvector is enabled before creating tables that use VECTOR columns
with engine.connect() as conn:
    conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))
    conn.commit()

Base.metadata.create_all(bind=engine)
print("Tables created.")
