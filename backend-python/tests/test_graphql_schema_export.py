"""Sensor: the exported SDL (read by the frontend codegen) must match the live schema."""

from pathlib import Path

from app.api.graphql.schema import schema

EXPORTED = Path(__file__).resolve().parents[1] / "schema.graphql"


def test_exported_graphql_schema_is_up_to_date() -> None:
    assert EXPORTED.exists(), "backend-python/schema.graphql is missing. Fix: run `make codegen`."
    assert EXPORTED.read_text().strip() == schema.as_str().strip(), (
        "backend-python/schema.graphql is stale (the GraphQL schema changed). "
        "Fix: run `make codegen`, then update frontend code that uses the changed types."
    )
