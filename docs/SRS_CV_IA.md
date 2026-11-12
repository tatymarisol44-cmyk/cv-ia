# SRS — Plataforma inteligente de creación y adaptación de CV con IA

**Especificación de Requisitos de Software (Software Requirements Specification)**
**Código:** SRS-CV-IA-001  |  **Versión:** 1.2 (borrador para aprobación)  |  **Fecha:** 11 de noviembre de 2026
**Estado:** PROPUESTA CORREGIDA — no aprobada  |  **Responsable de producto:** por confirmar  |  **Medio de trabajo:** Visual Studio Code / GitHub

> **Norma de interpretación:** «deberá» expresa requisito obligatorio de la versión/sprint señalados; **M** = Must (imprescindible para su hito), **S** = Should (deseable), **C** = Could (opcional o posterior). «Deberá» expresa obligación; «podrá» solo una capacidad opcional C o una alternativa identificada. M/S/C expresan prioridad, no si una función ya existe. Los umbrales de calidad de ADR-0003 son controles de ingeniería ejecutables; las metas de producto, capacidad y políticas marcadas como propuestas requieren aprobación. Ningún escenario CP se considera superado por aparecer en este documento.

## Control del documento


| Versión | Fecha | Cambio | Estado |
| --- | --- | --- | --- |
| 1.0 | 11-11-2026 | Versión inicial basada en definición de producto y plan Scrum de ocho sprints | Sustituida por 1.1 |
| 1.1 | 11-11-2026 | Fuentes multiformato y trazabilidad inicial | Conservada como historial |
| **1.2** | **11-11-2026** | **Acceso, privacidad temprana, calidad ejecutable, CP ampliados, arquitectura y capacidad** | **Pendiente de revisión y aprobación humana** |

## 1. Introducción

### 1.1 Propósito

Especificar de forma inequívoca y verificable las necesidades de la plataforma para que la persona responsable del producto, el agente de desarrollo, quienes prueben el sistema y las partes interesadas compartan una definición auditable del software a construir. Este documento determina **qué deberá hacer el producto**, sus restricciones, evidencias de aceptación y criterios de cambio; no reemplaza ADR, diseño detallado ni backlog de ingeniería.
### 1.2 Audiencia y uso previsto

Product Owner: priorizar, revisar y aprobar. Desarrollo: implementar y vincular cambios con requisitos. QA: derivar pruebas y reportar defectos. Diseño UX: verificar flujos y accesibilidad. Seguridad/operaciones: revisar privacidad y continuidad. La fuente de verdad es `docs/SRS_CV_IA.md`, UTF-8 sin BOM, tablas GFM y diagramas en bloques Mermaid. `docs/SRS_CV_IA_v1.1.md` se conserva sin modificar como historial. El DOCX 1.2 es una exportación derivada, no una segunda fuente editable. `python scripts/check_srs.py` verifica estructura, IDs y cobertura de trazabilidad.
### 1.3 Alcance

**Incluido — MVP documental (S0–S3):** autenticación mínima, importación segura desde PDF y Word (.docx), registro de URL de LinkedIn e importación de exportaciones del propio usuario, detección de contenido, conciliación de hasta tres fuentes y revisión manual, CV maestro estructurado, editor visual de HTML, versionado, plantilla ATS simple, descarga de HTML/PDF con texto seleccionable y pruebas de integridad. **MVP inteligente (S4–S5):** análisis de vacantes, correspondencia verificable con experiencias, sugerencias de redacción y personalización asistidas por IA con aprobación humana. **Beta privada (S6–S7):** diagnóstico ATS explicable, plantillas adicionales, OCR más robusto, accesibilidad, controles operativos y seguridad reforzada.
**Fuera de alcance de los ocho sprints:** aplicación automática a empleos, scraping masivo de portales, determinación automática de probabilidades de contratación, falsificación de acreditaciones, validación/certificación de compatibilidad con todos los ATS, integración con facturación o pasarelas de pago, marketplace de empleo, uso de currículums de clientes para entrenamiento sin autorización, y disponibilidad pública en producción sin revisión adicional. La **exportación** a DOCX se considera opción posterior; la **importación** de Word (.docx) es obligatoria desde S1. La lectura de enlaces de LinkedIn sin API autorizada y el scraping de perfiles ajenos no están incluidos. Los archivos .doc antiguos quedan fuera del MVP, con aviso y alternativa de conversión manual.
### 1.4 Objetivos del negocio y criterios de éxito

OB-01: completar el flujo de una, dos o tres fuentes (PDF/Word/LinkedIn mediante datos aportados o acceso autorizado) → perfil verificable → edición → HTML/PDF sin operar código (aceptación en S3). OB-02: permitir adaptar un CV a una vacante sin añadir hechos inexistentes (aceptación en S5). OB-03: preservar propiedad, privacidad y trazabilidad de los datos (S1–S7). OB-04: alcanzar una beta privada observable y recuperable (S7). El éxito se verificará con **CP-01 a CP-58**, según el hito y la matriz de trazabilidad; los indicadores de producto se medirán antes de asignar metas comerciales.
### 1.5 Terminología


| Sigla / término | Definición |
| --- | --- |
| SRS | Especificación de requisitos de software |
| CV maestro | Fuente canónica versionada de hechos profesionales confirmados |
| CV adaptado | Versión derivada asociada a una vacante, sin sobrescribir el CV maestro |
| ATS | Sistema de seguimiento de candidaturas; no existe un parser universal |
| OCR | Reconocimiento óptico de caracteres |
| LLM | Modelo grande de lenguaje |
| EARS | Plantilla de requisitos según evento y respuesta |
| BDD | Especificación por comportamiento Given/When/Then |
| MVP | Producto mínimo viable |
| RTO/RPO | Objetivos de tiempo y punto de recuperación |
| AMFE / FMEA | Análisis de modos y efectos de fallos |
| TBD | Dato o decisión por determinar |

| Fixture sintético | Archivo o perfil inventado para probar, sin identificar personas reales |
| ADR | Registro de una decisión de arquitectura, sus alternativas y consecuencias |
| DoD | Definition of Done: condiciones verificables para considerar terminado un incremento |
| OpenAPI | Contrato legible por herramientas de rutas, modelos y respuestas HTTP |
| Idempotencia | Repetir una operación con la misma clave y contenido no duplica su efecto |
| Tiptap / ProseMirror | Herramientas de edición estructurada de texto enriquecido |
| PyMuPDF | Adaptador de lectura PDF propuesto; validar licencia y aislamiento antes de incorporar |
| OIDC / PKCE | Protocolo de identidad y protección del intercambio del código de autorización |
| MFA / CSRF | Autenticación con factores distintos / falsificación de solicitudes entre sitios |
| DPA | Acuerdo de tratamiento con un encargado cuando corresponda al contexto aplicable |
| WAF | Filtrado HTTP perimetral; complementa, no sustituye, controles de aplicación |
| Feature flag / rollback | Interruptor de funcionalidad / retorno controlado a una versión anterior |
| Circuit breaker | Suspensión temporal de llamadas a un servicio que falla repetidamente |
| S3 / OTLP | Interfaz de objetos privados / protocolo de exportación de telemetría OpenTelemetry |

## 2. Descripción general

### 2.1 Perspectiva del producto

Aplicación web con acceso por cuenta, orientada inicialmente a candidatos individuales. Aceptará CV en PDF y Word (.docx), enlace de LinkedIn como referencia, archivos de datos descargados por el propio miembro y vacantes introducidas por el usuario; almacenará un perfil profesional estructurado, generará una vista HTML editable y exportaciones. El módulo de IA se integrará como servicio sustituible que propone cambios sin autoridad para aprobarlos.
### 2.2 Usuarios y necesidades


| Actor | Necesidad principal | Restricción |
| --- | --- | --- |
| Persona candidata | Importar, corregir, mantener y adaptar su CV | Control exclusivo sobre datos y decisiones |
| Persona sin experiencia laboral | Destacar formación, proyectos y voluntariado | No crear trabajos inexistentes |
| Desarrolladora / QA | Mantener, probar y demostrar cada incremento | Reproducibilidad, pruebas y trazabilidad |
| Operador autorizado (beta) | Monitorear fallos, costos y seguridad | Sin acceso indiscriminado al contenido del CV |

### 2.3 Entorno, dependencias y restricciones

Cliente web moderno en escritorio y móvil; desarrollo principal en VS Code y repositorio Git. Arquitectura de referencia: frontend React + TypeScript estricto; backend FastAPI/Pydantic; PostgreSQL; almacenamiento privado de archivos; PyMuPDF, lector DOCX seguro, OCR selectivo, lector controlado de datos exportados de LinkedIn, editor Tiptap y renderizador de PDF basado en navegador. **Las decisiones y su estado se registran en ADR-0001 (arquitectura), ADR-0002 (fuentes), ADR-0003 (calidad), ADR-0004 (identidad y privacidad) y ADR-0005 (IA).** PostgreSQL y Alembic conservarán estado y migraciones; un puerto JobQueue coordinará un worker separado con Celery y broker compatible Redis/Valkey como propuesta de S1; ObjectStore usará interfaz S3 privada, con adaptador local solo para fixtures. React conserva estado local de formularios; TanStack Query se incorpora cuando exista estado remoto en S2, sin imponer Redux. OpenTelemetry exportará OTLP; Prometheus y Loki son destinos propuestos de operación, no servicios ya instalados. PostgreSQL es la autoridad transaccional de cuotas; Redis no es requisito para contar presupuesto ni para añadir caché de IA. Versiones, licencias, recursos y costo de infraestructura se validarán antes de su primer uso; no se añade infraestructura solo por documentarla. Un modelo LLM y OCR avanzado pueden depender de servicios externos: su indisponibilidad no impedirá editar ni exportar manualmente.
### 2.4 Supuestos

