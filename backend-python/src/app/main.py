from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter

from .api.graphql.schema import get_context, schema
from .api.rest import api_router
from .core.config import settings
from .core.errors import register_error_handlers
from .database.seed import seed_database
from .database.session import SessionLocal, init_db


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    init_db(reset=settings.reset_db_on_startup)
    if settings.seed_on_startup:
        with SessionLocal() as db:
            seed_database(db)
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Brex Interview Playground", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    register_error_handlers(app)
    app.include_router(api_router)
    graphql_router = GraphQLRouter(schema, context_getter=get_context)  # type: ignore[arg-type]
    app.include_router(graphql_router, prefix="/graphql")
    return app


app = create_app()
