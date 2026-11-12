# SRS — Plataforma inteligente de creación y adaptación de CV con IA

**Especificación de Requisitos de Software (Software Requirements Specification)**  
**Código:** SRS-CV-IA-001  |  **Versión:** 1.1 (borrador para aprobación)  |  **Fecha:** 11 de noviembre de 2026  
**Estado:** PROPUESTA — no aprobada  |  **Responsable de producto:** por confirmar  |  **Medio de trabajo:** Visual Studio Code / GitHub

> **Norma de interpretación:** «deberá» expresa requisito obligatorio de la versión/sprint señalados; **M** = Must (imprescindible para su hito), **S** = Should (deseable), **C** = Could (opcional o posterior). Las metas numéricas marcadas *propuestas* no son resultados medidos y requieren validación y aprobación.

## Control del documento


| Versión | Fecha | Cambio | Estado |
| --- | --- | --- | --- |
| 1.0 | 11-11-2026 | Versión inicial basada en definición de producto y plan Scrum de ocho sprints | Sustituida por 1.1 |
| **1.1** | **11-11-2026** | **Fuentes PDF, Word (.docx), LinkedIn y combinación; conciliación, precedencia y trazabilidad; ajuste Scrum** | **Pendiente de aprobación** |

## 1. Introducción

### 1.1 Propósito

Especificar de forma inequívoca y verificable las necesidades de la plataforma para que la persona responsable del producto, el agente de desarrollo, quienes prueben el sistema y las partes interesadas compartan una definición auditable del software a construir. Este documento determina **qué deberá hacer el producto**, sus restricciones, evidencias de aceptación y criterios de cambio; no reemplaza ADR, diseño detallado ni backlog de ingeniería.
### 1.2 Audiencia y uso previsto

Product Owner: priorizar, revisar y aprobar. Desarrollo: implementar y vincular cambios con requisitos. QA: derivar pruebas y reportar defectos. Diseño UX: verificar flujos y accesibilidad. Seguridad/operaciones: revisar privacidad y continuidad. El documento deberá vivir en el repositorio (`docs/SRS_CV_IA.md`) bajo control de versiones.
### 1.3 Alcance

**Incluido — MVP documental (S0–S3):** autenticación mínima, importación segura desde PDF y Word (.docx), registro de URL de LinkedIn e importación de exportaciones del propio usuario, detección de contenido, conciliación de hasta tres fuentes y revisión manual, CV maestro estructurado, editor visual de HTML, versionado, plantilla ATS simple, descarga de HTML/PDF con texto seleccionable y pruebas de integridad. **MVP inteligente (S4–S5):** análisis de vacantes, correspondencia verificable con experiencias, sugerencias de redacción y personalización asistidas por IA con aprobación humana. **Beta privada (S6–S7):** diagnóstico ATS explicable, plantillas adicionales, OCR más robusto, accesibilidad, controles operativos y seguridad reforzada.
**Fuera de alcance de los ocho sprints:** aplicación automática a empleos, scraping masivo de portales, determinación automática de probabilidades de contratación, falsificación de acreditaciones, validación/certificación de compatibilidad con todos los ATS, integración con facturación o pasarelas de pago, marketplace de empleo, uso de currículums de clientes para entrenamiento sin autorización, y disponibilidad pública en producción sin revisión adicional. La **exportación** a DOCX se considera opción posterior; la **importación** de Word (.docx) es obligatoria desde S1. La lectura de enlaces de LinkedIn sin API autorizada y el scraping de perfiles ajenos no están incluidos. Los archivos .doc antiguos quedan fuera del MVP, con aviso y alternativa de conversión manual.
### 1.4 Objetivos del negocio y criterios de éxito

OB-01: completar el flujo de una, dos o tres fuentes (PDF/Word/LinkedIn mediante datos aportados o acceso autorizado) → perfil verificable → edición → HTML/PDF sin operar código (aceptación en S3). OB-02: permitir adaptar un CV a una vacante sin añadir hechos inexistentes (aceptación en S5). OB-03: preservar propiedad, privacidad y trazabilidad de los datos (S1–S7). OB-04: alcanzar una beta privada observable y recuperable (S7). El éxito se verificará con **CP-01 a CP-27**; los indicadores de producto se medirán antes de asignar metas comerciales.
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

