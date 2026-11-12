# Arquitectura — Decisiones para Sprint 0

**Patrón:** monolito modular; frontend separado por HTTP. Lógica de negocio desacoplada de frameworks y de proveedores.

```mermaid
flowchart TB
    U[Usuario en navegador] --> F[Frontend React + TypeScript]
    F -->|HTTP JSON| H[FastAPI · adaptador HTTP]
    H --> A[Casos de uso]
    A --> D[Dominio CV, evidencias y fuentes]
    A -.-> P[Puertos de infraestructura]
    P -.-> S[Adaptador PDF / DOCX / LinkedIn proporcionado]
    P -.-> DB[(PostgreSQL, Sprint 2)]
    P -.-> AI[Proveedor LLM, Sprint 5]
    S -.-> O[(Almacenamiento privado, Sprint 1)]
```

Las conexiones punteadas son **futuras**, no infraestructura desplegada.

## Reglas

- Dominio no importa FastAPI, React, base de datos, PDF, OCR ni SDK de IA.
- Casos de uso coordinan reglas; adaptadores realizan E/S y validaciones de transporte.
- No existe extracción automática de un enlace LinkedIn sin vía autorizada.
- El CV maestro se construirá desde hechos con procedencia (fuente, segmento, confirmación).
- Cualquier campo contradictorio entre fuentes se resolverá con intervención humana antes de aceptarse.
- La IA debe poder fallar sin impedir edición y exportación manuales.
- Validar tipos estructurados y contratos HTTP explícitos en cada frontera.

## Puertos a implementar en Sprints 1–2

- `DocumentParser`: `parse(binary, metadata) -> ExtractedFacts` (una implementación por PDF, DOCX y datos LinkedIn exportados).
- `SourceRepository`: guardar fuentes y origen por usuario.
- `ResumeRepository`: CV maestro, experiencias, versiones, hechos aprobados.
- `ReconciliationService`: comparación explicable entre fuentes y propuesta de resolución.
- `DocumentRenderer`: generar HTML/PDF sin depender de proveedores externos.

No se incorporan anticipadamente hasta que exista un caso de uso y pruebas concretas.

## Orden de implantación

1. **S0:** API `/health`, catálogo, frontend mínimo, pruebas, documentación y CI.
2. **S1-A:** identidad, autorización, privacidad y cargas seguras antes de documentos reales; **S1-B:** lectores y revisión multifuente.
3. **S2:** consolidación humana, editor, persistencia.
4. **S3:** exportación con verificación de texto extraíble.
5. **S4–S5:** requisitos de vacantes, evidencia y adaptación con IA.
6. **S6–S7:** ATS, observabilidad operativa, rendimiento, recuperación.

## Interfaz y accesibilidad

Atomic Design en `frontend/src/components`, contraste, foco visible, carga/error, móvil y movimiento reducido. La demo actual solicita Google Fonts y no declara ausencia de terceros; antes de datos reales, revisar y aprobar recursos externos o alojarlos localmente. El objetivo WCAG 2.2 AA aplica a todos los flujos ofrecidos, con auditoría manual pendiente.

## Contratos de infraestructura y estado real

Ver ampliación de ADR-0001: JobQueue, objetos S3 privados, PostgreSQL/Alembic,
React/TanStack Query cuando haya datos remotos, OpenTelemetry/OTLP y cuotas
atómicas. Son decisiones para S1–S7, no servicios desplegados actualmente.
ADR-0003 define calidad ejecutable; ADR-0004 identidad y puerta de privacidad;
ADR-0005 presupuestos y manifiestos IA. La API actual solo ofrece lectura.
