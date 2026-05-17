from langchain_core.messages import AIMessage

from app.agents.base import BaseAgent
from app.state import GraphState


class SmalltalkAgent(BaseAgent):
    name = "Smalltalk"
    prompt_name = "smalltalk"

    async def run(self, state: GraphState) -> dict:
        message = state["messages"][-1].content if state.get("messages") else ""
        chain = self.prompt | self.llm
        response = await chain.ainvoke({"input": message})
        return {"messages": [AIMessage(content=str(response.content))], "route": "END"}

