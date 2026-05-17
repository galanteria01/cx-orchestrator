from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from app.config import get_settings
from app.rag.ingest import ensure_faiss_index


def retrieve(query: str, k: int = 4) -> list:
    ensure_faiss_index()
    settings = get_settings()
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    store = FAISS.load_local(
        str(settings.faiss_dir), embeddings=embeddings, allow_dangerous_deserialization=True
    )
    return store.similarity_search(query, k=k)

