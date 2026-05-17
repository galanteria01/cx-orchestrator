from app.sse import to_sse


def test_to_sse_format() -> None:
    payload = to_sse({"type": "status", "label": "ok"})
    assert payload.startswith("data: ")

