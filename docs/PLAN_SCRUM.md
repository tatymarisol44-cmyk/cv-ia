# Plan de proyecto Scrum — Plataforma inteligente de CV con IA

**Versión:** 1.2 — alcance multifuente PDF, Word y LinkedIn  
**Preparado:** 11 de noviembre de 2026  
**Herramienta de trabajo:** Visual Studio Code + Git + GitHub Projects + terminal  
**Modelo de ejecución:** Scrum adaptado a desarrolladora individual (mantener inspección y adaptación; no confundir esta adaptación con un Scrum Team completo)  
**Inicio orientativo:** lunes 16 de noviembre de 2026  
**Cadencia:** Sprint 0 de preparación de 1 semana; Sprints 1–7 de 2 semanas efectivas.  
**Pausa orientativa:** 21 de diciembre de 2026 a 1 de enero de 2027.

## Revisión 1.2 y capacidad

Este plan sustituye operativamente al 1.1, conservado como historial. Fuente
de requisitos: `docs/SRS_CV_IA.md`. Aprobación humana pendiente. Las fechas
originales son referencias históricas: recalcularlas con TBD-11 y las nuevas US.

Reserva propuesta del 20 %: 101–142 h sobre 505–710 h base; planificación total
606–852 h, sin convertirla en promesa de fecha. Registrar ausencias, deuda
técnica y consumo de reserva en cada planning y review. La reserva no sustituye
la estimación de historias añadidas. Bus factor inicial: una desarrolladora;
mantener CONTINUAR.md, ADR, respaldos y recuperación de cuentas en custodia
segura, sin códigos ni secretos en Git.

S1 se divide en S1-A (identidad, privacidad y cargas seguras) y S1-B (lectores y
revisión multifuente). Si excede capacidad, prolongar el roadmap; no omitir
controles ni formatos Must. API oficial LinkedIn pasa a posterior a beta.

## Objetivo de producto

Permitir importar un CV desde PDF, Word (.docx), datos del propio perfil LinkedIn o cualquier combinación de los tres; reconciliar conflictos, reconstruir un perfil profesional verificable, editarlo en HTML, exportarlo en PDF con texto seleccionable y adaptarlo a ofertas laborales mediante IA sin inventar datos, mostrando la evidencia de cada propuesta.

## Alcance de versiones

- **MVP documental (Sprints 0–3):** PDF, Word (.docx) y fuente LinkedIn aportada por el usuario (URL + archivo exportado de sus datos, cuando corresponda) -> normalización, reconciliación -> CV maestro -> editor -> HTML/PDF. El enlace LinkedIn por sí solo no garantiza lectura automática del perfil. PDF escaneado: clasificación y tratamiento básico; OCR de alta precisión se refuerza después.
- **MVP inteligente (Sprints 4–5):** análisis de vacante, matching sustentado en experiencia, reescritura con IA y aprobación humana.
- **Beta operativa (Sprints 6–7):** control ATS explicable, plantillas, accesibilidad, resiliencia y seguridad/observabilidad ampliadas.
- **Producción pública:** no está comprometida dentro de estos ocho sprints; requiere pruebas reales, revisión legal/privacidad, controles operativos, restauración probada y autorización de publicación.

## Supuestos y estimaciones

| Sprint | Fechas orientativas | Horas mínimas | Horas máximas | Hito |
|---|---|---:|---:|---|
| S0 | 16–20 nov 2026 | 30 | 40 | Base de arquitectura, adaptadores por formato y repositorio |
| S1 | 23 nov–4 dic 2026 | 75 | 105 | Importación PDF, DOCX y datos LinkedIn aportados |
| S2 | 7–18 dic 2026 | 80 | 110 | Fusión multifuente, resolución de conflictos y editor |
| S3 | 4–15 ene 2027 | 55 | 75 | MVP documental completo |
| S4 | 18–29 ene 2027 | 55 | 80 | Lectura y comparación de vacantes |
| S5 | 1–12 feb 2027 | 70 | 95 | Adaptación revisable con IA |
| S6 | 15–26 feb 2027 | 65 | 95 | ATS, plantillas y mejoras OCR; API oficial LinkedIn posterior a beta |
| S7 | 1–12 mar 2027 | 75 | 110 | Beta operativa para pruebas privadas |
| **Total** | | **505** | **710** | |

