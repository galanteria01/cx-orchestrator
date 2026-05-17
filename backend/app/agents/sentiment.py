from app.agents.base import BaseAgent
from app.state import GraphState


class SentimentAgent(BaseAgent):
    name = "Sentiment"
    prompt_name = "sentiment"

    async def run(self, state: GraphState) -> dict:
        last = state["messages"][-1].content if state.get("messages") else ""
        chain = self.prompt | self.llm
        response = await chain.ainvoke({"input": last})
        sentiment = str(response.content).strip().lower()
        route = "escalation" if "urgent" in sentiment or "angry" in sentiment else "END"
        return {"sentiment": sentiment, "route": route}

