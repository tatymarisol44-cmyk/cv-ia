# Correcciones de la revisión del SRS

11 de noviembre de 2026. Resultado: **SRS 1.2 corregido, pendiente de aprobación humana**.
Esta revisión modifica requisitos, planificación y calidad; no implementa los
futuros módulos de autenticación, importación ni IA por el hecho de describirlos.

## Entregables

- Fuente canónica: [SRS_CV_IA.md](SRS_CV_IA.md), versión 1.2, UTF-8 sin BOM.
- Derivado Word: [SRS_CV_IA_v1.2.docx](SRS_CV_IA_v1.2.docx), con tablas reales,
  títulos y diagrama de contexto renderizado, no un bloque Mermaid impreso.
- [Plan revisado](PLAN_SCRUM.md) y [registro de gobierno](REGISTRO_GOBIERNO.md).
- [124 RF/RNF con CP](TRAZABILIDAD_v1.2.md) y
  [59 historias con CP](TRAZABILIDAD_HISTORIAS_v1.2.md).
- ADR-0001 ampliado; ADR-0002 de fuentes preservado; ADR-0003 de calidad,
  ADR-0004 de identidad/privacidad y ADR-0005 de gobierno IA.

Las versiones 1.1 del plan y del SRS permanecen intactas como historial.
Los originales externos no se sobrescribieron.

## Contraste de las observaciones recibidas

| Tema de la revisión | Comprobación y corrección |
| --- | --- |
| Basura de codificación y BOM | El Markdown original es UTF-8 sin BOM, sin carácter de reemplazo. El DOCX original es ZIP/XML válido; no contiene el prefijo de basura indicado. No se atribuye el problema a un BOM sin evidencia. Se exportó un DOCX nuevo y se validó su XML. Un DOCX no es un archivo de texto al que se aplique «guardar como UTF-8». |
| Tablas y flowchart crudos | El Markdown original ya usa tablas GFM y Mermaid vallado. Se conserva ese formato y se añade validador; el Word nuevo convierte tablas e inserta imagen del contexto. |
| Calidad no verificable | ADR-0003 y comandos reales de Biome, Ruff, mypy estricto, TypeScript, pruebas y cobertura en local y CI. ADR-0002 ya existía: no se reutiliza su número para otra decisión. |
| Alta, verificación, recuperación y MFA | RF-077–RF-080 en S1; CP-28–CP-30, ADR-0004 y nueva US-110. Proveedor y operación siguen pendientes. |
| Prioridades | RF-005 pasa a M/S1; RF-026/027 a M/S2. RF-028 ya era M/S2 y se conserva. RF-059/060 pasan a S1 para no diferir estados e idempotencia a S7. |
| CSRF, fuerza bruta, contraseñas y secretos | RNF-028/029/031, controles y parámetros iniciales propuestos en ADR-0004; CP-31/32/55. No se afirma que CORS cubra CSRF. |
| Pentest y WAF | RNF-032 exige revisión y pentest antes de beta remota; WAF requiere decisión por exposición, sin sustituir autorización ni imponer un proveedor. |
| Casos de aceptación ausentes | CP-28–CP-58 completan RF-036, RF-055, RF-058/059/060 y RNF, además de huecos identificados. El validador no permite RF/RNF ni US huérfanos. Cada escenario futuro sigue pendiente de evidencia. |
| Cola y almacenamiento | ADR-0001 define JobQueue, worker, Celery y broker Redis/Valkey propuestos; ObjectStore S3 privado. Validar compatibilidad, licencia, región y costos antes del primer uso. No se instalaron servicios ficticios. |
| Caché y estado frontend | Presupuesto transaccional en PostgreSQL; no requiere Redis. Estado React local ahora y TanStack Query cuando exista estado remoto. No se impone Redux sin necesidad. |
| Migraciones y observabilidad | PostgreSQL/SQLAlchemy/Alembic; OpenTelemetry/OTLP, destinos Prometheus/Loki propuestos. Costos desde S5 y pruebas de migración/rollback. |
| Modelo, prompt y reproducibilidad | RF-081 y ADR-0005 guardan manifiestos, versiones y hashes; se distingue auditoría de repetición exacta de una respuesta probabilística. |
| Cuotas y circuit breaker | RF-086, RNF-033 y CP-49: reservas atómicas por usuario/día, límites, timeout y apertura del circuito. Sin valores aprobados no se habilitan llamadas reales. |
| Caché IA y proveedor de respaldo | RF-087/088 son C: apagados por defecto, separados por usuario y solo tras aprobar datos/proveedor/costos. No se aumenta el MVP con dependencias obligatorias innecesarias. |
| Calidad y sesgos IA | RNF-034, CP-48/54, corpus sintético versionado y pares equivalentes; una acreditación inventada bloquea liberación. No se promete ausencia universal de sesgo. |
| Privacidad, DPA y portabilidad | RNF-011/036 y RF-082/083: responsable, fundamento, aviso, retención y encargados antes de datos reales. No se presume que GDPR/CCPA apliquen universalmente. La selección jurídica y contractual queda pendiente de revisión responsable. |
| Accesibilidad | RNF-019 aplica a todos los flujos ofrecidos; pruebas incrementales y auditoría manual de lector de pantalla antes de beta. No se declara WCAG AA por pasar unit tests. |
| Capacidad | Reserva propuesta del 20 %: 606–852 h sobre la base histórica. S1-A identidad/privacidad y S1-B lectores; RF-066 y US-606 posteriores a beta. Fechas sujetas a capacidad y reestimación de nuevas historias, sin promesa de entrega. |
| Lenguaje normativo | «Deberá» para obligaciones; «podrá» para capacidades C. Todos los RF M se comprueban automáticamente contra ambigüedad. |
| Riesgos y bus factor | Reevaluación en cada review y tras cambios/incidentes; registro residual pendiente, sin inventar puntuaciones. Continuidad de una desarrolladora documentada. |
| Glosario, firmas y supuestos | Se amplía terminología y se incorporan tablas de firmas y A-01–A-07 con fecha, responsable y evidencia. No se inventan aprobaciones. |
| Versionado de API | `/api/v1` para negocio; `/health` operacional. Nueva versión mayor para rupturas y ventana de deprecación propuesta de 90 días, con excepción de seguridad justificada. |
| Feature flags y liberación | RF-085 y RNF-035: puerta en servidor, rollback y migraciones compatibles; despliegue gradual o blue-green según plataforma, no ambos por obligación. |
| Notificaciones | RF-084: estado autorizado en la aplicación desde S1; email optativo y sin contenido del CV. |
| Costos e hitos | RNF-022 pasa a M/S5. CP-27 se denomina E2E documental sin IA; CP-18 E2E inteligente. §9.1 separa bloqueantes, condicionales y No aplica. |

