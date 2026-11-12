from fastapi.testclient import TestClient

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
        "pdf", "word_docx", "linkedin_url", "linkedin_export"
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
