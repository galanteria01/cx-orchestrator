import json
from typing import Any

from app.agents.base import BaseAgent
from app.state import GraphState, Route


class ManagerAgent(BaseAgent):
    name = "Manager"
    prompt_name = "manager"

    async def run(self, state: GraphState) -> dict[str, Any]:
        last = state["messages"][-1].content if state.get("messages") else ""
        chain = self.prompt | self.llm.bind(format="json")
        response = await chain.ainvoke({"input": last})
        parsed: dict[str, Any]
        try:
            parsed = json.loads(response.content)
        except Exception:
            parsed = {"route": "kb", "reason": "fallback parser"}
        route = parsed.get("route", "kb")
        if route not in {"sentiment", "kb", "billing", "escalation", "smalltalk", "END"}:
            route = "kb"
        # Ensure we always reach a responder node for UI-visible output.
        if route == "END":
            route = "kb"
        return {
            "route": route,
            "route_reason": parsed.get("reason", ""),
        }


def decide_route(state: GraphState) -> Route:
    return state.get("route", "kb")

