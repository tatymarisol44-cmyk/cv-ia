"""Adaptador HTTP: convierte entidades de dominio a modelos de respuesta públicos."""

from fastapi import APIRouter
from pydantic import BaseModel

from cvia.application.capabilities import ListImportCapabilities
from cvia.domain.sources import CapabilityStatus, SourceKind

router = APIRouter()


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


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
