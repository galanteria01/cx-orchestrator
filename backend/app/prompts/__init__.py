from functools import lru_cache
from pathlib import Path

from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate

PROMPTS_DIR = Path(__file__).parent


def _read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


@lru_cache
def load_prompt(name: str) -> ChatPromptTemplate:
    system_path = PROMPTS_DIR / f"{name}.system.md"
    user_path = PROMPTS_DIR / f"{name}.user.md"
    system_text = _read_file(system_path)
    user_text = _read_file(user_path) if user_path.exists() else "{input}"
    return ChatPromptTemplate.from_messages(
        [
            SystemMessage(content=system_text),
            ("human", user_text),
        ]
    )

