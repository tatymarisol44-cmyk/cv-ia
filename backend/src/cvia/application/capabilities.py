"""Caso de uso sin dependencia del transporte HTTP."""

from cvia.domain.sources import CapabilityStatus, ImportCapability, SourceKind


class ListImportCapabilities:
    def execute(self) -> tuple[ImportCapability, ...]:
        return (
            ImportCapability(
                kind=SourceKind.PDF,
                title="Archivo PDF",
                description="Extracción y corrección asistida (Sprint 1)",
                status=CapabilityStatus.PLANNED,
                sprint=1,
            ),
            ImportCapability(
                kind=SourceKind.WORD_DOCX,
                title="Archivo Word",
                description="Importación segura de .docx (Sprint 1)",
                status=CapabilityStatus.PLANNED,
                sprint=1,
            ),
            ImportCapability(
                kind=SourceKind.LINKEDIN_URL,
                title="Enlace de LinkedIn",
                description=(
                    "Registrar enlace; no implica extracción automática del perfil. "
                    "La importación autorizada se planifica para Sprint 1."
                ),
                status=CapabilityStatus.PLANNED,
                sprint=1,
            ),
            ImportCapability(
                kind=SourceKind.LINKEDIN_EXPORT,
                title="Datos de LinkedIn",
                description="Importación de datos proporcionados por el titular (Sprint 1)",
                status=CapabilityStatus.PLANNED,
                sprint=1,
            ),
        )
