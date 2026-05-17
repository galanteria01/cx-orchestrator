from app.agents.manager import decide_route


def test_decide_route_defaults_to_kb() -> None:
    assert decide_route({}) == "kb"

