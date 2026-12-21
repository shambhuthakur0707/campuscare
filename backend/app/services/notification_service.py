from celery import Celery
from fastapi import WebSocket

from app.core.config import settings

celery_app = Celery("campuscare", broker=settings.redis_url, backend=settings.redis_url)
watchers: dict[str, set[WebSocket]] = {}


async def broadcast(ticket_id: str, data: dict) -> None:
    for ws in list(watchers.get(ticket_id, ())):
        try:
            await ws.send_json(data)
        except Exception:
            watchers[ticket_id].discard(ws)


@celery_app.task
def notify_student(ticket_id: str, status: str) -> str:
    return f"TODO: push notification for {ticket_id}: {status}"
