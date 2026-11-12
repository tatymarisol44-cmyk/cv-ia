# Verificación de requisitos y siguiente incremento

**Registro anterior a la revisión SRS 1.2.** Consultar `REVISION_SRS_1.2.md`,
`SRS_CV_IA.md`, `PLAN_SCRUM.md` y `REGISTRO_GOBIERNO.md` para prioridades,
controles de calidad y decisiones actuales. No usar las cifras históricas de
esta revisión como resultados de la versión actual.

Fecha: 11 de noviembre de 2026. Alcance de esta revisión: preparación local y
fundación técnica; no constituye aprobación funcional del SRS ni de un sprint.

## Documentos contrastados

- `SRS_Plataforma_CV_IA_v1.1.md`: coincide byte por byte (SHA-256) con
  `docs/SRS_CV_IA_v1.1.md`.
- `PLAN_SCRUM_CV_IA_VSCODE_v1.1.md`: coincide byte por byte con
  `docs/PLAN_SCRUM_v1.1.md`.
- Se inspeccionó el texto de `SRS_Plataforma_CV_IA_v1.1.docx`: corresponde a
  versión 1.1, estado borrador y contiene los identificadores RF y CP del alcance
  multifuente. No se hizo una comparación exhaustiva del DOCX contra Markdown.

Los documentos describen el producto esperado. Los ejemplos de prompts incluidos
en ellos se consideran material de referencia. Las aprobaciones de negocio,
estimaciones y metas propuestas siguen pendientes de la responsable del producto.

## Avance comprobado

| Entrega | Estado real | Evidencia |
|---|---|---|
| US-001: entorno y repositorio | Preparación local implementada | Git aislado en `cv-ia`, instalador, scripts y `.env` excluidos de Git |
| US-002: arquitectura | Esqueleto implementado | Dominio, aplicación, infraestructura, HTTP; ADR-0001 y ADR-0002 |
| US-003: API y React | Humo HTTP verificado | `/health` = `ok`, catálogo de 4 fuentes previstas, web y módulo React HTTP 200 |
| US-004: calidad | Comprobaciones locales aprobadas | 17 tests Python, 3 tests TypeScript, Ruff, typecheck, build y pip check |
| US-004: CI | Configurado; ejecución remota pendiente | GitHub Actions usa `npm ci` y audita dependencias |
| US-005: datos sintéticos y riesgos | Parcial | Existe JSON sintético y matriz de riesgos; faltan fixtures binarios multiformato |
| RF-006–RF-017, RF-061–RF-067 | Pendiente | No hay carga, extracción, autenticación ni almacenamiento de documentos |
| RF-018–RF-035, RF-068–RF-076 | Pendiente | No hay perfil persistido, conciliación, editor ni exportación |
| RF de vacantes e IA | Pendiente | No hay matching ni reescritura; corresponden a incrementos posteriores |

La interfaz muestra un catálogo de capacidades **previstas**. Su presencia no
demuestra que se puedan importar PDF, DOCX o perfiles de LinkedIn.

## Correcciones realizadas

- Git se inicializó únicamente dentro del proyecto. Antes heredaba el repositorio
  `C:/Users/momoy`; no se modificó ese repositorio superior ni se creó un remoto.
- Vite pasó de 7.0.0 a 7.3.8 y Vitest de 3.2.4 a 4.1.12. La instalación consultó
  npm y reportó **0 vulnerabilidades** en ese momento. No es garantía futura.
- Se conserva `frontend/package-lock.json`; CI instala con `npm ci`.
- Instalación, verificación y arranque disponibles como scripts y tareas VS Code.
- Arranque conjunto con logs privados locales y lectura de `.env`; la API del
  arranque conjunto no usa recarga automática. La tarea individual sí la usa.

## Backlog preparado para Sprint 1

| Orden | Historia / requisitos | Incremento comprobable | Criterio y pruebas |
|---|---|---|---|
| 1 | US-101; RF-001–RF-007 | Identidad y acceso por propietario; decisión de autenticación documentada antes de admitir cargas | CP-14: A no puede leer ni modificar recursos de B; sin identidad se deniega acceso |
| 2 | US-101, US-109; RF-006–RF-007, RF-062; RNF-023 | Validación acotada de tamaño, firma y estructura; almacenamiento privado de originales | CP-02/CP-20: rechazar PDF falso, DOC antiguo, DOCX falso, ZIP expansivo y contenido activo; no guardar archivos rechazados |
| 3 | US-102, US-103; RF-008–RF-016, RF-061 | Lectores separados PDF y DOCX; texto, localización de origen y advertencias | CP-01/03/04/19: fixtures sintéticos de una/dos columnas, escaneado y tablas; informar límites y alternativa manual |
| 4 | US-104, US-105; RF-012–RF-014; RB-001–RB-002 | JSON tipado y pantalla de revisión; cada hecho tiene procedencia y estado pendiente | CP-01/19: original preservado y texto revisable; ninguna extracción queda confirmada automáticamente |
| 5 | US-107, US-108; RF-063–RF-067 | Referencia LinkedIn, datos propios aportados y selección de fuente principal | CP-21/22/25: URL sola no promete extracción; sin scraping ni credenciales compartidas |

Decisiones abiertas: modalidad de autenticación (TBD-03), límites definitivos
(TBD-04), política de originales (TBD-05) y formato de exportación LinkedIn
(TBD-13). Los valores de ejemplo de 10 MiB y 30 páginas no están aplicados a
una carga real porque el endpoint aún no existe.

## Pendientes de aceptación

- Revisar visualmente la aplicación conectada en un navegador.
- Crear remoto privado y ejecutar CI allí; no se ha enviado código a GitHub.
- Completar fixtures PDF/DOCX/LinkedIn sintéticos conforme se añadan lectores.
- Registrar decisiones de autenticación y retención antes de tratar CV reales.
- Review de Sprint 0 y aprobación funcional por la responsable del producto.

Aviso de herramientas observado: Starlette emite una deprecación de su cliente
de pruebas basado en httpx. Los 17 tests pasan; conviene revisar la migración
del cliente antes de actualizar nuevamente el backend.