Estas son horas de esfuerzo, no fechas de entrega garantizadas. Las fechas anteriores presuponen una dedicación aproximadamente equivalente a 30–40 horas/semana durante la ejecución activa. Con menos horas semanales, mantener sprints de dos semanas pero reducir el número de historias incorporadas a cada sprint. Recalibrar el roadmap después de dos sprints usando capacidad y evidencia de ejecución.

### Escenarios por capacidad semanal

| Disponibilidad | MVP documental (240–330 h) | Beta (505–710 h) |
|---|---:|---:|
| 10 h/sem | 24–33 semanas efectivas | 51–71 semanas efectivas |
| 15 h/sem | 16–22 semanas efectivas | 34–48 semanas efectivas |
| 20 h/sem | 12–17 semanas efectivas | 26–36 semanas efectivas |
| 30 h/sem | 8–11 semanas efectivas | 17–24 semanas efectivas |
| 40 h/sem | 6–9 semanas efectivas | 13–18 semanas efectivas |

El cronograma debe añadir vacaciones, festivos, tiempo de aprendizaje, contingencias y revisiones de diseño si corresponden.

## Modelo de trabajo Scrum adaptado

**Responsabilidades:**
- Product Owner: la persona responsable del producto establece prioridad, alcance, criterios de aceptación y aprueba los resultados.
- Developers: la desarrolladora construye y prueba los incrementos con ayuda del agente de IA de VS Code, bajo revisión humana.
- Facilitación Scrum: realizada por la misma persona para organizar los eventos; esta es una adaptación ligera para proyecto individual, no una estructura Scrum completa.

**Eventos sugeridos para sprints de 2 semanas:**
- Sprint Planning: 45–60 min al inicio; definir objetivo y seleccionar historias según capacidad real.
- Daily Scrum personal: 5–10 min/día; ¿qué completé, qué haré, qué me bloquea? Mantener foco en Sprint Goal.
- Refinamiento: 30–45 min/semana; dividir historias grandes y aclarar criterios.
- Sprint Review: 45 min al cierre; ejecutar demostración funcional y revisar aceptación.
- Sprint Retrospective: 30 min; registrar al menos una mejora de proceso para aplicar en el siguiente sprint.

**Tablero GitHub Projects:** Backlog → Ready → In Sprint → In Progress → In Review → Done. Campos: ID, épica, historia, prioridad, puntos de historia, estimación de horas orientativa, Sprint, responsable, dependencia y evidencia de aceptación.

**Convenciones:** Issues para historias, ramas `feature/US-###-descripcion`, pull requests incluso en proyecto individual para revisión automatizada; `main` protegida siempre que sea posible. Commits pequeños y descriptivos.

**Story points:** estimar con Fibonacci 1, 2, 3, 5, 8; no traducirlos a horas automáticamente. Los rangos de horas de este documento son estimaciones presupuestarias iniciales. La velocidad se medirá tras completar sprints.

## Épicas priorizadas

- E1. Fundaciones, arquitectura y calidad de código.
- E2. Importación, clasificación y extracción de PDF, Word y datos LinkedIn propios.
- E3. Perfil maestro, editor HTML y persistencia.
- E4. Plantillas, renderizado y exportación.
- E5. Análisis de vacantes y evidencia verificable.
- E6. Reescritura y adaptación mediante IA revisable.
- E7. Análisis ATS, accesibilidad e internacionalización.
- E8. Seguridad, observabilidad, confiabilidad y preparación operativa.

---

## SPRINT 0 — Fundación técnica
**Fechas:** 16–20 noviembre 2026  
**Esfuerzo:** 30–40 horas  
**Sprint Goal:** Tener un repositorio reproducible con frontend, backend y arquitectura documentada, ejecutable en VS Code.

**Backlog seleccionado:**
- **US-001 — Inicializar repositorio.** Como desarrolladora quiero levantar el proyecto con una sola guía de inicio para trabajar de forma reproducible. Tareas: Git, `README.md`, `.gitignore`, `.editorconfig`, variables de entorno de ejemplo, scripts de desarrollo, versionado.
- **US-002 — Estructura modular.** Como mantenedora quiero separar dominio, aplicación, adaptadores e infraestructura para evitar acoplamiento. Tareas: monolito modular, interfaces, diagrama de contenedores, ADR-0001.
- **US-003 — Frontend/backend mínimos.** Como desarrolladora quiero ejecutar React/TypeScript y FastAPI en local para validar la integración. Tareas: ruta `/health`, página inicial, pruebas de humo.
- **US-004 — Calidad desde el inicio.** Como desarrolladora quiero ejecutar lint, typecheck y tests básicos para impedir regresiones.
- **US-005 — Fixtures y riesgos.** Como responsable del producto quiero CV de prueba sintéticos y una matriz de riesgos de extracción, privacidad e IA.

