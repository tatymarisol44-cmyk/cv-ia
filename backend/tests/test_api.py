import pytest
from fastapi.testclient import TestClient

from cvia.config import get_settings
from cvia.main import create_app

client = TestClient(create_app())


def test_health_is_live() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "cv-ia-api", "version": "0.1.0"}
    assert response.headers.get("X-Content-Type-Options") == "nosniff"
    assert response.headers.get("X-Request-ID")


def test_capabilities_contract() -> None:
    response = client.get("/api/v1/meta/import-capabilities")
    assert response.status_code == 200
    body = response.json()
    assert len(body["capabilities"]) == 4
    assert {item["kind"] for item in body["capabilities"]} == {
        "pdf",
        "word_docx",
        "linkedin_url",
        "linkedin_export",
    }
    assert all(item["status"] == "planned" for item in body["capabilities"])


def test_cors_allows_only_local_frontend_by_default() -> None:
    allowed = client.get("/health", headers={"Origin": "http://localhost:5173"})
    assert allowed.headers.get("access-control-allow-origin") == "http://localhost:5173"
    disallowed = client.get("/health", headers={"Origin": "https://untrusted.example"})
    assert "access-control-allow-origin" not in disallowed.headers


def test_client_generated_correlation_id_is_sanitized() -> None:
    valid = client.get("/health", headers={"X-Request-ID": "trace-safe_123"})
    assert valid.headers["X-Request-ID"] == "trace-safe_123"
    invalid = client.get("/health", headers={"X-Request-ID": "private information with spaces"})
    assert invalid.headers["X-Request-ID"] != "private information with spaces"


def test_liveness_and_readiness_describe_synthetic_demo() -> None:
    live = client.get("/health/live")
    ready = client.get("/health/ready")

    assert live.status_code == 200
    assert live.json()["status"] == "ok"
    assert ready.status_code == 200
    assert ready.json() == {
        "status": "ready",
        "service": "cv-ia-api",
        "version": "0.1.0",
        "environment": "development",
        "data_mode": "synthetic_only",
        "checks": [],
    }


def test_production_readiness_fails_closed_when_public_configuration_is_missing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("PUBLIC_APP_URL", raising=False)
    monkeypatch.delenv("TRUSTED_HOSTS", raising=False)
    production_client = TestClient(create_app())

    response = production_client.get("/health/ready", headers={"host": "localhost"})

    assert response.status_code == 503
    issues = get_settings().deployment_issues
    assert "PUBLIC_APP_URL debe ser una URL HTTPS absoluta en producción" in issues
    assert "TRUSTED_HOSTS debe contener solo hosts públicos explícitos" in issues


def test_production_readiness_accepts_explicit_public_host(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("PUBLIC_APP_URL", "https://cv.example.com")
    monkeypatch.setenv("TRUSTED_HOSTS", "cv.example.com")
    monkeypatch.setenv("CORS_ORIGINS", "https://cv.example.com")
    production_client = TestClient(create_app())

    response = production_client.get("/health/ready", headers={"host": "cv.example.com"})

    assert response.status_code == 200
    assert response.json()["status"] == "ready"
    assert response.json()["data_mode"] == "synthetic_only"
