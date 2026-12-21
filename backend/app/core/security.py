"""Placeholder auth: one shared supervisor key. Replace with real user roles."""
from secrets import compare_digest

from fastapi import Header, HTTPException

from app.core.config import settings


def require_supervisor(x_api_key: str = Header(default="")) -> None:
    key = settings.supervisor_api_key
    if not key or not compare_digest(x_api_key.encode(), key.encode()):
        raise HTTPException(401, "Supervisor key missing or wrong")