**Aceptación:** clonación limpia + comandos documentados levantan el proyecto; CI comprueba lint y pruebas; el frontend consulta `/health`; no hay secretos en el repositorio; los ADR y el primer backlog son legibles.

**No hacer todavía:** motor IA, microservicios, vector DB, despliegue público.

## SPRINT 1 — Importar PDF, Word y LinkedIn
**Fechas:** 23 noviembre–4 diciembre 2026  
**Esfuerzo:** 75–105 horas  
**Sprint Goal:** Cargar con seguridad CV desde PDF, DOCX y datos LinkedIn aportados por el titular; permitir seleccionar fuente principal y revisar los campos extraídos.

- **US-101 — Carga segura:** validar PDF y DOCX mediante firma/estructura, tamaño, acceso propietario y contenido sospechoso; almacenar fuera de directorios públicos.
- **US-102 — Detección documental:** clasificar documento digital, escaneado o mixto; documentar confianza y limitaciones.
- **US-103 — Extracción:** utilizar PyMuPDF para PDF y lector DOCX seguro para Word; obtener texto, páginas/bloques o párrafos/tablas/enlaces; detectar secciones.
- **US-104 — Datos estructurados:** transformar contenido en JSON tipado, registrar referencias de páginas y distinguir confirmación del usuario.
- **US-105 — Previsualización:** presentar la fuente original/previsualización segura, texto extraído, advertencias y correcciones.
- **US-106 — OCR inicial:** activar OCR básico de PDF si la complejidad lo permite, o corrección manual.
- **US-107 — LinkedIn:** aceptar URL y datos profesionales descargados por el titular; explicar la limitación del enlace; prohibir scraping y contraseñas compartidas.
- **US-108 — Fuentes:** permitir importar una, dos o tres fuentes y elegir cuál es principal.
- **US-109 — Seguridad multiformato:** rechazar `.doc` no admitido, DOCX inválido y contenido activo malicioso.

**Aceptación:** fixtures sintéticos PDF simple/dos columnas/escaneado, DOCX con tablas y archivo exportado de LinkedIn (o datos simulados de prueba) se pueden cargar; los errores de lectura se informan; no se pierden archivos originales; el sistema distingue hechos por confirmar; se rechazan archivos inválidos.

## SPRINT 2 — Conciliación de fuentes y editor profesional
**Fechas:** 7–18 diciembre 2026  
**Esfuerzo:** 80–110 horas  
**Sprint Goal:** Conciliar dos o tres fuentes en un CV maestro y editar/guardar correctamente sus hechos confirmados.

- **US-201 — Modelo de perfil:** datos personales mínimos, experiencia, formación, proyectos, certificaciones, habilidades.
- **US-202 — Editor por secciones:** formularios tipados, validaciones, añadir/editar/eliminar/reordenar.
- **US-203 — WYSIWYG:** editor de descripciones mediante Tiptap/ProseMirror, sanitización, salida a JSON/HTML.
- **US-204 — Persistencia:** PostgreSQL, migraciones y guardado con control de concurrencia básico.
- **US-205 — Historial:** versión guardada y restauración de contenido anterior, sin sobrescribir originales.
- **US-206 — Accesibilidad y seguridad básica:** etiquetas, navegación por teclado, aislamiento de usuario.
- **US-207 — Normalizador:** convertir PDF, DOCX y fuente LinkedIn autorizada al mismo esquema canónico.
- **US-208 — Deduplicación:** identificar entradas equivalentes conservando trazabilidad multifuente.
- **US-209 — Conflictos:** comparar fechas, títulos, empresas y educación contradictorias y exigir resolución humana.
- **US-210 — Reconciliación incremental:** conservar fuente principal, cambios confirmados y decisiones auditadas al agregar otra fuente.

**Aceptación:** PDF + Word duplicados se unifican sin pérdida; fechas contradictorias aparecen para decisión humana; la prioridad LinkedIn no sobrescribe automáticamente datos confirmados; al editar una experiencia, recargar y volver a entrar, el dato persiste; se pueden añadir habilidades y proyectos; no se ejecuta HTML arbitrario; todo cambio se refleja en la vista previa.