Cliente web moderno en escritorio y móvil; desarrollo principal en VS Code y repositorio Git. Arquitectura de referencia: frontend React + TypeScript estricto; backend FastAPI/Pydantic; PostgreSQL; almacenamiento privado de archivos; PyMuPDF, lector DOCX seguro, OCR selectivo, lector controlado de datos exportados de LinkedIn, editor Tiptap y renderizador de PDF basado en navegador. **La selección concreta de versiones, proveedor de autenticación, infraestructura y licencia de componentes se decide en S0 mediante ADR.** Un modelo LLM y OCR avanzado pueden depender de servicios externos: su indisponibilidad no impedirá editar ni exportar manualmente.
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
| RF-005 | S | S7 | Cuando expire la sesión o se cierre voluntariamente, el sistema deberá invalidar el acceso y requerir nueva autenticación para operaciones protegidas. |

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
| RF-026 | S | S2 | Cuando el usuario modifique contenido, el sistema deberá actualizar la previsualización sin recargar toda la aplicación. |
| RF-027 | S | S2 | Cuando el usuario solicite deshacer/rehacer operaciones de edición, el sistema deberá aplicar el historial local sin afectar guardados anteriores. |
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
| RF-059 | M | S7 | Cuando una tarea de larga duración se ejecute, el sistema deberá exponer estados verificables de pendiente, procesando, completado o error. |
| RF-060 | S | S7 | Cuando se repita una solicitud con la misma clave de idempotencia, el sistema deberá evitar crear resultados duplicados en operaciones configuradas como idempotentes. |

### 3.8 Importación de Word, LinkedIn y conciliación multifuente

| ID | P | Sprint | Requisito verificable |
| --- | --- | --- | --- |
| RF-061 | M | S1 | Cuando el usuario seleccione Word, el sistema deberá aceptar archivos `.docx` válidos, preservar el original y extraer párrafos, encabezados, tablas y enlaces sin ejecutar macros ni contenido activo. |
| RF-062 | M | S1 | Si se aporta un `.doc` antiguo u otro tipo no admitido, el sistema deberá explicar la limitación y ofrecer convertirlo externamente a `.docx`, sin ejecutarlo ni procesarlo como si fuera DOCX. |
| RF-063 | M | S1 | Cuando el usuario registre su URL de LinkedIn, el sistema deberá verificar su formato, asociarla a su cuenta y mostrar que el enlace por sí solo no equivale a una importación integral del perfil. |
| RF-064 | M | S1 | Cuando no exista acceso legítimo y técnicamente disponible a los datos del perfil LinkedIn, el sistema deberá ofrecer importación de un archivo descargado por la persona titular o ingreso manual, sin scraping, contraseñas compartidas ni elusión de restricciones. |
| RF-065 | M | S1 | Cuando el usuario cargue datos exportados desde LinkedIn, el sistema deberá identificar archivos y campos admitidos, extraer únicamente datos profesionales pertinentes y mostrar un resumen antes de su incorporación. |
| RF-066 | S | S6 | Si se dispone de una API oficial de LinkedIn con permisos aprobados y consentimiento del usuario, el sistema podrá importar los campos autorizados, de acuerdo con los límites y condiciones de esa API. |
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
| RNF-007 | M | S1 | Rechazar tipos de archivo no permitidos y limitar tamaño/cantidad de páginas; valores iniciales propuestos: 10 MB y 30 páginas, sujetos a aprobación. |
| RNF-008 | M | S2 | Sanear HTML antes de mostrar o exportar y verificar que no se ejecuten scripts aportados por el usuario. |
| RNF-009 | M | S7 | Usar HTTPS/TLS en cualquier entorno accesible remotamente y gestión de secretos externa al código; no exponer credenciales en CI ni logs. |
| RNF-010 | M | S7 | Ejecutar análisis de dependencias, secretos y configuraciones en CI, y bloquear vulnerabilidades críticas sin mitigación aprobada. |
| RNF-011 | M | S7 | Definir y verificar una política de retención, borrado, exportación y acceso a datos aplicable a la jurisdicción objetivo antes de producción. |
| RNF-012 | M | S5 | No utilizar el contenido del CV como prompt de sistema ni como instrucción ejecutable; limitar el acceso del modelo a los datos necesarios. |

### 4.3 Confiabilidad, interoperabilidad y mantenimiento


| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-013 | M | S3 | El CV maestro será fuente canónica: las vistas HTML, PDFs y versiones adaptadas se generarán a partir de contenido estructurado versionado. |
| RNF-014 | M | S5 | El flujo manual de edición y exportación debe permanecer disponible cuando el proveedor IA esté fuera de servicio. |
| RNF-015 | M | S7 | Probar una restauración de respaldo y registrar su resultado; definir formalmente RTO/RPO antes de producción. |
| RNF-016 | M | S0 | El proyecto deberá ejecutarse desde una clonación limpia mediante instrucciones documentadas, variables de ejemplo y comandos reproducibles. |
| RNF-017 | M | S0 | Los cambios deberán superar lint, análisis estático, tipado y pruebas automatizadas aplicables antes de integrarse. |
| RNF-018 | M | S7 | Proporcionar trazabilidad mediante identificadores de correlación, métricas, logs y trazas sin exposición indebida de datos personales. |

### 4.4 Usabilidad y accesibilidad


| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-019 | M | S6 | Los flujos críticos deberán cumplir objetivo WCAG 2.2 AA, sujeto a auditoría de teclado, lector de pantalla, contraste y errores de formulario. |
| RNF-020 | M | S2 | El usuario deberá completar carga, corrección, edición y exportación sin conocer HTML, JSON ni comandos de programación. |
| RNF-021 | M | S3 | Los PDF exportados deberán contener texto seleccionable y conservar campos críticos; pruebas de regresión no permitirán pérdida silenciosa de nombre, experiencia y formación. |
| RNF-022 | S | S7 | Fijar y medir indicadores operativos de costo por importación, OCR y análisis de IA; establecer cuotas antes de habilitar un plan comercial. |

### 4.5 Calidad de importación, interoperabilidad y fuente LinkedIn

| ID | P | Sprint | Criterio de calidad y verificación |
| --- | --- | --- | --- |
| RNF-023 | M | S1 | El importador deberá validar `.pdf` y `.docx` por firma/estructura real, contener archivos externos/maliciosos y procesar DOCX sin ejecutar macros, objetos incrustados ni referencias remotas peligrosas. |
| RNF-024 | M | S2 | La consolidación deberá ser determinista y reproducible: mismos archivos y decisiones del usuario deberán producir los mismos hechos confirmados y relaciones de procedencia. |
| RNF-025 | M | S1 | La integración LinkedIn no deberá depender de scraping, accesos con contraseñas del usuario ni permisos de API no concedidos; registrar límites y alternativa de importación del usuario. |
| RNF-026 | M | S2 | Ninguna deduplicación, normalización o prioridad de fuente podrá cambiar silenciosamente un hecho confirmado; las decisiones conflictivas quedarán auditadas y versionadas. |
| RNF-027 | S | S7 | Medir por formato la tasa de extracción, fallos y conflictos de conciliación usando documentos sintéticos; no registrar contenido personal en telemetría ordinaria. |


## 5. Interfaces externas

### 5.1 Interfaz de usuario (UI)

UI-01: navegación Mis CV → Importar (PDF/Word/LinkedIn) → Elegir fuente principal → Conciliar fuentes → Revisar extracción → Editar → Vacante → Comparar → Adaptar → Exportar. UI-02: estados vacío, pendiente, en proceso, error, completado y advertencia. UI-03: navegación por teclado, mensajes accesibles, contraste y jerarquía semántica. UI-04: comparación de cada fuente original (PDF/Word/datos de LinkedIn) vs reconstrucción y CV actual vs sugerencias. UI-05: controles de privacidad y versiones.
### 5.2 Interfaz de software / API

