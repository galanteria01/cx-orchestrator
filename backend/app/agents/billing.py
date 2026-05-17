from langchain_core.messages import AIMessage

from app.agents.base import BaseAgent
from app.state import GraphState
from app.tools.billing_tools import get_invoice, issue_refund


class BillingAgent(BaseAgent):
    name = "Billing"
    prompt_name = "billing"

    async def run(self, state: GraphState) -> dict:
        user_id = state.get("user_id", "guest")
        invoice = get_invoice.invoke({"user_id": user_id})
        refund = issue_refund.invoke({"user_id": user_id, "invoice_id": invoice["invoice_id"]})
        chain = self.prompt | self.llm
        response = await chain.ainvoke(
            {
                "input": state["messages"][-1].content if state.get("messages") else "",
                "invoice": invoice,
                "refund": refund,
            }
        )
        return {"messages": [AIMessage(content=str(response.content))], "route": "END"}

