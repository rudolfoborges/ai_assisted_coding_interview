from typing import Any

from fastapi import Depends
from sqlalchemy.orm import Session
from strawberry.types import Info

from ...database.session import get_db


async def get_context(db: Session = Depends(get_db)) -> dict[str, Any]:
    return {"db": db}


def db_from(info: Info) -> Session:
    db: Session = info.context["db"]
    return db
