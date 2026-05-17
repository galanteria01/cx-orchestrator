from langchain_ollama import ChatOllama

from app.config import Settings


def get_llm(settings: Settings, callbacks: list | None = None) -> ChatOllama:
    return ChatOllama(
        model=settings.ollama_model,
        base_url=settings.ollama_host,
        temperature=0.2,
        streaming=True,
        callbacks=callbacks or [],
    )

