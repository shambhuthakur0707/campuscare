from uuid import uuid4

from fastapi import APIRouter

from app.models.state_schema import ComplaintInput, ComplaintState
from app.services import ticket_service

router = APIRouter(prefix="/api/v1/complaints", tags=["complaints"])


@router.post("", status_code=201)
async def create_complaint(body: ComplaintInput):
    ticket_id = uuid4().hex[:8]
    state = ComplaintState(ticket_id=ticket_id, **body.model_dump())
    return await ticket_service.run(ticket_id, state)


@router.get("")
def list_complaints():
    return list(ticket_service.tickets.values())