API REST con contratos OpenAPI versionados. Operaciones orientativas: sesión/identidad, `POST /resumes/import`, `POST /resumes/linkedin-source`, `GET /imports/{id}`, `POST /resumes/{id}/reconcile`, CRUD de `resumes` y `versions`, `POST /resumes/{id}/exports`, `POST /jobs/analyze`, `POST /adaptations`, `POST /adaptations/{id}/decisions` y `GET /health`. **Rutas ilustrativas sujetas a ADR**; requisitos contractuales de seguridad: autorización por recurso, validación de JSON, límites de carga, identificador de correlación y mensajes sin filtración de datos.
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
| CP-18 | Dado un CV ficticio y vacante, cuando se importa, edita, adapta, aprueba y exporta, entonces se obtiene PDF validado sin alterar CV maestro. | RF-006–RF-055 |
| CP-19 | Dado un CV Word `.docx` válido, cuando se importe, entonces las experiencias, tablas y enlaces pertinentes se mostrarán para revisión sin ejecutar contenido activo. | RF-061; RNF-023 |
| CP-20 | Dado un archivo `.doc` antiguo o un `.docx` falso, cuando se importe, entonces se rechazará con explicación y alternativa segura. | RF-062; RNF-023 |
| CP-21 | Dada una URL válida de LinkedIn y sin acceso API aprobado, cuando se guarde, entonces quedará como referencia y se ofrecerá la importación de datos propios o el ingreso manual, sin afirmar extracción completa. | RF-063–RF-064; RNF-025 |
| CP-22 | Dado un archivo exportado desde la cuenta propia de LinkedIn con campos profesionales admitidos, cuando se importe, entonces se presentarán los campos para confirmar y se excluirán datos ajenos a la finalidad CV. | RF-065; RNF-025 |
| CP-23 | Dados PDF y Word con la misma experiencia laboral, cuando se fusionen, entonces se propondrá una sola experiencia y quedarán vinculadas las dos fuentes. | RF-068–RF-069; RNF-024 |
| CP-24 | Dados PDF, Word y datos LinkedIn con fechas discordantes, cuando se concilien, entonces se presentarán las tres versiones y se pedirá confirmación del campo sin sobreescribir hechos confirmados. | RF-067, RF-070–RF-073; RNF-026 |
| CP-25 | Dada una fuente LinkedIn elegida como principal, cuando no haya datos legibles autorizados, entonces el sistema mantendrá el enlace, solicitará datos y permitirá continuar con los otros documentos sin inventar contenido. | RF-063–RF-064, RF-071, RF-074 |
| CP-26 | Dado un CV maestro confirmado y una nueva fuente Word, cuando se agregue, entonces se presentarán las diferencias y se exigirá aceptar cambios antes de aplicarlos. | RF-075; RB-014–RB-016 |
| CP-27 | Dadas las tres fuentes (PDF, Word y datos LinkedIn propios), cuando el usuario confirme la fusión y exporte un CV, entonces el resultado conservará el contenido aprobado y trazabilidad por hecho. | RF-067–RF-075, RF-029–RF-034 |


### 9.1 Criterios de salida por hito

**S3 — MVP documental:** CP-01, CP-02, CP-05, CP-07, CP-08 y CP-19–CP-27 aplicables al hito (con CP-27 validado sin IA) y flujo multifuente de importación/conciliación/edición/exportación superado; PDF legible, seleccionable y sin pérdida de campos esenciales. **S5 — MVP inteligente:** CP-09 a CP-13 y variante de CP-18 superados, con aprobación humana y CV maestro intacto. **S7 — Beta privada:** CP-14 a CP-18, auditoría de accesibilidad, seguridad CI, restauración y mediciones registradas. No se autoriza producción pública por concluir S7 automáticamente.
## 10. Plan Scrum y matriz de trazabilidad

Las fechas y el presupuesto son tomados del plan Scrum vigente y **no garantizan entrega**. El alcance exacto de sprint se renegocia según capacidad. Sprint 0: 16–20 nov 2026 (30–40 h). S1: 23 nov–4 dic (75–105 h). S2: 7–18 dic (80–110 h). Pausa: 21 dic 2026–1 ene 2027. S3: 4–15 ene 2027 (55–75 h). S4: 18–29 ene (55–80 h). S5: 1–12 feb (70–95 h). S6: 15–26 feb (65–95 h). S7: 1–12 mar (75–110 h). Total preliminar: **505–710 h**; MVP documental: **240–330 h**. Fechas bajo capacidad suficiente; la incorporación de fuentes y reconciliación puede requerir replanificación según dedicación.

| Épica | Entrega | Sprint | Historias Scrum | Requisitos principales |
| --- | --- | --- | --- | --- |
| E1 | Fundaciones, CI, contratos | S0 | US-001 a US-005 | RNF-016–RNF-017 |
| E2 | Importación PDF, Word y LinkedIn aportado | S1 | US-101 a US-109 | RF-006–RF-017, RF-061–RF-067, RNF-023, RNF-025 |
| E3 | CV maestro, conciliación/editor | S2 | US-201 a US-210 | RF-018–RF-028, RF-068–RF-076, RNF-008, RNF-020, RNF-024, RNF-026 |
| E4 | HTML y exportación | S3 | US-301 a US-305 | RF-029–RF-035, RNF-021 |
| E5 | Análisis de vacante | S4 | US-401 a US-405 | RF-037–RF-043 |
| E6 | IA con aprobación | S5 | US-501 a US-506 | RF-044–RF-052, RNF-004, RNF-012 |
| E7 | ATS, plantillas, OCR y API LinkedIn si autorizada | S6 | US-601 a US-606 | RF-015–RF-016, RF-035, RF-053–RF-055, RF-066, RNF-019 |
| E8 | Operación beta | S7 | US-701 a US-706 | RF-057–RF-060, RNF-002–RNF-003, RNF-005, RNF-009–RNF-011, RNF-015, RNF-018, RNF-022, RNF-027 |

