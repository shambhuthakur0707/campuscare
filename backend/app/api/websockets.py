from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.notification_service import watchers
from app.services.ticket_service import tickets

router = APIRouter()


@router.websocket("/ws/complaints/{ticket_id}")
async def track(ws: WebSocket, ticket_id: str):
    await ws.accept()
    watchers.setdefault(ticket_id, set()).add(ws)
    try:
        if ticket_id in tickets:
            await ws.send_json(tickets[ticket_id])
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        watchers[ticket_id].discard(ws)
