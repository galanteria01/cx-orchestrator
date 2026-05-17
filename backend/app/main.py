from contextlib import asynccontextmanager
from uuid import uuid4

import structlog
from fastapi import Depends, FastAPI
from fastapi.responses import StreamingResponse
from langchain_core.messages import AIMessage
from langchain_core.messages import HumanMessage
from pydantic import BaseModel
from structlog.contextvars import bind_contextvars

from app.config import Settings, get_settings
from app.graph import build_graph
from app.logging_setup import configure_logging, new_request_id, run_id_ctx, thread_id_ctx
from app.sse import stream_graph_events, to_sse
from app.tracing.langfuse_setup import get_langfuse_handler

logger = structlog.get_logger(__name__)


class ChatRequest(BaseModel):
    message: str
    thread_id: str | None = None
    user_id: str = "guest"


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    configure_logging(settings.log_level)
    handler = get_langfuse_handler(settings)
    callbacks = [handler] if handler else []
    app.state.graph = build_graph(settings=settings, callbacks=callbacks)
    yield


app = FastAPI(title="CX Orchestrator", lifespan=lifespan)


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat")
async def chat(req: ChatRequest, settings: Settings = Depends(get_settings)):
    graph = app.state.graph
    thread_id = req.thread_id or str(uuid4())
    request_id = new_request_id()
    run_id = str(uuid4())
    thread_id_ctx.set(thread_id)
    run_id_ctx.set(run_id)
    bind_contextvars(request_id=request_id, thread_id=thread_id, run_id=run_id)
    logger.info("chat_request_start")

    payload = {
        "messages": [HumanMessage(content=req.message)],
        "trace": [],
        "thread_id": thread_id,
        "user_id": req.user_id,
    }
    config = {"configurable": {"thread_id": thread_id}, "metadata": {"run_id": run_id}}

    async def event_generator():
        try:
            async for item in stream_graph_events(graph, payload, config):
                yield item
            state = await graph.aget_state(config)
            trace = state.values.get("trace", [])
            final_text = ""
            for message in reversed(state.values.get("messages", [])):
                if isinstance(message, AIMessage):
                    final_text = str(message.content)
                    break
                if isinstance(message, dict) and message.get("type") == "ai":
                    content = message.get("content", "")
                    if isinstance(content, str):
                        final_text = content
                    elif isinstance(content, list):
                        final_text = "".join(
                            part.get("text", "") for part in content if isinstance(part, dict)
                        )
                    break
            yield to_sse(
                {
                    "type": "done",
                    "trace": trace,
                    "trace_url": None,
                    "thread_id": thread_id,
                    "final_text": final_text,
                }
            )
        except Exception as exc:  # noqa: BLE001
            logger.exception("chat_request_error", error=str(exc))
            yield to_sse({"type": "error", "message": str(exc)})

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"},
    )


@app.get("/traces/{run_id}")
async def get_trace(run_id: str) -> dict[str, str]:
    return {"run_id": run_id, "note": "Use Langfuse UI for full trace tree when enabled."}

