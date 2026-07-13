"""Schémas Pydantic : validation des entrées et sérialisation des sorties."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class TicketStatus(str, Enum):
    open = "open"
    stalled = "stalled"
    closed = "closed"


class TicketBase(BaseModel):
    title: str
    description: str


class TicketCreate(TicketBase):
    """Payload de création : title et description uniquement."""

    pass


class TicketUpdate(BaseModel):
    """Payload de mise à jour complète (PUT). id et created_at non modifiables."""

    title: str
    description: str
    status: TicketStatus


class TicketRead(TicketBase):
    """Représentation renvoyée par l'API."""

    id: int
    status: TicketStatus
    created_at: datetime

    # Permet de construire le schéma depuis un objet SQLAlchemy.
    model_config = {"from_attributes": True}
