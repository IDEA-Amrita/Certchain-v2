import logging
from typing import Any

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.requests import Request

from certchain.logging import get_request_id

logger = logging.getLogger(__name__)


class ApiError(Exception):
    def __init__(
        self,
        status_code: int = 500,
        code: str = "internal_error",
        message: str = "Internal server error",
        details: Any = None,
        retryable: bool | None = None,
        headers: dict[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.message = message
        self.details = details if details is not None else []
        self.retryable = (
            (
                status_code == 429
                or status_code == 503
                or status_code >= 500
            )
            if retryable is None
            else retryable
        )
        self.headers = headers


def _request_id(request: Request) -> str:
    return get_request_id(request)


def _response(
    request: Request,
    status_code: int,
    code: str,
    message: str,
    retryable: bool,
    details: Any = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    request_id = _request_id(request)
    response_headers = dict(headers or {})
    response_headers["X-Request-ID"] = request_id

    if details is None:
        details = []
    elif not isinstance(details, list):
        details = [details]

    return JSONResponse(
        status_code=status_code,
        headers=response_headers,
        content={
            "error": {
                "code": code,
                "message": message,
                "request_id": request_id,
                "retryable": retryable,
                "details": details,
            }
        },
    )


async def api_error_handler(request: Request, exc: ApiError) -> JSONResponse:
    if exc.status_code >= 500:
        exc.code = "dependency_unavailable" if exc.status_code == 503 else "internal_error"
        exc.message = "Internal server error"
        exc.details = []
        exc.retryable = True

    return _response(
        request,
        exc.status_code,
        exc.code,
        exc.message,
        exc.retryable,
        exc.details,
        exc.headers,
    )


async def request_validation_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    details: list[dict[str, Any]] = []
    for error in exc.errors():
        location = error.get("loc", ())
        if location and location[0] == "body":
            location = location[1:]
        field = ".".join(str(part) for part in location) or "body"
        details.append(
            {
                "field": field,
                "code": str(error.get("type", "invalid")),
                "message": str(error.get("msg", "Invalid value")),
            }
        )

    return _response(
        request,
        422,
        "validation_failed",
        "Some rows need attention.",
        False,
        details,
    )


def _http_error(code: int) -> tuple[str, bool]:
    known_error = {
        401: ("unauthenticated", False),
        403: ("forbidden", False),
        404: ("not_found", False),
        409: ("conflict", False),
        413: ("too_large", False),
        422: ("validation_failed", False),
        429: ("rate_limited", True),
        503: ("dependency_unavailable", True),
    }
    if code >= 500:
        return known_error.get(code, ("internal_error", True))
    return known_error.get(code, ("http_error", False))


async def http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    code, retryable = _http_error(exc.status_code)
    if exc.status_code >= 500:
        message = "Internal server error"
        details = None
    elif isinstance(exc.detail, str):
        message = exc.detail
        details = None
    else:
        message = "Request failed"
        details = exc.detail

    return _response(
        request,
        exc.status_code,
        code,
        message,
        retryable,
        details,
        exc.headers,
    )


async def unhandled_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    logger.exception("Unhandled exception", exc_info=exc)
    return _response(
        request,
        500,
        "internal_error",
        "Internal server error",
        True,
        [],
    )
