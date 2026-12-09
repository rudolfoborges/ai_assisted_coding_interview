"""Write the GraphQL SDL to backend-python/schema.graphql (the frontend codegen reads it)."""

from pathlib import Path

from app.api.graphql.schema import schema

OUTPUT = Path(__file__).resolve().parents[1] / "schema.graphql"

if __name__ == "__main__":
    OUTPUT.write_text(schema.as_str() + "\n")
    print(f"wrote {OUTPUT}")
