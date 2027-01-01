import json
import logging
import re
import time
import uuid

from starlette.requests import Request
from starlette.types import ASGIApp, Receive, Scope, Send

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False
for existing_handler in logger.handlers[:]:
    logger.removeHandler(existing_handler)
logger.addHandler(logging.StreamHandler())

uvicorn_access_logger = logging.getLogger("uvicorn.access")
uvicorn_access_logger.disabled = True

REQUEST_ID_PATTERN = re.compile(r"[A-Za-z0-9_-]{1,64}\Z")
VERIFY_TOKEN_PATTERN = re.compile(r"(?<=/verify/)[^/]+")


def generate_request_id() -> str:
    return f"req_{uuid.uuid4().hex}"


def get_request_id(request: Request) -> str:
    request_id = getattr(request.state, "request_id", None)
    if isinstance(request_id, str) and REQUEST_ID_PATTERN.fullmatch(request_id):
        return request_id

    client_request_id = request.headers.get("x-request-id")
    if client_request_id and REQUEST_ID_PATTERN.fullmatch(client_request_id):
        request_id = client_request_id
    else:
        request_id = generate_request_id()

    request.state.request_id = request_id
    return request_id


def redact_verify_token(path: str) -> str:
    return VERIFY_TOKEN_PATTERN.sub("[REDACTED]", path)


class RequestLoggingMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(
        self, scope: Scope, receive: Receive, send: Send
    ) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive=receive)
        request_id = get_request_id(request)
        started_at = time.perf_counter()
        status_code = 500

        async def send_with_request_id(message) -> None:
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = message["status"]
                headers = list(message.get("headers", []))
                headers = [
                    (name, value)
                    for name, value in headers
                    if name.lower() != b"x-request-id"
                ]
                headers.append((b"x-request-id", request_id.encode("ascii")))
                message["headers"] = headers
            await send(message)

        try:
            await self.app(scope, receive, send_with_request_id)
        finally:
            duration_ms = (time.perf_counter() - started_at) * 1000
            logger.info(
                json.dumps(
                    {
                        "method": scope["method"],
                        "path": redact_verify_token(scope["path"]),
                        "status": status_code,
                        "duration_ms": round(duration_ms, 3),
                        "request_id": request_id,
                    },
                    separators=(",", ":"),
                )
            )
