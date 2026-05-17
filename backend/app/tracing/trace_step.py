from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


class TraceStep(BaseModel):
    step: int
    node: str
    agent: str
    kind: Literal["agent", "tool", "llm", "retrieval"]
    name: str
    input_summary: str
    output_summary: str
    started_at: datetime
    duration_ms: int = Field(ge=0)
    metadata: dict[str, Any] = Field(default_factory=dict)

