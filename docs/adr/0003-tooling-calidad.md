# ADR-0003 — Calidad ejecutable y cobertura

Fecha: 11-11-2026. Estado: decisión técnica incorporada; aceptación de negocio
del SRS 1.2 pendiente. ADR-0002 conserva su identidad sobre fuentes; no se renumera.

## Decisión

- Frontend: Biome, reglas recomendadas sobre TS/TSX propio; TypeScript estricto
  sigue comprobando tipos. Biome no sustituye `tsc`.
- Backend: Ruff y mypy estricto sobre `backend/src`; los tests usan pytest.
- Cobertura: backend 85 % combinado, incluyendo ramas, sobre todo `cvia`;
  frontend 80 % en líneas, sentencias y funciones, 70 % en ramas sobre todo
  `src` productivo, excepto declaraciones `env.d.ts`. No omitir páginas para
  mejorar artificialmente el porcentaje. Vitest con proveedor V8 y pruebas DOM.
- Lint no modifica automáticamente el kit Taste ni recursos externos. Biome se
  limita a código propio; formato masivo y un segundo linter JS se descartan.
- CI y `scripts/check-windows.ps1` ejecutan los mismos gates. Un fallo bloquea
  la integración. Versiones npm exactas en package-lock; Python en pyproject.
- Se ejecuta `scripts/check_srs.py`: estructura UTF-8, IDs, Must no ambiguos y
  RF/RNF con CP existente. Cobertura documental no acredita funciones futuras.

Los umbrales son una base técnica explícita del repositorio, no métricas de
calidad de un parser ni prueba de seguridad o conformidad WCAG. Una excepción
de cobertura requiere revisión, motivo, alcance y fecha de retirada.

## Alternativas

ESLint/Oxlint son viables; no se instalan varios motores para la misma regla.
Se elige Biome como propuso la revisión, conservando Ruff para Python. No se
considera reproducible ni determinista una respuesta LLM solo por guardar seed.

Referencias: https://biomejs.dev/reference/configuration/ y
https://mypy.readthedocs.io/en/stable/config_file.html
