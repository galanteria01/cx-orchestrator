import json
from typing import Any, AsyncGenerator

RESPONSE_NODES = {"smalltalk", "kb", "billing", "escalation"}


def to_sse(data: dict[str, Any]) -> str:
    return f"data: {json.dumps(data, default=str)}\n\n"


def _chunk_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                text = item.get("text")
                if isinstance(text, str):
                    parts.append(text)
        return "".join(parts)
    return ""


async def stream_graph_events(graph, payload: dict[str, Any], config: dict[str, Any]) -> AsyncGenerator[str, None]:
    async for event in graph.astream_events(payload, config=config, version="v2"):
        kind = event.get("event", "")
        node = event.get("metadata", {}).get("langgraph_node")
        if kind == "on_chain_start":
            current = node or event.get("name", "node")
            yield to_sse({"type": "status", "node": current, "label": f"{current} started"})
        elif kind == "on_chat_model_stream":
            # Do not expose manager/router JSON token stream to customers.
            if node not in RESPONSE_NODES:
                continue
            chunk = event.get("data", {}).get("chunk")
            text = _chunk_text(getattr(chunk, "content", ""))
            if text:
                yield to_sse({"type": "token", "text": text})
        elif kind == "on_tool_start":
            yield to_sse({"type": "tool", "name": event.get("name", "tool"), "phase": "start"})
        elif kind == "on_tool_end":
            yield to_sse({"type": "tool", "name": event.get("name", "tool"), "phase": "end"})