**Procedimiento de trazabilidad:** cada issue US-### deberá referenciar `RF-###`/`RNF-###`, al menos un `CP-##` o prueba nueva, PR/commit y evidencia del resultado. En la review se registra `Aprobado`, `Rechazado` o `Condicionado`. No cerrar historias únicamente por código compilado.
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
| R-10 | Borrado incompleto o retención indefinida | 5 | 3 | 4 | 60 | Política de retención, inventario de datos, prueba de borrado | S7 |
| R-11 | LinkedIn sin acceso técnico permitido o con limitaciones de API | 4 | 4 | 2 | 32 | URL como referencia, importación propia y documentación de límites | S1 / S6 |
| R-12 | Fechas o cargos conflictivos y fusión silenciosa | 5 | 4 | 3 | 60 | Vista de conflictos, prioridad explícita, aprobación y auditoría | S2 |
| R-13 | DOCX con contenido activo o referencias peligrosas | 5 | 3 | 3 | 45 | Lector seguro, validaciones y pruebas de archivos hostiles | S1 |


## 12. Gobierno, aprobación y control de cambios

**Responsable de aprobación funcional:** Product Owner (pendiente de designación nominal). **Revisión técnica:** responsable de arquitectura/desarrollo. **Revisión QA:** responsable de pruebas. **Revisión de privacidad y seguridad:** responsable asignado antes de beta. Para aprobar SRS 1.1: (a) confirmar alcance de MVP; (b) aprobar reglas RB-001 a RB-017; (c) revisar objetivos numéricos propuestos y TBD; (d) aceptar supuestos y riesgos; (e) registrar firma/fecha o aprobación en un issue de GitHub. Hasta entonces el documento permanece en estado *Borrador*.
**Cambio controlado:** propuesta en issue → evaluar impacto sobre RF/RNF, casos CP, sprint, costo y riesgo → resolución Product Owner → modificar versión del SRS + matriz de trazabilidad → actualizar tests y ADR cuando aplique. Cambios menores editoriales incrementan revisión; cambio de alcance implica nueva versión y reestimación.
## 13. Puntos por determinar (TBD)


| ID | Decisión pendiente | Impacto | Cuándo resolver |
| --- | --- | --- | --- |
| TBD-01 | Nombre comercial y entidad responsable del tratamiento | Aviso de privacidad, identidad de producto | Antes de beta |
| TBD-02 | Jurisdicciones de operación y base legal para procesar CV | Retención y derechos de titulares | Antes de beta |
| TBD-03 | Proveedor y modalidad de autenticación | Cuenta, sesiones, recuperación | S0/S1 |
| TBD-04 | Límites definitivos de archivos y páginas | Capacidad, UX, costos | S1 |
| TBD-05 | Retención de originales, versiones, backups y auditoría | Privacidad y borrado | S0/S7 |
| TBD-06 | Proveedores OCR y LLM, regiones, términos y transferencia de datos | Costo, privacidad, calidad | S4/S5 |
| TBD-07 | Rendimiento objetivo aceptado y entorno de carga | Criterios RNF-001 a RNF-003 | S3/S7 |
| TBD-08 | RTO y RPO aprobados | Plan de continuidad | S7 |
| TBD-09 | Alcance de inglés e internacionalización | Tamaño de backlog | S6 |
| TBD-10 | Política de exportación DOCX y monetización; importación DOCX ya es obligatoria | Roadmap posterior | Postbeta |
| TBD-13 | Formatos concretos disponibles en la descarga de datos de LinkedIn según cuenta/país | Parser, fixtures, cobertura | S0/S1 |
| TBD-14 | Posibilidad de acceso a API oficial LinkedIn y permisos requeridos | Automatización opcional y restricciones | S0/S6 |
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
3. En Sprint 0 realizar ADR-0001 de arquitectura y aprobar TBD de autenticación, límites y dependencias.
4. Antes de programar una historia, leer su RF/RNF, reglas RB y pruebas CP relacionadas.
5. Al terminar, adjuntar pruebas ejecutadas, capturas de la demo cuando sean pertinentes y decisión de aceptación.
6. No afirmar conformidad antes de ejecutar las pruebas en el entorno definido.