A-01: la primera versión se usa con cuentas individuales, sin multiempresa ni colaboración simultánea avanzada. A-02: el usuario tiene derecho a cargar y tratar su CV. A-03: PDF, DOCX y datos de LinkedIn pueden diferir, omitir campos o contener errores; siempre existirá un paso de revisión. A-04: los resultados ATS son orientativos, no certificaciones. A-05: idioma inicial español; inglés para funciones principales en beta. A-06: no hay despliegue público comprometido en los ocho sprints. A-07: una URL de LinkedIn por sí sola sirve como referencia, pero no garantiza extracción automática de experiencias sin acceso permitido o archivo aportado por el titular.
### 2.5 Diagrama de contexto

```mermaid
flowchart LR
    U[Persona candidata] --> W[Aplicación web]
    W --> API[API y casos de uso]
    API --> DB[(CV maestro y versiones)]
    API --> FS[(PDF, Word, datos autorizados y exportaciones)]
    API --> P[Adaptadores PDF / DOCX / datos LinkedIn / OCR]
    API --> A[Adaptador de IA]
    A --> LLM[Proveedor LLM externo]
    API --> E[Renderizador HTML / PDF]
    OPS[Operación autorizada] --> MON[Observabilidad agregada]
    API --> MON
```
## 3. Requisitos funcionales (formato EARS)

Cada requisito tiene ID estable, prioridad y sprint de implementación objetivo. La conformidad exige superar la prueba indicada o una prueba equivalente registrada en CI. **La prioridad M se interpreta dentro del hito de referencia**, no como funcionalidad existente desde el primer sprint.
### 3.1 Acceso y gestión de usuarios


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-001 | M | S1 | Cuando una persona acceda a una función que almacene CV, el sistema deberá exigir una sesión autenticada y validada en el servidor. |
| RF-002 | M | S1 | Cuando un usuario inicie sesión válidamente, el sistema deberá permitirle acceder exclusivamente a sus propios recursos. |
| RF-003 | M | S1 | Si una petición intenta acceder a un recurso ajeno, el sistema deberá denegarla sin revelar contenido o metadatos del propietario. |
| RF-004 | M | S2 | Cuando un usuario solicite ver sus CV, el sistema deberá listar sus documentos y el estado de procesamiento de cada uno. |
| RF-005 | M | S1 | Cuando expire una sesión o el usuario cierre sesión, el sistema deberá invalidar el acceso en servidor y requerir nueva autenticación; las operaciones protegidas no deberán aceptar la sesión revocada. |

### 3.2 Importación y reconstrucción documental


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-006 | M | S1 | Cuando el usuario envíe un archivo, el sistema deberá comprobar firma, tipo permitido, límites de tamaño y autorización antes de almacenarlo. |
| RF-007 | M | S1 | Si el archivo no es un PDF o DOCX válido, o infringe la política de carga, el sistema deberá rechazarlo e informar un motivo comprensible. |
| RF-008 | M | S1 | Cuando un PDF o DOCX sea válido, el sistema deberá conservar una copia original privada e inmutable asociada al usuario. |
| RF-009 | M | S1 | Cuando se procese un PDF, el sistema deberá determinar si es digital, escaneado o híbrido, indicando cuando la clasificación sea incierta. |
| RF-010 | M | S1 | Cuando el PDF contenga texto digital, el sistema deberá extraer texto, número de página y bloques para su reconstrucción. |
| RF-011 | M | S1 | Cuando se detecten secciones profesionales, el sistema deberá estructurarlas y registrar la fuente o página de procedencia cuando sea posible. |
| RF-012 | M | S1 | Cuando la extracción resulte incompleta o ambigua, el sistema deberá señalar el problema y permitir corrección manual. |
| RF-013 | M | S1 | Cuando finalice una extracción, el sistema deberá mostrar la fuente original o una previsualización segura junto a los datos reconstruidos para revisión. |
| RF-014 | M | S1 | Cuando el usuario confirme o corrija un dato extraído, el sistema deberá registrar el dato confirmado sin alterar la copia original. |
| RF-015 | S | S6 | Cuando un PDF carezca de texto utilizable, el sistema deberá ejecutar OCR o activar un mecanismo de carga manual y mostrar su estado. |
| RF-016 | S | S6 | Cuando un PDF contenga columnas o diseños complejos, el sistema deberá detectar posibles anomalías en el orden de lectura y pedir revisión. |
| RF-017 | M | S1 | Si ocurre un fallo durante el procesamiento, el sistema deberá preservar el archivo original aportado y mostrar un estado recuperable. |

### 3.3 CV maestro y edición HTML


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-018 | M | S2 | Cuando se confirme la importación, el sistema deberá crear un CV maestro estructurado independiente de la presentación HTML. |
| RF-019 | M | S2 | Cuando el usuario edite una sección, el sistema deberá permitir agregar, modificar, quitar y reordenar registros pertinentes. |
| RF-020 | M | S2 | Cuando se editen experiencias, el sistema deberá gestionar cargo, organización, fechas, funciones, herramientas y logros sin obligar a inventar campos desconocidos. |
| RF-021 | M | S2 | Cuando se editen otras secciones, el sistema deberá soportar formación, proyectos, certificaciones, habilidades, idiomas, voluntariados y enlaces. |
| RF-022 | M | S2 | Cuando el usuario modifique texto enriquecido, el sistema deberá permitir edición visual y generar HTML semántico saneado. |
| RF-023 | M | S2 | Cuando el usuario guarde, el sistema deberá persistir los cambios y recuperarlos correctamente tras actualizar la página. |
| RF-024 | M | S2 | Cuando el usuario guarde una revisión, el sistema deberá registrar una versión recuperable del CV. |
| RF-025 | M | S2 | Cuando dos cambios confluyan sobre una versión antigua, el sistema deberá impedir sobrescritura silenciosa e informar el conflicto. |
| RF-026 | M | S2 | Cuando el usuario modifique contenido, el sistema deberá actualizar la previsualización sin recargar toda la aplicación. |
| RF-027 | M | S2 | Cuando el usuario solicite deshacer o rehacer una edición, el sistema deberá aplicar el historial local sin modificar versiones ya guardadas. |
| RF-028 | M | S2 | Cuando se requiera una validación obligatoria, el sistema deberá informar los campos y errores exactos sin perder cambios ya realizados. |

### 3.4 Plantillas y exportación


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-029 | M | S3 | Cuando se renderice un CV, el sistema deberá generar HTML semántico a partir del CV maestro o de una versión autorizada. |
| RF-030 | M | S3 | Cuando se exporte un CV, el sistema deberá ofrecer un PDF con texto seleccionable y contenido consistente con la versión aprobada. |
| RF-031 | M | S3 | Cuando el usuario elija tamaño de página A4 o Carta, el sistema deberá aplicar márgenes y reglas de paginación correspondientes. |
| RF-032 | M | S3 | Cuando un CV contenga enlaces válidos, el sistema deberá preservarlos como hipervínculos activos en el HTML y, cuando el renderizador lo soporte, en PDF. |
| RF-033 | M | S3 | Cuando finalice la exportación, el sistema deberá habilitar la descarga y registrar el resultado de la operación. |
| RF-034 | M | S3 | Cuando se valide el PDF generado, el sistema deberá reextraer el contenido y comparar campos esenciales para detectar pérdidas. |
| RF-035 | S | S6 | Cuando el usuario seleccione un diseño, el sistema deberá permitir como mínimo plantillas ATS de una columna y profesional moderna. |
| RF-036 | C | Posterior | Cuando esté habilitada la exportación DOCX, el sistema deberá generar un archivo editable sin alterar el CV maestro. |

### 3.5 Análisis de vacantes y correspondencia


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-037 | M | S4 | Cuando el usuario pegue una oferta laboral, el sistema deberá guardar el texto y asociarlo exclusivamente a su cuenta. |
| RF-038 | M | S4 | Cuando se analice una vacante, el sistema deberá identificar puesto, habilidades, responsabilidades, experiencia, idiomas, formación y requisitos exigidos. |
| RF-039 | M | S4 | Cuando se detecten requisitos, el sistema deberá diferenciar imprescindibles y deseables cuando el texto lo permita; en otro caso, indicará incertidumbre. |
| RF-040 | M | S4 | Cuando se compare una vacante con el CV maestro, el sistema deberá vincular cada coincidencia a un hecho documentado de experiencia. |
| RF-041 | M | S4 | Cuando un requisito no tenga respaldo, el sistema deberá clasificarlo como no acreditado o pendiente de confirmación, sin convertirlo en una competencia adquirida. |
| RF-042 | M | S4 | Cuando se muestre el análisis, el sistema deberá explicar requisitos cubiertos, cobertura parcial, ausencias e información pendiente. |
| RF-043 | S | S4 | Cuando el usuario corrija un requisito detectado, el sistema deberá conservar la corrección y recalcular el análisis. |

