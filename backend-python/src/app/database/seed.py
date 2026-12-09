from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..models import Message


def seed_database(db: Session) -> None:
    """Idempotent demo data. Add one block per slice so the UI never starts empty in a demo."""
    if not db.scalar(select(func.count()).select_from(Message)):
        db.add_all(
            [
                Message(content="Hello World"),
                Message(content="Welcome to the interview playground"),
            ]
        )
    db.commit()
