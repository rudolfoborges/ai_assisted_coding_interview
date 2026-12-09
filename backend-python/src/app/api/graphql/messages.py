"""GraphQL types and resolvers for messages. Thin: validate input, call the service."""

from datetime import datetime
from uuid import UUID

import strawberry
from strawberry.types import Info

from ...core.errors import parse_input
from ...schemas.message import MessageCreate
from ...services import message_service
from .context import db_from


@strawberry.type
class Message:
    id: UUID
    content: str
    created_at: datetime


@strawberry.input
class CreateMessageInput:
    content: str


@strawberry.type
class MessageQuery:
    @strawberry.field
    def latest_messages(self, info: Info, limit: int = 10) -> list[Message]:
        items, _ = message_service.list_messages(db_from(info), limit=limit)
        return items  # type: ignore[return-value]  # ORM rows resolve by attribute

    @strawberry.field
    def message(self, info: Info, id: UUID) -> Message:
        return message_service.get_message(db_from(info), id)  # type: ignore[return-value]


@strawberry.type
class MessageMutation:
    @strawberry.mutation
    def create_message(self, info: Info, input: CreateMessageInput) -> Message:
        data = parse_input(MessageCreate, content=input.content)
        return message_service.create_message(db_from(info), data)  # type: ignore[return-value]