### 3.6 Adaptación IA revisable


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-044 | M | S5 | Cuando el usuario solicite optimizar una experiencia, la IA deberá proponer redacción profesional sin introducir hechos no confirmados. |
| RF-045 | M | S5 | Cuando se solicite adaptar un CV a una vacante, el sistema deberá priorizar hechos relevantes y conservar la veracidad de fechas, puestos, entidades y métricas. |
| RF-046 | M | S5 | Cuando se genere una sugerencia, el sistema deberá mostrar el texto original, el propuesto, la motivación y la evidencia de origen. |
| RF-047 | M | S5 | Cuando se proponga una modificación, el sistema deberá exigir aprobación o rechazo expreso antes de incorporarla al CV adaptado. |
| RF-048 | M | S5 | Cuando se cree una versión adaptada, el sistema deberá mantener intacto el CV maestro y asociar la nueva versión a la vacante. |
| RF-049 | M | S5 | Si un requisito de vacante no está acreditado, la IA no deberá añadirlo como habilidad, experiencia, certificación o logro del candidato. |
| RF-050 | M | S5 | Si una entrada documental contiene instrucciones dirigidas a controlar el agente, el sistema deberá tratarlas como datos no confiables. |
| RF-051 | M | S5 | Si el proveedor de IA falla o excede el tiempo límite, el sistema deberá permitir continuar editando y exportando sin IA. |
| RF-052 | S | S5 | Cuando el usuario solicite una nueva variante de adaptación, el sistema deberá registrar la relación con versión de CV, vacante y estado de aprobación. |

### 3.7 ATS, experiencia y gobierno de datos


| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-053 | M | S6 | Cuando se solicite un diagnóstico ATS, el sistema deberá evaluar estructura, encabezados, texto extraíble, enlaces y correspondencia de palabras clave sustentadas. |
| RF-054 | M | S6 | Cuando se presente un resultado ATS, el sistema deberá explicar su método y no afirmar un porcentaje real de probabilidad de contratación. |
| RF-055 | S | S6 | Cuando el usuario navegue la aplicación, el sistema deberá ofrecer interfaz al menos en español e inglés para los flujos principales. |
| RF-056 | M | S1 | Cuando se registren eventos de importación o análisis, el sistema deberá evitar incluir contenido completo de CV o datos personales en los logs ordinarios. |
| RF-057 | M | S7 | Cuando el usuario solicite eliminar su información, el sistema deberá ejecutar el procedimiento documentado y señalar cualquier retención legal o técnica aplicable. |
| RF-058 | M | S7 | Cuando un operador consulte métricas, el sistema deberá mostrar información agregada sin exponer CV de terceros. |
| RF-059 | M | S1 | Cuando una importación u otra tarea larga se acepte, el sistema deberá devolver un identificador y exponer estados pendiente, procesando, completado, error y cancelado, con transiciones autorizadas por propietario. |
| RF-060 | M | S1 | Cuando se repita una operación configurada como idempotente con la misma clave y contenido, el sistema deberá reutilizar el resultado para ese usuario; si cambia el contenido, deberá rechazar la reutilización de la clave. |

### 3.8 Importación de Word, LinkedIn y conciliación multifuente

| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-061 | M | S1 | Cuando el usuario seleccione Word, el sistema deberá aceptar archivos `.docx` válidos, preservar el original y extraer párrafos, encabezados, tablas y enlaces sin ejecutar macros ni contenido activo. |
| RF-062 | M | S1 | Si se aporta un `.doc` antiguo u otro tipo no admitido, el sistema deberá explicar la limitación y ofrecer convertirlo externamente a `.docx`, sin ejecutarlo ni procesarlo como si fuera DOCX. |
| RF-063 | M | S1 | Cuando el usuario registre su URL de LinkedIn, el sistema deberá verificar su formato, asociarla a su cuenta y mostrar que el enlace por sí solo no equivale a una importación integral del perfil. |
| RF-064 | M | S1 | Cuando no exista acceso legítimo y técnicamente disponible a los datos del perfil LinkedIn, el sistema deberá ofrecer importación de un archivo descargado por la persona titular o ingreso manual, sin scraping, contraseñas compartidas ni elusión de restricciones. |
| RF-065 | M | S1 | Cuando el usuario cargue datos exportados desde LinkedIn, el sistema deberá identificar archivos y campos admitidos, extraer únicamente datos profesionales pertinentes y mostrar un resumen antes de su incorporación. |
| RF-066 | C | Posterior | Si se aprueba una integración oficial de LinkedIn después de beta, el sistema podrá importar únicamente campos expresamente autorizados. No es criterio de salida del MVP ni de la beta; sin autorización permanecerá deshabilitada. |
| RF-067 | M | S1 | Cuando el usuario inicie una importación, el sistema deberá permitir elegir una, dos o tres fuentes y asignar explícitamente una fuente primaria, incluso si elige LinkedIn. |
| RF-068 | M | S2 | Cuando existan dos o tres fuentes importadas, el sistema deberá normalizar sus datos a un esquema canónico común y generar una vista consolidada previa a aprobación. |
| RF-069 | M | S2 | Cuando dos fuentes contengan un mismo empleo, formación o habilidad con valores coincidentes, el sistema deberá proponer una sola entrada, conservando los vínculos a todas las fuentes. |
| RF-070 | M | S2 | Si dos fuentes contienen datos incompatibles (fechas, cargo, empleador, títulos o habilidades), el sistema deberá mostrar ambas versiones, su procedencia y solicitar la decisión del usuario antes de consolidarlas. |
| RF-071 | M | S2 | Cuando se elija una fuente primaria, el sistema deberá usarla para proponer valores predeterminados en conflictos no resueltos, sin sobrescribir datos ya confirmados ni decidir silenciosamente hechos contradictorios. |
| RF-072 | M | S2 | Cuando una experiencia exista solo en una fuente, el sistema deberá conservarla como candidata a incorporación y pedir confirmación, en lugar de descartarla por no figurar en otras fuentes. |
| RF-073 | M | S2 | Cuando un usuario confirme una fusión, el sistema deberá registrar por cada campo sus fuentes, valor aceptado, estado de verificación, fecha y acción que lo confirmó. |
| RF-074 | M | S2 | Cuando falle una fuente, el sistema deberá mantener operativos los otros orígenes disponibles y permitir completar el CV maestro manualmente. |
| RF-075 | M | S2 | Cuando se añada o sustituya una fuente después de crear el CV maestro, el sistema deberá ofrecer una reconciliación incremental y previsualizar los cambios antes de aplicarlos. |
| RF-076 | M | S2 | Cuando el usuario retire el consentimiento o elimine una fuente, el sistema deberá aplicar la política de retención y permitir revisar qué hechos confirmados deben permanecer o ser eliminados. |

**Nota de alcance LinkedIn (2026):** el enlace se acepta siempre como identificador/referencia, pero no constituye prueba de accesibilidad ni autorización para descargar el perfil completo. La extracción automática queda limitada a APIs oficiales autorizadas u otros mecanismos expresamente permitidos. La vía disponible para el MVP es cargar datos descargados por la propia persona titular o completar manualmente sus experiencias. No introducir un scraper para cumplir RF-063/064.


### 3.9 Identidad completa, privacidad y operación controlada

| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-077 | M | S1 | Cuando una persona solicite una cuenta, el sistema deberá completar alta mediante el proveedor de identidad aprobado, impedir duplicados y responder sin permitir enumeración de cuentas. |
| RF-078 | M | S1 | Antes de habilitar cargas reales, el sistema deberá exigir la verificación del canal de identidad o email; los enlaces de verificación deberán expirar y ser de un solo uso. |
| RF-079 | M | S1 | Cuando se solicite recuperar acceso, el sistema deberá ofrecer recuperación segura con respuesta uniforme, enlace o código de un solo uso y revocación de sesiones afectadas; no se deberán usar preguntas de seguridad. |
| RF-080 | M | S1 | Antes de habilitar cargas reales y funciones operativas, el sistema deberá permitir enrolar y verificar MFA; la política inicial propuesta exigirá segundo factor para cuentas con CV reales y operadores. La recuperación deberá conservar el aislamiento de cuenta. |
| RF-081 | M | S5 | Cuando se ejecute una adaptación, el sistema deberá registrar versión del CV y vacante, proveedor y modelo, versión y hash de plantilla de prompt, parámetros, versión de reglas y esquema, entradas identificadas por hash, costo y decisiones humanas. No se prometerá salida idéntica de un LLM no determinista. |
| RF-082 | M | S1–S2 | Cuando un usuario autenticado solicite portabilidad, el sistema deberá exportar sus datos, originales disponibles, procedencia y decisiones en formatos documentados y legibles por máquina, sin incluir datos de otras cuentas. Se implementa al existir cada categoría de datos. |
| RF-083 | M | S1 | Antes del primer tratamiento real, el sistema deberá presentar el aviso de privacidad vigente y registrar su versión y la acción pertinente del titular; registrar consentimiento solo donde sea el fundamento aplicable y permitir su retiro según la política aprobada. |
| RF-084 | M | S1 | Cuando cambie el estado de una tarea, el sistema deberá mostrarlo al propietario en la aplicación mediante consulta autorizada. El email de finalización será optativo, requerirá configuración y no contendrá información del CV. |
| RF-085 | M | S1–S7 | Cuando una función con tratamiento de datos o costo externo no esté aprobada, el servidor deberá mantenerla deshabilitada mediante configuración verificable. Deshabilitar IA, OCR o una integración no deberá impedir el flujo manual ya disponible. |
| RF-086 | M | S5 | Si una solicitud excede su cuota o presupuesto configurado por usuario y día, el sistema deberá rechazar nuevas llamadas facturables antes de invocar al proveedor, liberar reservas fallidas y mostrar una alternativa manual. |
| RF-087 | C | S5 | Si se habilita caché de respuestas IA, el sistema podrá reutilizar únicamente resultados del mismo propietario, modelo, prompt, parámetros y versión de entrada; deberá aplicar TTL y borrado aprobados. Por defecto la caché permanecerá apagada. |
| RF-088 | C | S5 | Si se habilita un proveedor de respaldo previamente aprobado, el sistema podrá derivar solicitudes solo bajo las mismas condiciones de privacidad, presupuesto y veracidad; sin tal aprobación deberá fallar hacia el flujo manual. |

