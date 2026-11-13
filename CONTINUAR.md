# Continuar CV IA

Punto de trabajo guardado: 11 de noviembre de 2026.

Repositorio privado: https://github.com/tatymarisol44-cmyk/cv-ia

Revisión SRS 1.2: empezar por `docs/REVISION_SRS_1.2.md`, `docs/SRS_CV_IA.md`
y `docs/REGISTRO_GOBIERNO.md`. Versiones 1.1 preservadas; aprobación humana pendiente.

Verificación actual: 17 pruebas backend y 20 frontend aprobadas;
Biome, Ruff, mypy estricto, tipos, cobertura y validador SRS incorporados.
La revisión visual de Taste 2.5.1 está completada: gate `PASS` en la ronda 3/3,
build, pruebas y lint aprobados. Ver `docs/DESIGN_REVIEW.md` para los avisos y
las dos excepciones justificadas.

## Qué hay implementado

- Backend FastAPI con `/health` y catálogo de capacidades previstas.
- React + TypeScript + Vite, con landing en `/` y estudio de plantillas en `/studio`.
- Tres CV sintéticos: Esencial, Editorial y Técnico; color, densidad e impresión.
- Cada tarjeta de la landing abre su plantilla en `/studio?template=...`.
- Scripts Windows para instalar, comprobar e iniciar; CI GitHub Actions.
- Las pruebas frontend se ejecutan sobre `src`; no se recogen los tests de
  extensiones instaladas en perfiles temporales de Chrome usados por Taste.
- Landing nueva con Taste: composición split, blanco/azul y Geist; fotografía
  CC0 y créditos. Conserva datos ficticios y explica las limitaciones actuales.

Todavía no hay importación real, autenticación, almacenamiento de perfiles,
conciliación, editor de hechos ni adaptación con IA. No confundir el estudio
de diseño con el MVP documental completo del SRS.

## Arrancar después de clonar

Requisitos: Python 3.11 y Node 22.22.2+, 24.15+ LTS o 26+ (pruebas DOM).

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup-windows.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-windows.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\dev-windows.ps1
```

Página: http://127.0.0.1:5173/ · Estudio: http://127.0.0.1:5173/studio

Los archivos `.env`, `.venv`, `node_modules`, cachés, capturas y perfiles de
Chrome se excluyen de Git. `setup` recrea la configuración desde `.env.example`.
La skill global tampoco se sube: para repetir su revisión, instalar
`https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill`.

## Revisión visual completada

Taste 2.5.1 revisó 1440×900, 768×1024, 390×844, anchos de 1280, 1152, 1024 y
896 px y desbordamiento a 320×640. El gate terminó `PASS`, ronda 3/3, con cero
fallos abiertos y 12 avisos. El checker crudo registra 2 reglas como FAIL,
ambas justificadas en `.taste-skill/waivers.json`: el nodo raíz `div#root`
necesario para React y una discrepancia entre la regla `off-grid` y la columna
k=6 que valida `split-pair`. El informe completo y las capturas están en
`docs/DESIGN_REVIEW.md` y `.taste-skill/shots/landing-final`.

Verificación final:

- `npm.cmd --prefix frontend run build` — aprobado.
- `npm.cmd --prefix frontend test` — 20 pruebas aprobadas.
- `npm.cmd --prefix frontend run lint` — aprobado.
- `node C:/Users/momoy/.codex/skills/taste-skill/scripts/copy-lint.mjs .taste-skill/shots/landing-final/rendered.html --page software` — 0 FAIL, 1 WARN de ritmo del copy.

La skill instalada es 2.5.1: sus comprobadores se llaman `copy-lint.mjs` y
`consistency.mjs`; no existen `lint.mjs` e `inspect.mjs` en esa versión. El gate
agotó las tres rondas; no relanzarlo para corregir avisos dentro de esta revisión.

Pendiente: comprobar manualmente navegación por teclado, movimiento reducido,
lector de pantalla, diálogo de impresión y PDF A4. Resolver los avisos de copy,
metadatos sociales y licencia/atribución de fotografía antes de publicar.

Después de la revisión visual, seguir el backlog funcional y las decisiones
pendientes de identidad, responsable, jurisdicción, límites y retención en
`docs/REGISTRO_GOBIERNO.md` y el plan `docs/PLAN_SCRUM.md`. Deben resolverse
antes de tratar datos reales. Las fechas originales no son un compromiso.

## Mensaje para retomar con el agente

> Lee CONTINUAR.md, docs/LANDING_BRIEF.md y docs/DESIGN_REVIEW.md. Reanuda la
> revisión de la landing de CV IA con design-taste-frontend a 1440, 768 y 390 px.
> Conserva el estudio de CV, los datos sintéticos y las capacidades reales.
> Ejecuta los comprobadores disponibles y deja evidencia de los resultados.
