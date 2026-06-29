from sentence_transformers import SentenceTransformer

# Loaded once at import. First run downloads ~80MB of weights.
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed(text: str) -> list[float]:
    return model.encode(text).tolist()