## Validación ejecutada

Entorno local: Python 3.11.9, Node 24.19.0. Herramientas: Biome 2.6.7,
mypy 2.4.1, Ruff 0.17.4, pytest-cov 7.1.0, Vitest/V8 4.1.12.

- 17 pruebas backend aprobadas; cobertura combinada de líneas y ramas 100 %
  del backend actual, frente a mínimo 85 %.
- 20 pruebas frontend aprobadas; líneas 100 %, sentencias 98,88 %, funciones
  100 % y ramas 91,11 %, frente a mínimos 80/80/80/70 %.
- Biome y Ruff sin errores; mypy estricto sin incidencias en 11 archivos fuente.
- `scripts/check_srs.py`: UTF-8/GFM/Mermaid, IDs, 124 RF/RNF con CP y 59 US
  vinculadas. Matrices generadas y comprobadas, sin omitir historias futuras.
- Exportación Word: ZIP/XML, tablas, imagen, todos los RF/RNF y hash SHA-256
  del Markdown canónico verificados. El diagrama se inspeccionó visualmente. La paginación
  final en Microsoft Word requiere revisión humana; no se afirma haberla hecho.
- npm informó 0 vulnerabilidades durante la instalación de herramientas.

Las pruebas no cubren funcionalidades futuras: la cobertura alta corresponde
al esqueleto y demostración actuales. Persisten la deprecación del TestClient
Starlette/httpx y la revisión visual de Taste, ambas ya registradas aparte.

## Decisiones pendientes antes de aprobación/uso real

Designar responsables y firmantes; confirmar alcance/prioridades nuevas y
capacidad semanal; seleccionar identidad y región; definir fundamento aplicable,
aviso, retención, encargados y límites definitivos de archivos. Los parámetros
de sesión, rate limit, presupuesto y recuperación siguen siendo propuestas hasta
validarse con el proveedor y la responsable del producto.

## Fuentes primarias consultadas

OWASP [autenticación](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
y [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html),
W3C [WCAG 2.2](https://www.w3.org/TR/WCAG22/),
[Biome](https://biomejs.dev/reference/configuration/) y
[mypy](https://mypy.readthedocs.io/en/stable/config_file.html).
Consulta: 11-11-2026. Se usaron para definir controles, no para afirmar
conformidad jurídica o seguridad ya implementadas.
