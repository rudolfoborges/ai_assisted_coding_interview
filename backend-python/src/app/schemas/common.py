from typing import Generic, TypeVar

from pydantic import BaseModel

ItemT = TypeVar("ItemT")

DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100


class Page(BaseModel, Generic[ItemT]):
    """Envelope for every list endpoint: offset pagination plus the total count."""

    items: list[ItemT]
    total: int
    limit: int
    offset: int
