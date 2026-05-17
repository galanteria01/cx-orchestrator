import json
from pathlib import Path
from uuid import uuid4

from langchain_core.tools import tool

from app.config import get_settings


def _tickets_path() -> Path:
    path = get_settings().tickets_path
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("[]", encoding="utf-8")
    return path


@tool
def create_ticket(issue: str, user_id: str) -> dict:
    """Create a local ticket for escalation."""
    path = _tickets_path()
    payload = json.loads(path.read_text(encoding="utf-8"))
    ticket = {"ticket_id": f"TKT-{uuid4().hex[:8]}", "issue": issue, "user_id": user_id}
    payload.append(ticket)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return ticket

