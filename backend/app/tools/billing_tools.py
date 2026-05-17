from langchain_core.tools import tool


@tool
def get_invoice(user_id: str) -> dict:
    """Fetch the latest invoice for a user."""
    return {"user_id": user_id, "invoice_id": "INV-1001", "amount": 49.0, "currency": "USD"}


@tool
def issue_refund(user_id: str, invoice_id: str) -> dict:
    """Issue a mock refund."""
    return {"user_id": user_id, "invoice_id": invoice_id, "refund_id": "RF-2001", "status": "ok"}

