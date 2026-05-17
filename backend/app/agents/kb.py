from langchain_core.messages import AIMessage

from app.agents.base import BaseAgent
from app.rag.retriever import retrieve
from app.state import GraphState


class KBAgent(BaseAgent):
    name = "KnowledgeBase"
    prompt_name = "kb"

    async def run(self, state: GraphState) -> dict:
        last = state["messages"][-1].content if state.get("messages") else ""
        docs = retrieve(last)
        context = "\n\n".join(
            [f"[{doc.metadata.get('source', 'kb')}]\n{doc.page_content}" for doc in docs]
        )
        chain = self.prompt | self.llm
        response = await chain.ainvoke({"input": last, "context": context})
        return {
            "messages": [AIMessage(content=str(response.content))],
            "kb_hits": [{"source": d.metadata.get("source", "kb")} for d in docs],
            "route": "END",
        }

