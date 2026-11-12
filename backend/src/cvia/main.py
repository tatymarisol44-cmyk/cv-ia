"""Composition root de FastAPI: transporte y políticas HTTP, sin lógica de negocio."""

import re
import uuid

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import RequestResponseEndpoint
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import Response

from cvia.config import get_settings
from cvia.interfaces.http.routes import router

_VALID_REQUEST_ID = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="CV IA API",
        description="API de desarrollo — Sprint 0. No contiene CV reales.",
        version=settings.version,
        docs_url="/docs" if settings.environment == "development" else None,
        redoc_url=None,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(settings.cors_origins),
        allow_credentials=False,
        allow_methods=["GET", "HEAD", "OPTIONS"],
        allow_headers=["Content-Type", "X-Request-ID"],
    )
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=list(settings.trusted_hosts))

    @app.middleware("http")
    async def request_id_middleware(
        request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        """ID de correlación sin loguear contenido ni detalles privados."""
        candidate = request.headers.get("x-request-id", "")
        request_id = candidate if _VALID_REQUEST_ID.fullmatch(candidate) else uuid.uuid4().hex
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "camera=(), geolocation=(), microphone=()"
        response.headers["Cache-Control"] = "no-store"
        return response

    app.include_router(router)
    return app


app = create_app()
