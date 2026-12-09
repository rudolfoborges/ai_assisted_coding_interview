"""Domain errors and their HTTP mapping.

Services raise these errors. The API layer never builds HTTPException by hand.
Every REST error response has the same shape:

    {"error": {"code": "not_found", "message": "Message ... not found", "details": {...}}}

GraphQL resolvers let these errors propagate: `extensions.code` carries the same code.
"""

from typing import Any, ClassVar, TypeVar

from fastapi import FastAPI, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from pydantic import ValidationError as PydanticValidationError


class DomainError(Exception):
    status_code: ClassVar[int] = status.HTTP_400_BAD_REQUEST
    default_code: ClassVar[str] = "bad_request"

    def __init__(self, message: str, *, code: str | None = None, details: Any = None) -> None:
        super().__init__(message)
        self.message = message
        self.code = code or self.default_code
        self.details = details

    @property
    def extensions(self) -> dict[str, Any]:
        """Picked up by graphql-core, so GraphQL clients see the same error code."""
        return {"code": self.code, "details": jsonable_encoder(self.details)}


class InvalidInputError(DomainError):
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    default_code = "validation_error"


class NotFoundError(DomainError):
    status_code = status.HTTP_404_NOT_FOUND
    default_code = "not_found"


class ConflictError(DomainError):
    """State conflict, e.g. a duplicate unique key or a reused idempotency key."""

    status_code = status.HTTP_409_CONFLICT
    default_code = "conflict"


class BusinessRuleError(DomainError):
    """Well-formed input that breaks a business rule, e.g. insufficient funds."""

    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    default_code = "business_rule_violation"


ModelT = TypeVar("ModelT", bound=BaseModel)


def parse_input(model: type[ModelT], **data: Any) -> ModelT:
    """Validate raw input with a Pydantic schema, raising InvalidInputError on failure.

    REST gets this for free from FastAPI; GraphQL resolvers call it explicitly.
    """
    try:
        return model(**data)
    except PydanticValidationError as exc:
        first = exc.errors()[0]
        field = ".".join(str(part) for part in first["loc"])
        raise InvalidInputError(
            f"{field}: {first['msg']}",
            details=jsonable_encoder(exc.errors(include_url=False, include_context=False)),
        ) from exc


def _error_body(code: str, message: str, details: Any = None) -> dict[str, Any]:
    return {"error": {"code": code, "message": message, "details": jsonable_encoder(details)}}


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def handle_domain_error(_: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code, content=_error_body(exc.code, exc.message, exc.details)
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=_error_body("validation_error", "Invalid request", exc.errors()),
        )
