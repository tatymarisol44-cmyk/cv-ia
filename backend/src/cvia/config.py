"""Configuración de proceso sin leer secretos ni ficheros del usuario."""

import os
from dataclasses import dataclass
from urllib.parse import urlparse

_DEFAULT_CORS_ORIGINS = "http://localhost:5173,http://127.0.0.1:5173"
_DEFAULT_TRUSTED_HOSTS = "localhost,127.0.0.1,testserver"
_KNOWN_ENVIRONMENTS = frozenset({"development", "test", "staging", "production"})


def _csv_setting(name: str, default: str) -> tuple[str, ...]:
    return tuple(
        item.strip().rstrip("/") for item in os.getenv(name, default).split(",") if item.strip()
    )


def _is_absolute_origin(value: str, *, production: bool) -> bool:
    parsed = urlparse(value)
    valid_shape = parsed.scheme in {"http", "https"} and bool(parsed.netloc) and not parsed.path
    return valid_shape and (not production or parsed.scheme == "https")


@dataclass(frozen=True, slots=True)
class Settings:
    """Valores no sensibles y comprobaciones de seguridad del proceso."""

    environment: str = "development"
    cors_origins: tuple[str, ...] = ("http://localhost:5173", "http://127.0.0.1:5173")
    trusted_hosts: tuple[str, ...] = ("localhost", "127.0.0.1", "testserver")
    public_app_url: str = ""
    version: str = "0.1.0"

    @property
    def is_production(self) -> bool:
        return self.environment == "production"

    @property
    def deployment_issues(self) -> tuple[str, ...]:
        """Devuelve fallos seguros de configuración sin revelar ningún secreto."""
        issues: list[str] = []
        if self.environment not in _KNOWN_ENVIRONMENTS:
            issues.append("APP_ENV no es un entorno reconocido")

        if not self.is_production:
            return tuple(issues)

        if not _is_absolute_origin(self.public_app_url, production=True):
            issues.append("PUBLIC_APP_URL debe ser una URL HTTPS absoluta en producción")

        if not self.trusted_hosts:
            issues.append("TRUSTED_HOSTS es obligatorio en producción")
        elif any(
            host in {"*", "localhost", "127.0.0.1", "testserver"} or "/" in host
            for host in self.trusted_hosts
        ):
            issues.append("TRUSTED_HOSTS debe contener solo hosts públicos explícitos")

        if self.public_app_url and self.trusted_hosts:
            public_host = urlparse(self.public_app_url).hostname
            if public_host and public_host not in self.trusted_hosts:
                issues.append("TRUSTED_HOSTS debe incluir el host de PUBLIC_APP_URL")

        if any(not _is_absolute_origin(origin, production=True) for origin in self.cors_origins):
            issues.append("CORS_ORIGINS solo admite orígenes HTTPS absolutos en producción")
        if any(origin == "*" for origin in self.cors_origins):
            issues.append("CORS_ORIGINS no admite comodines en producción")

        return tuple(issues)


def get_settings() -> Settings:
    return Settings(
        environment=os.getenv("APP_ENV", "development").strip().lower(),
        cors_origins=_csv_setting("CORS_ORIGINS", _DEFAULT_CORS_ORIGINS),
        trusted_hosts=_csv_setting("TRUSTED_HOSTS", _DEFAULT_TRUSTED_HOSTS),
        public_app_url=os.getenv("PUBLIC_APP_URL", "").strip().rstrip("/"),
        version=os.getenv("APP_VERSION", "0.1.0").strip() or "0.1.0",
    )
