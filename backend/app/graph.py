from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from app.agents.billing import BillingAgent
from app.agents.escalation import EscalationAgent
from app.agents.kb import KBAgent
from app.agents.manager import ManagerAgent, decide_route
from app.agents.sentiment import SentimentAgent
from app.agents.smalltalk import SmalltalkAgent
from app.llm import get_llm
from app.state import GraphState
from app.tracing.recorder import traced_node


def build_graph(settings, callbacks=None):
    llm = get_llm(settings, callbacks=callbacks)
    manager = ManagerAgent(llm)
    sentiment = SentimentAgent(llm)
    kb = KBAgent(llm)
    billing = BillingAgent(llm)
    escalation = EscalationAgent(llm)
    smalltalk = SmalltalkAgent(llm)

    workflow = StateGraph(GraphState)
    workflow.add_node("manager", traced_node("manager", "Manager")(manager.run))
    workflow.add_node("sentiment", traced_node("sentiment", "Sentiment")(sentiment.run))
    workflow.add_node("kb", traced_node("kb", "KnowledgeBase")(kb.run))
    workflow.add_node("billing", traced_node("billing", "Billing")(billing.run))
    workflow.add_node("escalation", traced_node("escalation", "Escalation")(escalation.run))
    workflow.add_node("smalltalk", traced_node("smalltalk", "Smalltalk")(smalltalk.run))

    workflow.add_edge(START, "manager")
    workflow.add_conditional_edges(
        "manager",
        decide_route,
        {
            "sentiment": "sentiment",
            "kb": "kb",
            "billing": "billing",
            "escalation": "escalation",
            "smalltalk": "smalltalk",
            "END": END,
        },
    )
    workflow.add_edge("sentiment", END)
    workflow.add_edge("kb", END)
    workflow.add_edge("billing", END)
    workflow.add_edge("escalation", END)
    workflow.add_edge("smalltalk", END)

    return workflow.compile(checkpointer=MemorySaver())

