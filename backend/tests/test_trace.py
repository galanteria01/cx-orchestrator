from datetime import UTC, datetime

from app.tracing.recorder import add_trace_step


def test_add_trace_step() -> None:
    state: dict = {"trace": []}
    add_trace_step(
        state,
        node="manager",
        agent="Manager",
        kind="agent",
        name="manager",
        input_summary="in",
        output_summary="out",
        started_at=datetime.now(UTC),
        duration_ms=1,
    )
    assert len(state["trace"]) == 1

