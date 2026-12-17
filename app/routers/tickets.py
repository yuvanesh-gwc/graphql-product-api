from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status as http_status

from app.database import tickets_db, next_ticket_id
from app.dependencies import verify_api_key
from app.schemas import TicketCreate, TicketOut, Status, Priority

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
    dependencies=[Depends(verify_api_key)],
)


# CREATE
@router.post("", response_model=TicketOut, status_code=http_status.HTTP_201_CREATED)
def create_ticket(ticket: TicketCreate):
    ticket_id = next_ticket_id()
    record = {"id": ticket_id, **ticket.model_dump(mode="json")}
    tickets_db[ticket_id] = record
    return record


# READ ALL (+ filter + pagination)
@router.get("", response_model=List[TicketOut])
def list_tickets(
    status: Optional[Status] = None,
    priority: Optional[Priority] = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
):
    items = list(tickets_db.values())
    if status:
        items = [t for t in items if t["status"] == status.value]
    if priority:
        items = [t for t in items if t["priority"] == priority.value]
    return items[skip : skip + limit]


# READ ONE
@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int):
    ticket = tickets_db.get(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


# UPDATE
@router.put("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, ticket: TicketCreate):
    if ticket_id not in tickets_db:
        raise HTTPException(status_code=404, detail="Ticket not found")
    record = {"id": ticket_id, **ticket.model_dump(mode="json")}
    tickets_db[ticket_id] = record
    return record


# DELETE
@router.delete("/{ticket_id}", status_code=http_status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int):
    if ticket_id not in tickets_db:
        raise HTTPException(status_code=404, detail="Ticket not found")
    del tickets_db[ticket_id]