"""Root GraphQL schema. Each slice contributes a Query/Mutation class, merged here.

After changing the schema run `make codegen`: it exports backend-python/schema.graphql and
regenerates the frontend's typed hooks. tests/test_graphql_schema_export.py fails until you do.
"""

import strawberry
from strawberry.tools import merge_types

from .context import get_context
from .messages import MessageMutation, MessageQuery

Query = merge_types("Query", (MessageQuery,))
Mutation = merge_types("Mutation", (MessageMutation,))

schema = strawberry.Schema(query=Query, mutation=Mutation)

__all__ = ["get_context", "schema"]
