"""Conceptos de dominio para las fuentes del CV maestro.

Esta capa nunca importa FastAPI, Pydantic ni librerías de lectura de PDF/DOCX.
"""

from dataclasses import dataclass
from enum import StrEnum


class SourceKind(StrEnum):
    PDF = "pdf"
    WORD_DOCX = "word_docx"
    LINKEDIN_URL = "linkedin_url"
    LINKEDIN_EXPORT = "linkedin_export"


class CapabilityStatus(StrEnum):
    PLANNED = "planned"
    LIMITED = "limited"
    AVAILABLE = "available"


@dataclass(frozen=True, slots=True)
class ImportCapability:
    kind: SourceKind
    title: str
    description: str
    status: CapabilityStatus
    sprint: int


class SourcePolicy:
    """Reglas puras sobre medios admitidos; SIN importar archivos aún (Sprint 1)."""

    ALLOWED_DOCUMENT_SUFFIXES = frozenset({".pdf", ".docx"})

    @classmethod
    def accepts_document_suffix(cls, filename: str) -> bool:
        """Chequeo preliminar; NO sustituye validar firma, tamaño y estructura."""
        if not filename or filename.startswith("."):
            return False
        suffix = "." + filename.rsplit(".", maxsplit=1)[-1].lower()
        return suffix in cls.ALLOWED_DOCUMENT_SUFFIXES
