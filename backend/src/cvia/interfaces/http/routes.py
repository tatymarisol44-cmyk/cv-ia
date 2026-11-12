"""Adaptador HTTP: convierte entidades de dominio a modelos de respuesta públicos."""

from typing import Literal

from fastapi import APIRouter, Response
from pydantic import BaseModel

from cvia.application.capabilities import ListImportCapabilities
from cvia.config import get_settings
from cvia.domain.sources import CapabilityStatus, SourceKind

router = APIRouter()


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


class ReadinessResponse(HealthResponse):
    environment: str
    data_mode: Literal["synthetic_only"]
    checks: list[str]


class CapabilityResponse(BaseModel):
    kind: SourceKind
    title: str
    description: str
    status: CapabilityStatus
    sprint: int


class CapabilitiesResponse(BaseModel):
    capabilities: list[CapabilityResponse]
    note: str


@router.get("/health", response_model=HealthResponse, tags=["operaciones"])
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="cv-ia-api", version="0.1.0")


@router.get("/health/live", response_model=HealthResponse, include_in_schema=False)
def liveness() -> HealthResponse:
    """Indica que el proceso HTTP responde, sin comprobar dependencias externas."""
    return health()


@router.get("/health/ready", response_model=ReadinessResponse, tags=["operaciones"])
def readiness(response: Response) -> ReadinessResponse:
    """Expone si la configuración permite publicar la demostración sintética."""
    settings = get_settings()
    issues = list(settings.deployment_issues)
    if issues:
        response.status_code = 503
        status: Literal["ready", "not_ready"] = "not_ready"
    else:
        status = "ready"
    return ReadinessResponse(
        status=status,
        service="cv-ia-api",
        version=settings.version,
        environment=settings.environment,
        data_mode="synthetic_only",
        checks=issues,
    )


@router.get(
    "/api/v1/meta/import-capabilities",
    response_model=CapabilitiesResponse,
    tags=["importación"],
)
def import_capabilities() -> CapabilitiesResponse:
    use_case = ListImportCapabilities()
    return CapabilitiesResponse(
        capabilities=[
            CapabilityResponse(
                kind=item.kind,
                title=item.title,
                description=item.description,
                status=item.status,
                sprint=item.sprint,
            )
            for item in use_case.execute()
        ],
        note="Sprint 0: capacidades previstas; todavía no se procesan archivos ni perfiles.",
    )
