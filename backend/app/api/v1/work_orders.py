from fastapi import APIRouter

from app.services.ticket_service import tickets

router = APIRouter(prefix="/api/v1/work-orders", tags=["work orders"])


@router.get("")
def list_work_orders():
    return [t for t in tickets.values() if t["status"] == "assigned"]
