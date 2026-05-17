from abc import ABC, abstractmethod
from typing import Any

from app.prompts import load_prompt
from app.state import GraphState


class BaseAgent(ABC):
    name: str
    prompt_name: str

    def __init__(self, llm: Any) -> None:
        self.llm = llm
        self.prompt = load_prompt(self.prompt_name)

    @abstractmethod
    async def run(self, state: GraphState) -> dict[str, Any]:
        raise NotImplementedError

