# Continuar CV IA

Punto de trabajo guardado: 11 de noviembre de 2026.

Repositorio privado: https://github.com/tatymarisol44-cmyk/cv-ia

Revisión SRS 1.2: empezar por `docs/REVISION_SRS_1.2.md`, `docs/SRS_CV_IA.md`
y `docs/REGISTRO_GOBIERNO.md`. Versiones 1.1 preservadas; aprobación humana pendiente.

Verificación actual: 17 pruebas backend y 20 frontend aprobadas;
Biome, Ruff, mypy estricto, tipos, cobertura y validador SRS incorporados. La revisión visual
de la landing nueva sigue pendiente de completar.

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

## Próximo trabajo: terminar la revisión de la landing

1. Leer `docs/LANDING_BRIEF.md` y `docs/DESIGN_REVIEW.md`.
2. Reanudar la primera ronda de inspección en 1440, 768 y 390 px. La ejecución
   inicial quedó incompleta y mostró una advertencia por una ruta de perfil
   de Chrome fuera de la carpeta admitida por Taste. Usar un perfil dentro del proyecto y
   ejecutar desde la raíz, sin `../` en el perfil.
3. Corregir los hallazgos y revisar capturas; hasta tres rondas, sin inventar
   aprobaciones ni modificar los comprobadores.
4. Verificar navegación, selección de plantilla, teclado, movimiento reducido
   e impresión A4. Ejecutar tipos, pruebas y build.
5. Actualizar el informe y registrar qué quedó aprobado y qué sigue abierto.

La skill instalada es 2.5.1: sus comprobadores se llaman `copy-lint.mjs` y
`consistency.mjs`. No existen `lint.mjs` e `inspect.mjs` en esa versión.

Ejemplo del comando de inspección desde la raíz (adaptar la ruta de la skill
si se trabaja en otro equipo):

```powershell
node C:/Users/momoy/.codex/skills/taste-skill/scripts/consistency.mjs frontend/dist/index.html --root frontend/dist --quick --widths 1440,768,390 --profile .taste-skill/chrome-landing --page software --category CV --primary 'Probar plantillas'
```

Después de la revisión visual, seguir el backlog funcional y las decisiones
pendientes de identidad, responsable, jurisdicción, límites y retención en
`docs/REGISTRO_GOBIERNO.md` y el plan `docs/PLAN_SCRUM.md`. Deben resolverse
antes de tratar datos reales. Las fechas originales no son un compromiso.

## Mensaje para retomar con el agente

> Lee CONTINUAR.md, docs/LANDING_BRIEF.md y docs/DESIGN_REVIEW.md. Reanuda la
> revisión de la landing de CV IA con design-taste-frontend a 1440, 768 y 390 px.
> Conserva el estudio de CV, los datos sintéticos y las capacidades reales.
> Ejecuta los comprobadores disponibles y deja evidencia de los resultados.
