"""Business logic for messages.

Services own queries, rules and transactions. REST and GraphQL both call into this module,
so a rule written here holds for every API. Services never import FastAPI or Strawberry.
"""

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..core.errors import InvalidInputError, NotFoundError
from ..models import Message
from ..schemas.common import MAX_PAGE_SIZE
from ..schemas.message import MessageCreate


def _check_page(limit: int, offset: int) -> None:
    if not 1 <= limit <= MAX_PAGE_SIZE:
        raise InvalidInputError(f"limit must be between 1 and {MAX_PAGE_SIZE}")
    if offset < 0:
        raise InvalidInputError("offset must be >= 0")


def create_message(db: Session, data: MessageCreate) -> Message:
    message = Message(content=data.content)
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def get_message(db: Session, message_id: UUID) -> Message:
    message = db.get(Message, message_id)
    if message is None:
        raise NotFoundError(f"Message {message_id} not found", details={"id": str(message_id)})
    return message


def list_messages(db: Session, *, limit: int, offset: int = 0) -> tuple[list[Message], int]:
    """Newest first. Returns (page of messages, total count)."""
    _check_page(limit, offset)
    total = db.scalar(select(func.count()).select_from(Message)) or 0
    rows = db.scalars(
        select(Message)
        .order_by(Message.created_at.desc(), Message.id.desc())
        .limit(limit)
        .offset(offset)
    ).all()
    return list(rows), total
