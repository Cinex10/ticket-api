"""Point d'entrée de l'application."""

from fastapi import FastAPI

from app.database import Base, engine
from app import models  # noqa: F401  (enregistre la table sur Base)
from app.routers import tickets

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ticket API",
    description="Mini API REST de gestion de tickets (FastAPI + SQLAlchemy).",
    version="0.1.0",
)

app.include_router(tickets.router)


@app.get("/", tags=["health"])
def root():
    return {"status": "ok"}
