from typing import Annotated, Literal, TypedDict

from langgraph.graph.message import add_messages

Route = Literal["sentiment", "kb", "billing", "escalation", "smalltalk", "END"]


class GraphState(TypedDict, total=False):
    messages: Annotated[list, add_messages]
    route: Route
    route_reason: str
    sentiment: str
    kb_hits: list[dict]
    ticket_id: str
    trace: list[dict]
    user_id: str
    thread_id: str

