from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from app.config import get_settings


def ensure_faiss_index() -> None:
    settings = get_settings()
    faiss_dir = settings.faiss_dir
    faiss_dir.mkdir(parents=True, exist_ok=True)
    index_file = faiss_dir / "index.faiss"
    if index_file.exists():
        return

    kb_dir: Path = settings.kb_dir
    loader = DirectoryLoader(str(kb_dir), glob="*.md", loader_cls=TextLoader)
    docs = loader.load()
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    store = FAISS.from_documents(docs, embeddings)
    store.save_local(str(faiss_dir))