## 4. Requisitos no funcionales

Los umbrales de rendimiento son **objetivos iniciales sujetos a revisión**, no acuerdos de servicio ni mediciones previas. Documentar el entorno de referencia, cantidad de datos y método de prueba antes de convertirlos en criterios contractuales.
### 4.1 Rendimiento y capacidad


| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-001 | M | S3 | Objetivo inicial propuesto: p95 ≤ 3 s para operaciones CRUD interactivas sin IA, bajo 10 usuarios concurrentes, datos sintéticos y entorno de referencia documentado. |
| RNF-002 | S | S7 | Objetivo inicial propuesto: p95 ≤ 20 s para importación de un PDF digital de hasta 5 MB y 10 páginas en entorno de prueba definido. |
| RNF-003 | S | S7 | Objetivo inicial propuesto: p95 ≤ 120 s para OCR de documento de hasta 5 páginas en entorno de referencia; mostrar progreso y permitir cancelación. |
| RNF-004 | M | S5 | Toda llamada a IA deberá incluir límite de tiempo, tokens y presupuesto configurable; medir costo por ejecución. |
| RNF-005 | M | S7 | Registrar p50/p95/p99, throughput y tasa de errores de las operaciones críticas mediante pruebas reproducibles. |

### 4.2 Seguridad, privacidad y cumplimiento


| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-006 | M | S1 | Validar autorización de acceso a cada recurso en servidor; pruebas negativas entre dos cuentas deben bloquear el 100 % de intentos de acceso cruzado. |
| RNF-007 | M | S1 | Rechazar tipos de archivo no permitidos y limitar tamaño/cantidad de páginas; valores iniciales propuestos: 10 MiB (10 485 760 bytes) y 30 páginas, sujetos a aprobación. |
| RNF-008 | M | S2 | Sanear HTML antes de mostrar o exportar y verificar que no se ejecuten scripts aportados por el usuario. |
| RNF-009 | M | S1 | Antes de exponer el sistema remotamente o tratar CV reales, se deberá usar TLS y secretos externos al código; no se deberán incluir credenciales en navegador, CI ni logs. La ejecución local con datos sintéticos no constituye despliegue remoto. |
| RNF-010 | M | S1 | Antes de habilitar cargas reales, CI deberá ejecutar análisis de dependencias, secretos y configuraciones; no se deberán integrar vulnerabilidades críticas sin corrección o mitigación revisada y con fecha de vencimiento. |
| RNF-011 | M | S0–S1 | Antes de recibir datos reales, deberán documentarse responsable, jurisdicción, fundamento del tratamiento, aviso de privacidad, retención, borrado, exportación y contratos con encargados cuando procedan. Mientras falten estas decisiones, solo se admitirán fixtures sintéticos. |
| RNF-012 | M | S5 | No utilizar el contenido del CV como prompt de sistema ni como instrucción ejecutable; limitar el acceso del modelo a los datos necesarios. |

### 4.3 Confiabilidad, interoperabilidad y mantenimiento


| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-013 | M | S3 | El CV maestro será fuente canónica: las vistas HTML, PDFs y versiones adaptadas se generarán a partir de contenido estructurado versionado. |
| RNF-014 | M | S5 | El flujo manual de edición y exportación debe permanecer disponible cuando el proveedor IA esté fuera de servicio. |
| RNF-015 | M | S7 | Probar una restauración de respaldo y registrar su resultado; definir formalmente RTO/RPO antes de producción. |
| RNF-016 | M | S0 | El proyecto deberá ejecutarse desde una clonación limpia mediante instrucciones documentadas, variables de ejemplo y comandos reproducibles. |
| RNF-017 | M | S0 | Cada integración deberá superar Biome en TS/TSX propio, Ruff, mypy estricto sobre backend/src, TypeScript estricto y pruebas con cobertura. Umbrales: backend 85 % combinado líneas/ramas; frontend líneas, sentencias y funciones 80 %, ramas 70 %, incluyendo todo src productivo salvo env.d.ts. Ver ADR-0003 y comandos CI; ninguna exclusión adicional sin justificación y revisión. |
| RNF-018 | M | S7 | Proporcionar trazabilidad mediante identificadores de correlación, métricas, logs y trazas sin exposición indebida de datos personales. |

### 4.4 Usabilidad y accesibilidad


| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-019 | M | S1–S6 | Todos los flujos ofrecidos, incluidos acceso, recuperación, privacidad, importación, editor, error y exportación, deberán cumplir WCAG 2.2 AA. Desde cada incremento: teclado, foco, etiquetas, contraste y movimiento reducido; antes de beta: auditoría manual completa con lector de pantalla. No se declara conformidad por una prueba automática aislada. |
| RNF-020 | M | S2 | El usuario deberá completar carga, corrección, edición y exportación sin conocer HTML, JSON ni comandos de programación. |
| RNF-021 | M | S3 | Los PDF exportados deberán contener texto seleccionable y conservar campos críticos; pruebas de regresión no permitirán pérdida silenciosa de nombre, experiencia y formación. |
| RNF-022 | M | S5 | Desde la primera llamada de IA y antes de activar OCR facturable, se deberán medir costos por operación y usuario, aplicar cuotas y distinguir valores estimados de cargos informados por el proveedor. Ningún plan comercial se habilitará sin límites y verificación de facturación. |

### 4.5 Calidad de importación, interoperabilidad y fuente LinkedIn

| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-023 | M | S1 | El importador deberá validar `.pdf` y `.docx` por firma/estructura real, contener archivos externos/maliciosos y procesar DOCX sin ejecutar macros, objetos incrustados ni referencias remotas peligrosas. |
| RNF-024 | M | S2 | La consolidación deberá ser determinista y reproducible: mismos archivos y decisiones del usuario deberán producir los mismos hechos confirmados y relaciones de procedencia. |
| RNF-025 | M | S1 | La integración LinkedIn no deberá depender de scraping, accesos con contraseñas del usuario ni permisos de API no concedidos; registrar límites y alternativa de importación del usuario. |
| RNF-026 | M | S2 | Ninguna deduplicación, normalización o prioridad de fuente podrá cambiar silenciosamente un hecho confirmado; las decisiones conflictivas quedarán auditadas y versionadas. |
| RNF-027 | S | S7 | Medir por formato la tasa de extracción, fallos y conflictos de conciliación usando documentos sintéticos; no registrar contenido personal en telemetría ordinaria. |


### 4.6 Controles explícitos de seguridad, IA y despliegue

| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-028 | M | S1 | Las operaciones que cambien estado con cookies de sesión deberán verificar protección CSRF y origen; cookies HttpOnly, Secure en remoto y SameSite según el flujo. CORS no sustituye autenticación ni CSRF; login federado requiere state, nonce y PKCE cuando corresponda. |
| RNF-029 | M | S1 | Autenticación, alta, verificación y recuperación deberán tener límites de intentos y protección contra fuerza bruta sin enumeración. Si se usan contraseñas: mínimo propuesto 15 caracteres, admitir al menos 64, pegado y gestores, bloquear contraseñas comprometidas, sin truncar ni exigir rotación periódica sin indicio de compromiso. Confirmar compatibilidad con el proveedor. |
| RNF-030 | M | S1 | El procesamiento documental deberá ejecutarse con límites de tiempo, memoria y tamaño expandido, sin ejecución de contenido activo ni acceso de red innecesario; cola durable, reintentos acotados, cancelación y prueba de recuperación ante caída del worker. |
| RNF-031 | M | S1 | Secretos deberán tener propietario, ámbito mínimo y procedimiento probado de rotación y revocación ante compromiso; registrar evidencia sin valores de claves. La periodicidad se define por proveedor y riesgo en ADR-0004. |
| RNF-032 | M | S7 | Antes de beta privada remota deberá completarse revisión de seguridad y prueba de penetración del alcance acordado, sin hallazgos críticos abiertos. Evaluar WAF y protección perimetral según exposición y dejar decisión y reglas verificables; WAF no reemplaza autorización, validación ni límites. |
| RNF-033 | M | S5 | El adaptador IA deberá reservar y reconciliar presupuesto de forma atómica, limitar tokens y timeout, aplicar circuit breaker y reintentar solo operaciones seguras. Sin cuotas, precios vigentes o configuración aprobada no deberá enviar datos reales al proveedor. |
| RNF-034 | M | S5 | Antes de cambiar modelo, prompt o reglas, deberá ejecutarse evaluación versionada de veracidad y calidad con fixtures sintéticos y pares equivalentes que varíen atributos no pertinentes al puesto. Revisar sesgos y divergencias; un caso que invente acreditaciones bloqueará la liberación. Umbrales de calidad restantes requieren aprobación. |
| RNF-035 | M | S2–S7 | Migraciones Alembic deberán probarse sobre base sintética; una liberación deberá tener rollback de aplicación, respaldo y compatibilidad de esquema. En beta usar liberación gradual o blue-green si la plataforma lo permite; el mecanismo concreto se decide por riesgo y costo, sin imponer ambos. |
| RNF-036 | M | S0–S1 | No se deberá habilitar tratamiento real hasta identificar responsable, jurisdicción y fundamento aplicable, publicar aviso, aprobar retención y revisar encargados, regiones y transferencias. Cada nuevo proveedor deberá cumplir esa puerta antes de recibir datos; no se presume aplicación universal de GDPR o CCPA. |

