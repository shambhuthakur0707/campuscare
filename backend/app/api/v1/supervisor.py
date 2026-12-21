from fastapi import APIRouter, Depends, HTTPException
from langgraph.types import Command
from pydantic import BaseModel

from app.core.security import require_supervisor
from app.services import ticket_service

router = APIRouter(prefix="/api/v1/supervisor", tags=["supervisor"],
                   dependencies=[Depends(require_supervisor)])


class Approval(BaseModel):
    approved: bool
    note: str | None = None


@router.get("/pending")
def pending():
    return [t for t in ticket_service.tickets.values() if t["status"] == "pending_approval"]


@router.post("/{ticket_id}/approval")
async def approve(ticket_id: str, body: Approval):
    if ticket_service.tickets.get(ticket_id, {}).get("status") != "pending_approval":
        raise HTTPException(409, "Ticket is not awaiting approval")
    return await ticket_service.run(ticket_id, Command(resume=body.model_dump()))
