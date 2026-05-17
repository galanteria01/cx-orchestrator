from langchain_core.messages import AIMessage

from app.agents.base import BaseAgent
from app.state import GraphState
from app.tools.tickets import create_ticket


class EscalationAgent(BaseAgent):
    name = "Escalation"
    prompt_name = "escalation"

    async def run(self, state: GraphState) -> dict:
        message = state["messages"][-1].content if state.get("messages") else ""
        ticket = create_ticket.invoke({"issue": message, "user_id": state.get("user_id", "guest")})
        chain = self.prompt | self.llm
        response = await chain.ainvoke({"input": message, "ticket_id": ticket["ticket_id"]})
        return {
            "messages": [AIMessage(content=str(response.content))],
            "ticket_id": ticket["ticket_id"],
            "route": "END",
        }

