# Sprint 0 — Evidencia de implementación

## Actualización local — 11 de noviembre de 2026

- Git inicializado dentro de `cv-ia`; sin remoto ni commits creados.
- Python 3.11.9: 17 pruebas aprobadas, Ruff y pip check correctos.
- Node 24.19.0 / npm 11.17.0: 3 pruebas aprobadas, tipos y compilación correctos.
- Vite 7.3.8 y Vitest 4.1.12: npm reportó 0 vulnerabilidades.
- Arranque conjunto ejecutado: `/health` devuelve `ok`; catálogo de 4 fuentes
  previstas; HTML de Vite y módulo React responden HTTP 200.
- Scripts de preparación, comprobación y arranque; CI actualizado a `npm ci`.
- Pendientes: revisión visual, CI remota, fixtures binarios y aceptación funcional.
- Detalle y trazabilidad: [Verificación y backlog](VERIFICACION_Y_BACKLOG.md).

## Registro histórico anterior a la verificación local

Las restricciones y pendientes de este registro reflejan el entorno inicial;
la actualización anterior indica cuáles se resolvieron localmente.

**Fecha de implementación inicial:** 11 de noviembre de 2026. **Estado inicial:** ejecutado parcialmente.

| ID | Entregable | Evidencia | Estado |
|---|---|---|---|
| US-001 | Repositorio + README + .gitignore + configuración | Archivos disponibles | Preparado localmente; git remoto no creado |
| US-002 | Clean Architecture modular + ADR | `backend/src/cvia/{domain,application,interfaces,infrastructure}`, docs/adr | Implementado como esqueleto |
| US-003 | Backend mínimo y UI React | `/health`, `/api/v1/meta/import-capabilities`, `frontend/src/App.tsx` | Backend verificado; UI pendiente de npm |
| US-004 | Tests + CI | `backend/tests`, `frontend/src/lib/*.test.ts`, `.github/workflows/ci.yml` | Backend ejecutado; frontend y CI remota pendientes |
| US-005 | Fixtures sintéticos + riesgos | `docs/fixtures/sample-cv-synthetic.json`, `docs/risks.md` | Incluidos |

## Restricciones de verificación

- El entorno de generación no accede al registro `registry.npmjs.org`: no puede descargar React/Vite ni construir el frontend.
- Se ejecutó `PYTHONPATH=src python -m pytest -q`: **17 passed** (Python 3.13.5). Además, `python -m compileall -q src` terminó correctamente.
- Se inició FastAPI temporalmente en `127.0.0.1:18765`; GET `/health` devolvió `status=ok`; GET `/api/v1/meta/import-capabilities` devolvió 4 modalidades como `planned`; `/openapi.json` devolvió OpenAPI 3.1.0.
- El analizador sintáctico de TypeScript revisó **10 archivos TS/TSX** sin errores de sintaxis. Eso **NO demuestra** que typecheck/build se hayan completado.
- No se publicó un repositorio remoto ni se desplegó la aplicación.
- No se han importado ni almacenado datos de candidatos reales.

## Checklist de aceptación pendiente

- [ ] `npm install` genera `package-lock.json` y se agrega al repositorio.
- [ ] `npm run check`, `npm run test` y `npm run build` terminan correctamente.
- [ ] El navegador muestra `API conectada` con backend y frontend ejecutándose.
- [ ] GitHub Actions CI completa ambos trabajos.
- [ ] La Product Owner aprueba Sprint Review 0.
