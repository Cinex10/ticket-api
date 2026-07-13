"""Routes HTTP des tickets."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.post(
    "/",
    response_model=schemas.TicketRead,
    status_code=status.HTTP_201_CREATED,
    summary="Créer un ticket",
)
def create_ticket(payload: schemas.TicketCreate, db: Session = Depends(get_db)):
    return crud.create_ticket(db, payload)


@router.get(
    "/",
    response_model=list[schemas.TicketRead],
    summary="Lister tous les tickets",
)
def list_tickets(db: Session = Depends(get_db)):
    return crud.get_tickets(db)


@router.get(
    "/{ticket_id}",
    response_model=schemas.TicketRead,
    summary="Récupérer un ticket",
)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = crud.get_ticket(db, ticket_id)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )
    return ticket


@router.put(
    "/{ticket_id}",
    response_model=schemas.TicketRead,
    summary="Modifier un ticket",
)
def update_ticket(
    ticket_id: int,
    payload: schemas.TicketUpdate,
    db: Session = Depends(get_db),
):
    ticket = crud.get_ticket(db, ticket_id)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )
    return crud.update_ticket(db, ticket, payload)


@router.patch(
    "/{ticket_id}/close",
    response_model=schemas.TicketRead,
    summary="Fermer un ticket",
)
def close_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = crud.get_ticket(db, ticket_id)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )
    # Fermeture idempotente : réappeler la route sur un ticket déjà fermé est
    # sans effet et renvoie 200.
    return crud.close_ticket(db, ticket)
