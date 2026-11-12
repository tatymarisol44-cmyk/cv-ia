"""Verificación local sin dependencias externas fuera del backend instalado."""

import json
import urllib.request


if __name__ == "__main__":
    with urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=5) as response:
        data = json.load(response)
    assert data["status"] == "ok", f"Respuesta inesperada: {data}"
    print("OK: API /health operativa")