## SPRINT 3 — HTML semántico y exportación PDF
**Fechas:** 4–15 enero 2027  
**Esfuerzo:** 55–75 horas  
**Sprint Goal:** Completar el MVP: fuentes PDF/Word/LinkedIn aportadas → perfil consolidado editable → HTML → PDF exportado.

- **US-301 — Renderizador de CV:** HTML semántico, diseño de una columna ATS y estilos de impresión.
- **US-302 — Exportación PDF:** renderizado reproducible mediante navegador headless con texto seleccionable.
- **US-303 — Enlaces y paginación:** encabezados, enlaces funcionales, formatos A4/Carta, control de cortes.
- **US-304 — Validación de contenido:** reextraer el PDF generado y comparar texto, orden y secciones contra el origen estructurado.
- **US-305 — E2E:** importar, corregir, editar, guardar, exportar y descargar en un flujo automatizado.

**Aceptación MVP:** la app permite importar una, dos o tres fuentes, resolver contradicciones y completar toda la tarea sin tocar el código; el PDF exportado tiene texto seleccionable y conserva la información confirmada; la demo es reproducible desde un clon nuevo.

## SPRINT 4 — Vacantes y matching basado en evidencia
**Fechas:** 18–29 enero 2027  
**Esfuerzo:** 55–80 horas  
**Sprint Goal:** Entender qué pide una oferta y qué experiencia real lo respalda.

- **US-401 — Importar vacante:** pegar descripción, guardar, editar y validar entradas.
- **US-402 — Requisitos:** extraer habilidades, seniority, idiomas, certificaciones, imprescindibles y deseables.
- **US-403 — Matching:** relacionar requisitos con hechos verificables del CV maestro.
- **US-404 — Estado explicable:** clasificar explícito, parcial, sin evidencia y pendiente de confirmación; guardar relación con experiencia de origen.
- **US-405 — Comparador:** mostrar requisitos, evidencia y huecos de información.

**Aceptación:** una vacante que pida certificación ausente la mostrará como no acreditada; ninguna coincidencia se infiere como hecho sin respaldo; cada requisito cubierto enlaza a una sección concreta del CV.

## SPRINT 5 — Adaptación inteligente con IA
**Fechas:** 1–12 febrero 2027  
**Esfuerzo:** 70–95 horas  
**Sprint Goal:** Generar un CV adaptado sin inventar experiencia, con revisión humana.

- **US-501 — Adaptador de LLM:** proveedor intercambiable, contratos estrictos y configuración de límites.
- **US-502 — Reescritura factual:** mejorar verbos y logros, sin crear fechas, métricas, títulos ni herramientas.
- **US-503 — Orden inteligente:** priorizar experiencias y habilidades relevantes conservando cronología e integridad.
- **US-504 — Control humano:** mostrar original vs sugerido, razón y evidencia, aprobar/rechazar cambios.
- **US-505 — Versionado:** guardar la adaptación y el identificador de vacante sin modificar CV maestro.
- **US-506 — Seguridad de prompts:** neutralizar instrucciones embebidas en documentos/vacantes y validar respuesta IA.

**Aceptación:** la IA no añade una habilidad inexistente en pruebas de regresión; el usuario puede rechazar sugerencias; caída del LLM no inutiliza el editor; el CV maestro queda intacto.

## SPRINT 6 — ATS, plantilla y experiencia
**Fechas:** 15–26 febrero 2027  
**Esfuerzo:** 65–95 horas  
**Sprint Goal:** Mejorar legibilidad ATS, presentación visual y accesibilidad.

- **US-601 — Diagnóstico ATS explicable:** evaluación de encabezados, estructura, texto extraíble y cobertura de requisitos; sin falsa puntuación de contratación.
- **US-602 — Sistema de diseño:** Atomic Design con tokens, componentes y variantes, plantilla sencilla y plantilla moderna.
- **US-603 — UX:** mensajes comprensibles, errores accesibles, estados de carga y teclado; español e inglés básicos.
- **US-604 — OCR reforzado:** tratar casos escaneados y de dos columnas, explicar límites y permitir correcciones.
- **US-605 — Pruebas de exportación:** validar al menos tres plantillas/variantes de CV sintéticos.
- **US-606 — LinkedIn API (condicional, posterior a beta):** fuera de los criterios de salida de S6 y beta. Solo tras aprobar permisos, privacidad, alcance y costo; conservar datos aportados por el titular y entrada manual.

