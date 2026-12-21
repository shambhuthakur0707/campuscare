from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import websockets
from app.api.v1 import complaints, supervisor, work_orders
from app.core.config import settings

app = FastAPI(title="CampusCare API")
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins.split(","),
                   allow_methods=["*"], allow_headers=["*"])
for module in (complaints, work_orders, supervisor, websockets):
    app.include_router(module.router)


@app.get("/health")
def health():
    return {"status": "ok"}