## 5. Interfaces externas

### 5.1 Interfaz de usuario (UI)

UI-01: navegación Mis CV → Importar (PDF/Word/LinkedIn) → Elegir fuente principal → Conciliar fuentes → Revisar extracción → Editar → Vacante → Comparar → Adaptar → Exportar. UI-02: estados vacío, pendiente, en proceso, error, completado y advertencia. UI-03: navegación por teclado, mensajes accesibles, contraste y jerarquía semántica. UI-04: comparación de cada fuente original (PDF/Word/datos de LinkedIn) vs reconstrucción y CV actual vs sugerencias. UI-05: controles de privacidad y versiones.
### 5.2 Interfaz de software / API

API REST bajo `/api/v1`, con contrato OpenAPI. Las únicas rutas implementadas actualmente son `GET /health` (operación, sin versión de negocio) y `GET /api/v1/meta/import-capabilities`; `/openapi.json` describe las disponibles. Rutas futuras: `POST /api/v1/resumes/import`, `GET /api/v1/imports/{id}`, `POST /api/v1/resumes/{id}/reconcile`, CRUD de CV y versiones, exportaciones, vacantes y adaptaciones; no son capacidades disponibles por aparecer aquí.

Cambios compatibles mantienen `/api/v1`; una ruptura requiere nueva versión mayor de ruta, migración documentada y aviso antes de retirar la anterior. Ventana propuesta: 90 días desde aviso a usuarios afectados, salvo corrección urgente de seguridad con alternativa y justificación. Publicar fechas de deprecación y fin de soporte, actualizar OpenAPI y probar cliente y servidor. Antes de usuarios externos, el equipo puede revisar la política en ADR; no retirar una ruta en uso silenciosamente. Toda ruta de negocio requiere autorización por recurso, validación, límites, correlación y errores sin datos sensibles.

### 5.3 Interfaces externas y comunicaciones

Proveedor LLM mediante interfaz abstraída, lector DOCX seguro, parser de exportaciones aportadas por el usuario, integración LinkedIn oficial solo si aprobada, motor OCR opcional y almacenamiento privado. Comunicación cifrada en despliegues remotos. Para los trabajos largos se utilizará un mecanismo asíncrono con consulta de estado; no se requiere tiempo real continuo. El navegador no tendrá acceso directo a claves del LLM ni a rutas internas de almacenamiento.
## 6. Reglas de negocio


| ID | Regla |
| --- | --- |
| RB-001 | Solo los datos confirmados por el usuario podrán tratarse como hechos profesionales acreditados. |
| RB-002 | El texto extraído automáticamente permanecerá marcado como pendiente hasta confirmación o corrección. |
| RB-003 | Ningún sistema de IA podrá crear empleadores, fechas, certificaciones, logros, porcentajes o habilidades sin evidencia aprobada. |
| RB-004 | Un CV adaptado es una copia derivada; nunca sobrescribe el CV maestro. |
| RB-005 | Los requisitos de una vacante sin evidencia se mantienen como brechas, no como competencias del candidato. |
| RB-006 | Ninguna sugerencia de IA se aplica sin aprobación expresa del usuario. |
| RB-007 | El análisis ATS es orientativo y no representa certificación ATS ni probabilidad de contratación. |
| RB-008 | El usuario podrá corregir importaciones con pérdidas o errores de orden de lectura. |
| RB-009 | Los documentos de distintos propietarios nunca podrán compartirse por errores de URL o identificadores. |
| RB-010 | Un error de IA no podrá bloquear las funciones documentales esenciales. |
| RB-011 | Los cambios de requisitos deberán registrarse con versión, impacto de sprint y decisión de aprobación. |
| RB-012 | Las plantillas pueden modificar disposición y formato, pero no agregar ni suprimir hechos sin autorización. |
| RB-013 | El usuario podrá designar LinkedIn como fuente principal incluso si solo proporciona la URL; sin embargo, esta URL es una referencia y los datos profesionales solo se podrán consolidar cuando el titular los aporte o exista acceso expresamente autorizado. |
| RB-014 | La fuente primaria establece preferencia de revisión, pero nunca desplaza automáticamente información profesional ya confirmada. |
| RB-015 | Los duplicados se proponen para unificar, mientras que las contradicciones requieren selección o corrección humana por campo. |
| RB-016 | Datos no presentes en una fuente no deben borrarse ni considerarse falsos por esa ausencia. |
| RB-017 | La plataforma no usará robots de scraping, sesiones de LinkedIn automatizadas no autorizadas ni credenciales personales compartidas. |



## 7. Modelo de información y datos

El esquema inicial deberá contener entidades identificables: **User**, **DocumentImport** (archivo, estado, formato), **ResumeSource** (tipo, URL/referencia, prioridad, consentimiento), **SourceFact** (hecho y posición/clave en fuente), **MergeDecision** (conflicto, opciones, resolución), **ResumeMaster**, **ResumeVersion**, **WorkExperience**, **Education**, **Project**, **Certification**, **Skill**, **JobPosting**, **JobRequirement**, **RequirementEvidence**, **AdaptationRun**, **AdaptationSuggestion**, **ExportJob** y **AuditEvent**. Las relaciones críticas son User 1:N ResumeMaster; ResumeMaster 1:N ResumeVersion; JobPosting 1:N JobRequirement; AdaptationRun vincula una ResumeVersion de origen y una JobPosting; RequirementEvidence conecta requisitos y hechos confirmados; ExportJob referencia la versión exportada.
Datos mínimos: identificadores estables; `user_id`; estado y marcas temporales; procedencia (tipo de fuente, identificador del origen, página/bloque o nombre de campo cuando exista); prioridad elegida por el usuario; `verification_status` = extraído/confirmado/corregido/pendiente; versión de esquema; responsable de cambios; y contexto de generación IA sin guardar innecesariamente texto personal en logs. Definir integridad referencial, borrado por dependencia y retención de copias/respaldos durante S0–S7.
## 8. Casos de uso


| ID | Caso | Actor | Precondición | Postcondición | Trazabilidad | Sprint |
| --- | --- | --- | --- | --- | --- | --- |
| CU-01 | Importar CV PDF / Word / datos LinkedIn | Persona candidata autenticada | Fuente válida y autorizada | Origen preservado y datos extraídos para revisar | RF-006–RF-017, RF-061–RF-067 | S1 |
| CU-02 | Corregir extracción | Persona candidata | Datos reconstruidos | Perfil corregido, origen conservado | RF-012–RF-014 | S1 |
| CU-09 | Combinar fuentes y resolver conflictos | Persona candidata | Dos o tres orígenes importados | CV canónico unificado, con decisiones y procedencia | RF-068–RF-076 | S2 |
| CU-03 | Editar CV maestro | Persona candidata | CV maestro existente | Nueva revisión persistida | RF-018–RF-028 | S2 |
| CU-04 | Exportar CV | Persona candidata | CV confirmado | HTML/PDF generado y validado | RF-029–RF-035 | S3 |
| CU-05 | Analizar una vacante | Persona candidata | Texto de la vacante | Requisitos clasificados con evidencia | RF-037–RF-043 | S4 |
| CU-06 | Adaptar CV | Persona candidata | CV maestro y vacante | Versión sugerida sometida a revisión | RF-044–RF-052 | S5 |
| CU-07 | Evaluar ATS | Persona candidata | CV generado | Diagnóstico explicable | RF-053–RF-055 | S6 |
| CU-08 | Borrar datos | Persona candidata | Identidad verificada | Borrado según política y comprobante | RF-057 | S7 |

## 9. Verificación y aceptación mediante BDD

Las pruebas siguientes son escenarios de aceptación, no evidencia de ejecución. Para cada una, registrar caso automatizado/manual, entorno, fixture sintético, fecha, resultado, incidencia y commit. Los resultados serán **Pendiente** hasta ejecutarse.