**Aceptación:** un usuario comprende qué requisitos cubre y cuáles no; los PDF generados se pueden leer y extraer; el sistema reporta limitaciones en lugar de afirmar compatibilidad ATS universal.

## SPRINT 7 — Beta robusta
**Fechas:** 1–12 marzo 2027  
**Esfuerzo:** 75–110 horas  
**Sprint Goal:** Preparar una beta privada que sea observable, segura y recuperable.

- **US-701 — Observabilidad:** métricas, logs y trazas correlacionadas; evitar registrar datos personales sensibles.
- **US-702 — DevSecOps:** escaneo de dependencias, secretos, contenedores y controles de autorización.
- **US-703 — Resiliencia:** timeout, retry apropiado, colas, rate limits y gestión de errores del LLM y OCR.
- **US-704 — Continuidad:** backup de base de datos y verificación documentada de restauración en entorno de pruebas.
- **US-705 — E2E y rendimiento:** importar, editar, adaptar, aceptar y exportar; medir latencias y tasas de error reales.
- **US-706 — Documentación y revisión:** README, guía de operación, ADR, matriz de riesgos y backlog restante.

**Aceptación:** pruebas CI verdes; restauración ensayada; errores y latencia observables; no hay secretos en código; no existen vulnerabilidades críticas conocidas sin mitigación; el producto se puede demostrar a usuarios de prueba con documentación y límites explícitos.

---

## Historias añadidas por la revisión 1.2

- **US-006 — Calidad reproducible (S0):** ADR-0003, Biome, Ruff, mypy estricto,
  TypeScript, cobertura y validador SRS. RNF-016/017; CP-52.
- **US-110 — Identidad completa (S1-A):** alta, verificación, recuperación, MFA,
  cierre y vencimiento; RF-005/077–080; CP-28–CP-32.
- **US-111 — Privacidad y portabilidad (S1-A/S2):** responsable, jurisdicción,
  aviso, retención y encargados; RF-082/083; CP-50.
- **US-112 — Trabajos controlados (S1):** estados, reintentos, cancelación,
  idempotencia y avisos internos; RF-059/060/084, RNF-030; CP-35/44/45/57.
- **US-113 — Puerta de seguridad (S1-A):** autorización, CSRF, rate limiting,
  secretos, TLS y flags apagados; RF-085, RNF-028/029/031; CP-14/32/55/56.
- **US-507 — Gobierno IA (S5):** manifiesto, presupuesto, circuit breaker,
  evaluación factual y sesgos; RF-081/086, RNF-033/034; CP-48/49/54.
- **US-707 — Seguridad y liberación beta (S7):** pentest, decisión WAF,
  migraciones compatibles, liberación gradual o blue-green y rollback;
  RNF-032/035; CP-55/56.

Puntos y horas por historia quedan pendientes de refinamiento. Cada US tiene
CP en `docs/TRAZABILIDAD_HISTORIAS_v1.2.md`. Un enlace no acredita Done.

## Definition of Ready (para llevar una historia al sprint)

- Explica valor para el usuario.
- Incluye criterios de aceptación comprobables.
- Identifica dependencias y datos de prueba.
- Tiene alcance factible dentro del sprint.
- La desarrolladora comprende cómo mostrarla funcionando.

## Definition of Done global

Una historia solo llega a **Done** cuando:
1. El cambio está implementado y permite realizar la acción real.
2. Existen pruebas automatizadas apropiadas para el cambio y están verdes.
3. Lint y typecheck pasan.
4. No se introducen secretos, exposición de datos ni errores críticos conocidos.
5. La documentación pertinente se actualiza.
6. El cambio demuestra el criterio de aceptación en local.
7. La funcionalidad está integrada en la rama principal o en un incremento integrable, no aislada en una maqueta.
8. La Product Owner aprueba el resultado de negocio cuando corresponde.

## Métricas Scrum y producto

**Scrum:** historias terminadas vs comprometidas; puntos completados por sprint (velocidad local); trabajo bloqueado; cambios de alcance; defectos escapados; lead time. Velocidad no es una métrica de productividad entre equipos.

**Producto:** porcentaje de PDFs importados; tasa de extracción con corrección manual; tiempo hasta primer CV editable; errores de exportación; coincidencias con evidencia; porcentaje de sugerencias IA rechazadas; falsedades detectadas en test; latencia p95; costo por análisis.

