from datetime import UTC, datetime
from time import perf_counter
from typing import Any, Callable

from app.tracing.trace_step import TraceStep


def add_trace_step(
    state: dict[str, Any],
    *,
    node: str,
    agent: str,
    kind: str,
    name: str,
    input_summary: str,
    output_summary: str,
    started_at: datetime,
    duration_ms: int,
    metadata: dict[str, Any] | None = None,
) -> TraceStep:
    trace_list = state.setdefault("trace", [])
    step = TraceStep(
        step=len(trace_list) + 1,
        node=node,
        agent=agent,
        kind=kind,  # type: ignore[arg-type]
        name=name,
        input_summary=input_summary,
        output_summary=output_summary,
        started_at=started_at,
        duration_ms=duration_ms,
        metadata=metadata or {},
    )
    trace_list.append(step.model_dump())
    return step


def traced_node(node: str, agent: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        async def wrapper(state: dict[str, Any], *args: Any, **kwargs: Any) -> dict[str, Any]:
            start_clock = perf_counter()
            start_time = datetime.now(UTC)
            result = await fn(state, *args, **kwargs)
            duration_ms = int((perf_counter() - start_clock) * 1000)
            add_trace_step(
                state=result if isinstance(result, dict) else state,
                node=node,
                agent=agent,
                kind="agent",
                name=node,
                input_summary="Agent node execution",
                output_summary="Node completed",
                started_at=start_time,
                duration_ms=duration_ms,
            )
            return result

        return wrapper

    return decorator