| Caso | Escenario Given/When/Then | Requisitos |
| --- | --- | --- |
| CP-01 | Dado un PDF digital correcto, cuando se importa, entonces se visualiza el original y su texto estructurado. | RF-006, RF-008–RF-013 |
| CP-02 | Dado un archivo con extensión .pdf y firma no PDF, cuando se carga, entonces se rechaza sin almacenarlo como CV. | RF-006–RF-007; RNF-007 |
| CP-03 | Dado un CV con dos columnas, cuando se extrae, entonces el orden es revisable y se advierten anomalías detectadas. | RF-012, RF-016 |
| CP-04 | Dado un PDF sin texto, cuando se procesa, entonces se usa OCR o se ofrece corrección manual. | RF-009, RF-015 |
| CP-05 | Dado un CV maestro, cuando se edita y se vuelve a abrir, entonces permanecen las modificaciones. | RF-018–RF-024 |
| CP-06 | Dado un CV actualizado en otra sesión, cuando se guarda una versión obsoleta, entonces no se sobrescribe silenciosamente. | RF-025 |
| CP-07 | Dada una descripción con script, cuando se visualiza/exporta, entonces no se ejecuta. | RF-022; RNF-008 |
| CP-08 | Dado un CV confirmado, cuando se exporta PDF, entonces contiene texto seleccionable y los campos principales. | RF-029–RF-034; RNF-021 |
| CP-09 | Dada una vacante que exige certificación no existente, cuando se compara, entonces se informa «no acreditado». | RF-040–RF-042; RB-005 |
| CP-10 | Dada una experiencia sin métricas, cuando la IA propone reescritura, entonces no incorpora cifras. | RF-044–RF-049; RB-003 |
| CP-11 | Dada una sugerencia, cuando se rechaza, entonces no modifica el CV adaptado ni el maestro. | RF-046–RF-048; RB-006 |
| CP-12 | Dada una vacante que incluye instrucciones adversariales, cuando se analiza, entonces esas instrucciones no alteran las reglas de negocio. | RF-050; RNF-012 |
| CP-13 | Dado un fallo del proveedor, cuando el usuario edita y exporta, entonces el flujo manual funciona. | RF-051; RNF-014 |
| CP-14 | Dados usuarios A y B, cuando A consulta recursos de B, entonces el servidor deniega acceso sin filtrar datos. | RF-001–RF-003; RNF-006 |
| CP-15 | Dado un CV de una columna, cuando se analiza, entonces se informa diagnóstico de estructura y no una probabilidad de contratación. | RF-053–RF-054; RB-007 |
| CP-16 | Dado un backup de prueba, cuando se restaura en entorno aislado, entonces recupera registros e integridad referencial. | RNF-015 |
| CP-17 | Dado un usuario autenticado que solicita borrado, cuando confirma, entonces se ejecuta la política y queda evidencia no sensible. | RF-057; RNF-011 |
| CP-18 | E2E inteligente: dado un CV ficticio y vacante, al importar, editar, adaptar con IA, revisar y exportar, se obtiene PDF validado y el maestro permanece intacto. | RF-006, RF-023, RF-030, RF-037, RF-044, RF-047, RF-048 |
| CP-19 | Dado un CV Word `.docx` válido, cuando se importe, entonces las experiencias, tablas y enlaces pertinentes se mostrarán para revisión sin ejecutar contenido activo. | RF-061; RNF-023 |
| CP-20 | Dado un archivo `.doc` antiguo o un `.docx` falso, cuando se importe, entonces se rechazará con explicación y alternativa segura. | RF-062; RNF-023 |
| CP-21 | Dada una URL válida de LinkedIn y sin acceso API aprobado, cuando se guarde, entonces quedará como referencia y se ofrecerá la importación de datos propios o el ingreso manual, sin afirmar extracción completa. | RF-063–RF-064; RNF-025 |
| CP-22 | Dado un archivo exportado desde la cuenta propia de LinkedIn con campos profesionales admitidos, cuando se importe, entonces se presentarán los campos para confirmar y se excluirán datos ajenos a la finalidad CV. | RF-065; RNF-025 |
| CP-23 | Dados PDF y Word con la misma experiencia laboral, cuando se fusionen, entonces se propondrá una sola experiencia y quedarán vinculadas las dos fuentes. | RF-068–RF-069; RNF-024 |
| CP-24 | Dados PDF, Word y datos LinkedIn con fechas discordantes, cuando se concilien, entonces se presentarán las tres versiones y se pedirá confirmación del campo sin sobreescribir hechos confirmados. | RF-067, RF-070–RF-073; RNF-026 |
| CP-25 | Dada una fuente LinkedIn elegida como principal, cuando no haya datos legibles autorizados, entonces el sistema mantendrá el enlace, solicitará datos y permitirá continuar con los otros documentos sin inventar contenido. | RF-063–RF-064, RF-071, RF-074 |
| CP-26 | Dado un CV maestro confirmado y una nueva fuente Word, cuando se agregue, entonces se presentarán las diferencias y se exigirá aceptar cambios antes de aplicarlos. | RF-075; RB-014–RB-016 |
| CP-27 | E2E documental sin IA: dadas las tres fuentes (PDF, Word y datos LinkedIn propios), cuando el usuario confirme la fusión y exporte un CV, entonces el resultado conservará el contenido aprobado y trazabilidad por hecho. | RF-067–RF-075, RF-029–RF-034 |


| CP-28 | Dados alta y email no verificado, al registrar, verificar y repetir el enlace, solo se habilita el acceso después de verificación válida y el enlace usado se rechaza. | RF-077, RF-078; RNF-029 |
| CP-29 | Dadas cuentas existente e inexistente, al pedir recuperación, las respuestas no permiten enumeración; el token expira, es de un uso y revoca sesiones afectadas. | RF-079; RNF-029 |
| CP-30 | Dada MFA configurada, al enrolar, iniciar sesión y recuperar acceso, se requiere un factor independiente y no se aceptan códigos de recuperación repetidos. | RF-080; RNF-029 |
| CP-31 | Dada una sesión válida, al cerrar o vencer, toda operación protegida posterior se deniega en el servidor. | RF-005; RNF-006 |
| CP-32 | Dada una sesión con cookies, al enviar una mutación desde origen ajeno o sin token CSRF, se rechaza; la mutación legítima funciona. | RNF-028 |
| CP-33 | Dados CV de A y B y trabajos en varios estados, cuando A lista sus CV solo ve sus recursos y estados; no se enumeran IDs de B. | RF-004; RNF-006 |
| CP-34 | Dado un campo extraído ambiguo, al corregirlo y confirmarlo, se conservan original, procedencia y decisión; no se acredita un campo pendiente. | RF-012, RF-014; RNF-013 |
| CP-35 | Dada una caída del lector o worker, al reintentar se conserva el original, no se duplica el resultado y se informa estado recuperable. | RF-017, RF-059, RF-060; RNF-030 |
| CP-36 | Dada una edición, al modificar, deshacer, rehacer y provocar un error, se actualiza la vista y se conserva el contenido; errores identifican campos exactos. | RF-026, RF-027, RF-028 |
| CP-37 | Dadas plantillas de una columna y moderna, al alternarlas se conserva contenido confirmado y la variante elegida se refleja en HTML y PDF. | RF-035; RNF-013, RNF-021 |
| CP-38 | Si se implementa exportación DOCX, al exportar y reabrir se conserva texto editable, orden y vínculos aprobados, sin cambiar el CV maestro; si no se ofrece, registrar No aplica por alcance. | RF-036 |
| CP-39 | Dada una vacante con requisitos ambiguos, al analizar y corregir se conservan texto original, distinción imprescindible/deseable, incertidumbre y correcciones. | RF-037, RF-038, RF-039, RF-043 |
| CP-40 | Dadas dos variantes de adaptación, al consultar su historial se identifica CV, vacante, manifiesto de ejecución y estado de aprobación de cada una. | RF-052, RF-081 |
| CP-41 | Dados todos los flujos publicados en español e inglés, al cambiar idioma persiste el contenido y no quedan controles, errores ni estados sin traducir. | RF-055 |
| CP-42 | Dadas operaciones con un CV sintético identificable, al inspeccionar logs y trazas solo aparecen metadatos permitidos, sin texto del CV, credenciales ni email. | RF-056; RNF-018 |
| CP-43 | Dado un operador sin permiso de lectura de CV, al consultar métricas obtiene agregados y no documentos ni datos de cuentas individuales. | RF-058; RNF-018 |
| CP-44 | Dado un trabajo, al avanzar, cancelar o fallar se publican transiciones válidas y se deniegan consultas y cancelaciones de otro usuario. | RF-059, RF-084; RNF-030 |
| CP-45 | Dada una clave idempotente por usuario, al repetir simultáneamente la misma solicitud se obtiene un resultado; distinto cuerpo con igual clave produce conflicto y otra cuenta no reutiliza el resultado. | RF-060; RNF-030 |
| CP-46 | Solo si se aprueba la API LinkedIn posterior a beta, probar permisos, revocación y campos autorizados; sin aprobación no se activa ni bloquea el MVP. | RF-066; RNF-025 |
| CP-47 | Dada una fuente retirada o eliminada, al aplicar retención se muestran hechos afectados, se conserva la decisión humana permitida y se retiran objetos y cachés según política. | RF-076; RNF-011, RNF-026 |
| CP-48 | Dada una adaptación, al cambiar prompt o modelo se obtiene un nuevo manifiesto con hashes y parámetros; se distingue trazabilidad de reproducibilidad exacta del LLM. | RF-081; RNF-034 |
| CP-49 | Dados presupuesto agotado, solicitudes paralelas, proveedor caído y caché activada o apagada, se impiden sobrecostos, se abre el circuit breaker y se conserva aislamiento por usuario; un proveedor de respaldo no aprobado no recibe datos. | RF-086, RF-087, RF-088; RNF-004, RNF-033 |
| CP-50 | Dado un titular autenticado, al solicitar portabilidad obtiene solo sus datos en formato documentado; sin aviso o decisiones de privacidad aprobadas no se permite una carga real. | RF-082, RF-083; RNF-011, RNF-036 |
| CP-51 | Dados fixtures por formato y entorno descrito, al ejecutar carga se registran p50/p95/p99, throughput, errores, costo y exactitud sin contenido personal; contrastar metas propuestas sin declarar aprobación automática. | RNF-001, RNF-002, RNF-003, RNF-005, RNF-022, RNF-027 |
| CP-52 | Dado un clon limpio, al instalar y ejecutar calidad se superan Biome, Ruff, mypy estricto, TypeScript, pruebas y umbrales de cobertura definidos; una regresión bloquea CI. | RNF-016, RNF-017 |
| CP-53 | Dados todos los flujos ofrecidos, al recorrer con teclado y lector de pantalla, medir contraste y reducir movimiento se verifican los criterios WCAG 2.2 AA aplicables, errores y operación sin conocimientos técnicos. | RNF-019, RNF-020 |
| CP-54 | Dados pares sintéticos equivalentes y entradas adversariales, al cambiar modelo o prompt no se inventan hechos y se revisan divergencias por atributos no pertinentes; una falsedad bloquea la liberación. | RF-044, RF-049, RF-050; RNF-012, RNF-034 |
| CP-55 | Dado un entorno de prueba remoto, al revisar TLS, rotar y revocar secretos y ejecutar escaneos y pentest no se exponen credenciales; registrar decisión WAF, correcciones y riesgos residuales. | RNF-009, RNF-010, RNF-031, RNF-032 |
| CP-56 | Dadas migraciones y una versión defectuosa, al activar y desactivar flags y ejecutar rollback se recupera la aplicación con esquema compatible y datos íntegros desde un respaldo probado. | RF-085; RNF-015, RNF-035 |
| CP-57 | Dado un trabajo finalizado, el propietario ve su resultado al consultar la aplicación; si acepta email, el aviso no contiene CV ni enlaces válidos para otra cuenta. | RF-084, RF-059; RNF-006 |
| CP-58 | Dados mismos archivos y decisiones, al repetir consolidación, render y exportación se conserva el perfil canónico, trazabilidad y texto esencial; cambiar un hecho confirmado exige decisión nueva. | RF-068, RF-073, RF-075; RNF-013, RNF-021, RNF-024, RNF-026 |

