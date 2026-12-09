"""Test data builders. One function per model; keyword overrides for what the test cares about."""

from datetime import datetime, timedelta
from typing import Any

from sqlalchemy.orm import Session

from app.models import Message, utcnow


def make_message(db: Session, **overrides: Any) -> Message:
    message = Message(**{"content": "Hello", **overrides})
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def minutes_ago(minutes: int) -> datetime:
    return utcnow() - timedelta(minutes=minutes)
