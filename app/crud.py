"""Opérations de persistance des tickets.

Cette couche ne connaît pas le HTTP : elle renvoie None quand un ticket est
absent, et laisse le router décider de la réponse.
"""

from sqlalchemy.orm import Session

from app import models, schemas


def create_ticket(db: Session, data: schemas.TicketCreate) -> models.Ticket:
    ticket = models.Ticket(title=data.title, description=data.description)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)  # recharge id et created_at générés par la base
    return ticket


def get_tickets(db: Session) -> list[models.Ticket]:
    return db.query(models.Ticket).all()


def get_ticket(db: Session, ticket_id: int) -> models.Ticket | None:
    return db.get(models.Ticket, ticket_id)


def update_ticket(
    db: Session, ticket: models.Ticket, data: schemas.TicketUpdate
) -> models.Ticket:
    ticket.title = data.title
    ticket.description = data.description
    ticket.status = data.status.value
    db.commit()
    db.refresh(ticket)
    return ticket


def close_ticket(db: Session, ticket: models.Ticket) -> models.Ticket:
    # Idempotent : ne fait un commit que si le statut change réellement.
    if ticket.status != schemas.TicketStatus.closed.value:
        ticket.status = schemas.TicketStatus.closed.value
        db.commit()
        db.refresh(ticket)
    return ticket