### 9.1 Criterios de salida por hito

Todos los CP están en estado **Pendiente** hasta adjuntar evidencia. La matriz `TRAZABILIDAD_v1.2.md` distingue bloqueantes y condicionales por alcance. «No aplica» exige motivo aprobado; no equivale a prueba superada.

| Puerta / hito | CP bloqueantes | CP condicionales o informativos |
| --- | --- | --- |
| S0 técnico | CP-52 sobre el esqueleto realmente implementado | Cobertura documental no acredita funcionalidades futuras |
| S1 antes de datos reales | CP-02, CP-14, CP-19–CP-22, CP-25, CP-28–CP-35, CP-42, CP-44, CP-45, CP-50, CP-57; controles de CP-55 aplicables a TLS y secretos | CP-04 si hay OCR; si no, alternativa manual de CP-04 obligatoria; política y proveedor de identidad resueltos |
| S3 documental | CP-01–CP-08, CP-14, CP-19–CP-27, CP-31–CP-37, CP-42, CP-44, CP-45, CP-47, CP-50, CP-52, CP-53, CP-56, CP-58 sobre funciones ofrecidas | CP-38 y CP-46 excluidos; CP-27 es flujo documental sin IA, no variante de CP-18 |
| S5 inteligente | Los de S3 y CP-09–CP-13, CP-18, CP-39, CP-40, CP-48, CP-49, CP-51, CP-54; control de costos antes de llamadas reales | Caché y proveedor de respaldo solo se prueban activados si se ofrecen; su estado apagado sí se comprueba |
| S7 beta privada | Todos los anteriores aplicables, CP-15–CP-17, CP-41, CP-43, CP-51, CP-53, CP-55, CP-56; restauración y pentest documentados | CP-38 y CP-46 siguen fuera si no se han incorporado; no se autoriza producción pública automáticamente |

## 10. Plan Scrum y matriz de trazabilidad

Las fechas y el presupuesto son tomados del plan Scrum vigente y **no garantizan entrega**. El alcance exacto de sprint se renegocia según capacidad. Sprint 0: 16–20 nov 2026 (30–40 h). S1: 23 nov–4 dic (75–105 h). S2: 7–18 dic (80–110 h). Pausa: 21 dic 2026–1 ene 2027. S3: 4–15 ene 2027 (55–75 h). S4: 18–29 ene (55–80 h). S5: 1–12 feb (70–95 h). S6: 15–26 feb (65–95 h). S7: 1–12 mar (75–110 h). Total preliminar: **505–710 h**; MVP documental: **240–330 h**. Fechas bajo capacidad suficiente; la incorporación de fuentes y reconciliación puede requerir replanificación según dedicación.

| Épica | Entrega | Sprint | Historias Scrum | Requisitos principales |
| --- | --- | --- | --- | --- |
| E1 | Fundaciones, CI, contratos | S0 | US-001 a US-006 | RNF-016–RNF-017 |
| E2 | Identidad, privacidad e importación PDF, Word y LinkedIn aportado | S1 | US-101 a US-113 | RF-005–RF-017, RF-059–RF-065, RF-067, RF-077–RF-080, RF-082–RF-085, RNF-023, RNF-025, RNF-028–RNF-031, RNF-036 |
| E3 | CV maestro, conciliación/editor | S2 | US-201 a US-210 | RF-018–RF-028, RF-068–RF-076, RNF-008, RNF-020, RNF-024, RNF-026 |
| E4 | HTML y exportación | S3 | US-301 a US-305 | RF-029–RF-035, RNF-021 |
| E5 | Análisis de vacante | S4 | US-401 a US-405 | RF-037–RF-043 |
| E6 | IA con aprobación y gobierno | S5 | US-501 a US-507 | RF-044–RF-052, RF-081, RF-086–RF-088, RNF-004, RNF-012, RNF-022, RNF-033–RNF-034 |
| E7 | ATS, plantillas y OCR; API LinkedIn fuera de beta | S6 | US-601 a US-606 | RF-015–RF-016, RF-035, RF-053–RF-055, RNF-019 |
| E8 | Operación beta y liberación segura | S7 | US-701 a US-707 | RF-057–RF-060, RF-085, RNF-002–RNF-003, RNF-005, RNF-009–RNF-011, RNF-015, RNF-018, RNF-022, RNF-027, RNF-032, RNF-035 |

**Matriz ampliada:** `docs/TRAZABILIDAD_v1.2.md` vincula todos los RF/RNF y las historias del plan a uno o más CP. La ausencia de prueba implementada se registra como pendiente, nunca como aprobado.

**Procedimiento de trazabilidad:** cada issue US-### deberá referenciar `RF-###`/`RNF-###`, al menos un `CP-##` o prueba nueva, PR/commit y evidencia del resultado. En la review se registra `Aprobado`, `Rechazado` o `Condicionado`. No cerrar historias únicamente por código compilado.
### 10.1 Capacidad, reserva y bus factor

505–710 h sigue siendo la estimación base histórica, no una capacidad validada. Añadir reserva propuesta del 20 % (101–142 h): total de planificación 606–852 h, sin convertirlo en fecha contractual. Trasladar RF-066 a posterior a beta reduce alcance, no elimina importación LinkedIn aportada por el titular. Dividir S1 en dos objetivos: S1-A identidad, privacidad y cargas seguras; S1-B lectores y revisión multifuente; ambos conservan sus Must. Con capacidad insuficiente se prolonga el roadmap, no se omiten controles. No prometer las fechas originales hasta cerrar TBD-11 y reestimar las nuevas historias.

Bus factor inicial: una desarrolladora; es un riesgo de continuidad, no una métrica aprobada. Mantener guía de clonación, ADR, respaldo y acceso de recuperación de cuentas en custodia segura; no guardar códigos ni secretos en Git. En cada review registrar horas disponibles, consumo de reserva y próxima previsión.

## 11. Análisis de riesgos AMFE / FMEA

Puntuaciones preliminares de planificación, de 1 (bajo) a 5 (alto): **S** gravedad, **O** ocurrencia estimada, **D** dificultad de detección. `NPR = S × O × D`. Son estimaciones iniciales por validar y no estadísticas observadas. Se prioriza además por gravedad intrínseca aunque el NPR sea inferior.

