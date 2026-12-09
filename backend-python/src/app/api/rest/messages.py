"""REST endpoints for messages. Thin: parse input, call the service, shape the response."""

from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from ...database.session import get_db
from ...schemas.common import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE, Page
from ...schemas.message import MessageCreate, MessageRead
from ...services import message_service

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("", response_model=MessageRead, status_code=status.HTTP_201_CREATED)
def create_message(payload: MessageCreate, db: Session = Depends(get_db)) -> MessageRead:
    return MessageRead.model_validate(message_service.create_message(db, payload))


@router.get("", response_model=Page[MessageRead])
def list_messages(
    limit: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> Page[MessageRead]:
    items, total = message_service.list_messages(db, limit=limit, offset=offset)
    return Page[MessageRead](
        items=[MessageRead.model_validate(m) for m in items],
        total=total,
        limit=limit,
        offset=offset,
    )


# Declared before "/{message_id}", otherwise "latest" would be parsed as a message id.
@router.get("/latest", response_model=list[MessageRead])
def latest_messages(
    limit: int = Query(10, ge=1, le=MAX_PAGE_SIZE), db: Session = Depends(get_db)
) -> list[MessageRead]:
    items, _ = message_service.list_messages(db, limit=limit)
    return [MessageRead.model_validate(m) for m in items]


@router.get("/{message_id}", response_model=MessageRead)
def get_message(message_id: UUID, db: Session = Depends(get_db)) -> MessageRead:
    return MessageRead.model_validate(message_service.get_message(db, message_id))