No establecer valores de referencia o metas numéricas ficticias. Medir durante los primeros sprints y fijar límites razonables según resultados.

## Riesgos y mitigación

1. **PDF complejo/escaneado:** OCR selectivo, prueba por tipos, revisión humana; evitar prometer precisión universal.
2. **Alucinaciones IA:** JSON validado, hechos confirmados, trazabilidad de evidencias y aprobación obligatoria.
3. **Sobrealcance:** MVP documental primero y postergar diseño sofisticado, conectores e integraciones no esenciales.
4. **Datos personales:** mínimos permisos, almacenamiento privado, borrado y prueba de aislamiento.
5. **Costo de IA:** límites por usuario, medición y mock en tests; no llamar LLM en pruebas rutinarias.
6. **Disponibilidad part-time:** menos historias por sprint, mismo ciclo de inspección y adaptación; no acumular trabajo incompleto.
7. **Deuda técnica:** CI desde S0, tests por historia y mejora continua en retrospectivas.

## Stack de referencia — revisar ADR-0001 a ADR-0005

- React + TypeScript en modo estricto + Vite o Next.js, según necesidades reales.
- Tiptap/ProseMirror para editor.
- Python + FastAPI + Pydantic para dominio de documentos e IA.
- PostgreSQL para persistencia.
- PyMuPDF para PDF digital y OCR selectivo para escaneados.
- Playwright/Chromium para exportación y E2E.
- GitHub Actions para CI; GitHub Projects para tablero Scrum.
- OpenTelemetry para instrumentación en la fase operativa, desde interfaces preparadas en sprints iniciales.

La selección final debe justificar dependencias, versión actual, licencia, seguridad y costo. Empezar con monolito modular; no añadir microservicios ni vector DB sin necesidad demostrada.

## Instrucción para el agente de VS Code — Sprint 0

> Actúa como arquitecto de software y desarrollador full-stack senior. Este repositorio corresponde a una plataforma de CV con IA que debe seguir el documento `PLAN_SCRUM_CV_IA_VSCODE.md`. Implementa exclusivamente el Sprint 0. Primero inspecciona el repositorio y reporta lo que ya existe. Propón un monolito modular con frontend TypeScript y backend FastAPI. Define ADR-0001, estructura de carpetas, scripts locales, variables de entorno de ejemplo, README, ejemplo de endpoint `/health`, pruebas de humo, lint, typecheck y pipeline CI básica. No introduzcas la lógica de IA ni desplegues nada. No inventes resultados de pruebas: ejecuta los comandos y deja evidencia de los resultados y archivos modificados. Termina con demo local reproducible, checklist de aceptación y pendientes del Sprint 1. Antes de modificar o eliminar archivos existentes, inspecciona su propósito.

## Próximo paso histórico — consultar CONTINUAR.md para el estado actual

1. Crear una carpeta de proyecto en VS Code y un repositorio Git.
2. Copiar este archivo como `PLAN_SCRUM_CV_IA_VSCODE.md` a la raíz.
3. Crear el tablero GitHub Projects con las columnas indicadas.
4. Ejecutar solamente el prompt de Sprint 0.
5. Revisar los criterios de aceptación antes de iniciar Sprint 1.

## Referencias de principios

- Scrum Guide 2020, Schwaber y Sutherland.
- *Clean Architecture*, Robert C. Martin.
- *Clean Code*, Robert C. Martin.
- *Atomic Design*, Brad Frost.
- *El libro negro del programador*, Rafael Gómez Blanes.
- *TypeScript Handbook* (edición proporcionada, correspondiente a TS 4.9; comprobar documentación actual para detalles de versión).

**Nota:** las referencias proporcionan principios de ingeniería y diseño; las estimaciones de horas y la organización del backlog son propuestas propias del plan, no cifras procedentes de los libros.


## Restricción y decisión de integración LinkedIn (2026)

La URL del perfil se acepta como referencia desde S1; la obtención integral automática de experiencias requiere acceso permitido. El producto ofrecerá importación de datos descargados por el propio miembro, entrada manual y, solo si se obtiene autorización, APIs oficiales. No ejecutar scraping o suplantación de sesiones. Fuentes verificadas: https://learn.microsoft.com/en-us/linkedin/shared/integrations/people/profile-api y https://www.linkedin.com/help/linkedin/answer/a1339364 . La planificación está sujeta a incertidumbre de proveedor, compatibilidad de formatos exportados y velocidad real del proyecto.