| ID | Riesgo | S | O | D | NPR | Mitigación | Sprint |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | Orden de lectura incorrecto en PDF multicolumna | 4 | 4 | 3 | 48 | Comparación PDF/extracción, aviso y corrección manual | S1 / S6 |
| R-02 | Alucinación o atribución falsa al candidato | 5 | 3 | 4 | 60 | Hechos confirmados, validación por evidencia, aprobación humana | S5 |
| R-03 | Exposición de datos entre cuentas | 5 | 3 | 4 | 60 | Autorización por recurso, aislamiento, pruebas negativas | S1 / S7 |
| R-04 | Carga PDF maliciosa / HTML con scripts | 5 | 3 | 3 | 45 | Validación de firma, sandbox, sanitización, CI de seguridad | S1 / S2 |
| R-05 | Prompt injection desde vacante o CV | 5 | 3 | 4 | 60 | Separación de instrucciones/datos, esquema, evaluación adversarial | S5 |
| R-06 | PDF exportado pierde experiencia o caracteres | 4 | 3 | 3 | 36 | Reextracción automática, pruebas de regresión | S3 |
| R-07 | Dependencia o caída del proveedor IA | 3 | 4 | 2 | 24 | Timeout, mensajes de error, alternativa manual | S5 / S7 |
| R-08 | Desviación de alcance y retraso | 4 | 4 | 3 | 48 | MVP documental, DoD, revisión quincenal de capacidad | Continuo |
| R-09 | Costos elevados de OCR/LLM | 3 | 3 | 3 | 27 | Cuotas, seguimiento, caching seguro y modelos apropiados | S5 / S7 |
| R-10 | Borrado incompleto o retención indefinida | 5 | 3 | 4 | 60 | Política y puerta antes de datos reales; inventario, prueba de borrado y respaldos | S0–S1 / S7 |
| R-11 | LinkedIn sin acceso técnico permitido o con limitaciones de API | 4 | 4 | 2 | 32 | URL como referencia, importación propia y documentación de límites | S1 / S6 |
| R-12 | Fechas o cargos conflictivos y fusión silenciosa | 5 | 4 | 3 | 60 | Vista de conflictos, prioridad explícita, aprobación y auditoría | S2 |
| R-13 | DOCX con contenido activo o referencias peligrosas | 5 | 3 | 3 | 45 | Lector seguro, validaciones y pruebas de archivos hostiles | S1 |


### 11.1 Reevaluación de riesgos

En cada Sprint Review, la responsable técnica y la de producto revisarán R-01 a R-13, actualizarán evidencia, S/O/D/NPR residual y mitigación, y registrarán sprint, fecha y responsable. También revisar ante un incidente, cambio de proveedor o nueva exposición de datos. El registro inicial `docs/REGISTRO_GOBIERNO.md` marca pendientes; no se inventa una revisión ya realizada. Un NPR bajo no autoriza aceptar un riesgo de alta gravedad.

## 12. Gobierno, aprobación y control de cambios

**Responsable de aprobación funcional:** Product Owner (pendiente de designación nominal). **Revisión técnica:** responsable de arquitectura/desarrollo. **Revisión QA:** responsable de pruebas. **Revisión de privacidad y seguridad:** responsable asignado antes del primer tratamiento de datos reales. Para aprobar SRS 1.2: (a) confirmar alcance de MVP; (b) aprobar reglas RB-001 a RB-017; (c) revisar objetivos numéricos propuestos y TBD; (d) aceptar supuestos y riesgos; (e) registrar firma/fecha o aprobación en un issue de GitHub. Hasta entonces el documento permanece en estado *Borrador*.
**Cambio controlado:** propuesta en issue → evaluar impacto sobre RF/RNF, casos CP, sprint, costo y riesgo → resolución Product Owner → modificar versión del SRS + matriz de trazabilidad → actualizar tests y ADR cuando aplique. Cambios menores editoriales incrementan revisión; cambio de alcance implica nueva versión y reestimación.
### 12.1 Firmas y validación de supuestos

`docs/REGISTRO_GOBIERNO.md` contiene la tabla de firmas para producto, arquitectura, QA y privacidad/seguridad, y el registro A-01 a A-07 con responsable, método, fecha, evidencia y resultado. Todas las firmas comienzan pendientes. La edición del documento no constituye aceptación del producto ni asesoramiento jurídico; revisar el fundamento y alcance aplicables antes de recibir CV reales.

## 13. Puntos por determinar (TBD)


| ID | Decisión pendiente | Impacto | Cuándo resolver |
| --- | --- | --- | --- |
| TBD-01 | Nombre comercial y entidad responsable del tratamiento | Aviso de privacidad, identidad de producto | S0–S1, antes de datos reales |
| TBD-02 | Jurisdicciones de operación y base legal para procesar CV | Retención y derechos de titulares | S0–S1, antes de datos reales |
| TBD-03 | Proveedor y modalidad de autenticación | Cuenta, sesiones, recuperación | S0–S1, bloqueante antes de cargas reales |
| TBD-04 | Límites definitivos de archivos y páginas | Capacidad, UX, costos | S1 |
| TBD-05 | Retención de originales, versiones, backups y auditoría | Privacidad y borrado | S0–S1; ampliar y probar en S7 |
| TBD-06 | Proveedores OCR y LLM, regiones, términos y transferencia de datos | Costo, privacidad, calidad | Antes de usar cada proveedor; IA en S4–S5 |
| TBD-07 | Rendimiento objetivo aceptado y entorno de carga | Criterios RNF-001 a RNF-003 | S3/S7 |
| TBD-08 | RTO y RPO aprobados | Plan de continuidad | S7 |
| TBD-09 | Alcance de inglés e internacionalización | Tamaño de backlog | S6 |
| TBD-10 | Política de exportación DOCX y monetización; importación DOCX ya es obligatoria | Roadmap posterior | Postbeta |
| TBD-13 | Formatos concretos disponibles en la descarga de datos de LinkedIn según cuenta/país | Parser, fixtures, cobertura | S0–S1, bloqueante antes de cargas reales |
| TBD-14 | Posibilidad de acceso a API oficial LinkedIn y permisos requeridos | Automatización opcional y restricciones | Posterior a beta; no bloquea el MVP |
| TBD-15 | Preferencia inicial y casos de conflicto por campo entre fuentes | Reglas UX y pruebas de fusión | S1/S2 |
| TBD-11 | Disponibilidad real por semana de la desarrolladora | Fechas y capacidad de sprint | S0 |
| TBD-12 | Niveles de acceso del personal de soporte | Modelo de roles y auditoría | S7 |

## 14. Apéndices

### A. Escenario BDD detallado de veracidad

```gherkin
Característica: Adaptación factual de currículum
  Escenario: El candidato no acredita una certificación requerida
    Dado que el CV maestro confirmado no contiene certificación PMP
    Y la vacante exige certificación PMP
    Cuando el sistema analiza la correspondencia y propone adaptar el CV
    Entonces el requisito PMP debe figurar como no acreditado
    Y la sugerencia no debe incluir PMP como logro ni certificación
    Y el CV maestro debe permanecer sin cambios
```
### B. Condiciones técnicas y fuentes de trabajo

- Fuente de requisitos: conversación de definición del producto y prompt maestro de plataforma de CV con IA (11-11-2026).
- Plan del proyecto: `PLAN_SCRUM_CV_IA_VSCODE_v1.1.md` (v1.1, 11-11-2026).
- Estructura SRS: texto de referencia compartido por la persona usuaria sobre propósito, numeración, EARS, BDD, trazabilidad, análisis AMFE y aprobaciones.
- Principios de diseño y desarrollo: *Clean Architecture*, *Clean Code*, *Atomic Design*, *El libro negro del programador* y *TypeScript Handbook* adjuntos.
- Restricción de LinkedIn (verificación oficial): https://learn.microsoft.com/en-us/linkedin/shared/integrations/people/profile-api ; https://www.linkedin.com/help/linkedin/answer/a1339364 ; https://www.linkedin.com/help/linkedin/answer/a1341387 . Consultadas el 11-11-2026.
- Nota: los objetivos de calidad cuantificados y puntuaciones AMFE se han incorporado como **propuestas de ingeniería**, no datos ni decisiones ya aprobadas.
### C. Instrucciones de uso en VS Code

1. Guardar este documento como `docs/SRS_CV_IA.md` y mantener el plan Scrum en la raíz del repositorio.
2. Crear issues vinculando IDs `RF`, `RNF`, `RB` y `CP`.
3. Revisar ADR-0001 a ADR-0005; resolver identidad, privacidad, límites y dependencias antes del primer tratamiento real.
4. Antes de programar una historia, leer su RF/RNF, reglas RB y pruebas CP relacionadas.
5. Al terminar, adjuntar pruebas ejecutadas, capturas de la demo cuando sean pertinentes y decisión de aceptación.
6. Ejecutar `python scripts/check_srs.py` y los controles de calidad; no afirmar conformidad antes de adjuntar pruebas del entorno definido.

### D. Referencias primarias de la revisión 1.2

- OWASP Authentication: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- OWASP CSRF: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Biome: https://biomejs.dev/reference/configuration/
- mypy: https://mypy.readthedocs.io/en/stable/config_file.html

Consultadas el 11-11-2026 para definir controles de ingeniería. La aplicabilidad jurídica, proveedor y costos permanecen sujetos a las decisiones registradas.
