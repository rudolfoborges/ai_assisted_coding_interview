"""GraphQL contract for messages. Business rules are the same as REST (shared service)."""

from uuid import uuid4

from sqlalchemy.orm import Session

from .conftest import GraphQL
from .factories import make_message, minutes_ago

CREATE = """
mutation Create($content: String!) {
  createMessage(input: { content: $content }) { id content createdAt }
}
"""

LATEST = "query Latest($limit: Int!) { latestMessages(limit: $limit) { content } }"


def test_create_message(graphql: GraphQL) -> None:
    body = graphql(CREATE, content=" hello ")

    assert "errors" not in body
    assert body["data"]["createMessage"]["content"] == "hello"


def test_create_message_validation_error_has_code(graphql: GraphQL) -> None:
    body = graphql(CREATE, content="")

    assert body["errors"][0]["extensions"]["code"] == "validation_error"


def test_latest_messages_newest_first(graphql: GraphQL, db: Session) -> None:
    make_message(db, content="old", created_at=minutes_ago(5))
    make_message(db, content="new", created_at=minutes_ago(1))

    body = graphql(LATEST, limit=10)

    assert [m["content"] for m in body["data"]["latestMessages"]] == ["new", "old"]


def test_message_not_found_has_code(graphql: GraphQL) -> None:
    body = graphql("query M($id: UUID!) { message(id: $id) { id } }", id=str(uuid4()))

    assert body["errors"][0]["extensions"]["code"] == "not_found"


def test_latest_messages_rejects_invalid_limit(graphql: GraphQL) -> None:
    body = graphql(LATEST, limit=0)

    assert body["errors"][0]["extensions"]["code"] == "validation_error"
