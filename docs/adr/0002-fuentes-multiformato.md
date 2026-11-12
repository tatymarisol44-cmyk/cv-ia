# ADR-0002 — Modelo canónico de fuentes y procedencia

**Estado:** propuesta de diseño para Sprint 1–2. **Fecha:** 2026-11-11.

## Contexto

Un usuario puede aportar PDF, DOCX y datos de LinkedIn en cualquier orden, con diferencias y duplicados.

## Decisión

Cada origen ingresa por un adaptador a hechos estructurados con `source_id`, posición y estado de confirmación. El CV maestro guarda los hechos validados por el usuario; la fuente prioritaria propone valores, pero nunca resuelve conflictos automáticamente.

La URL de LinkedIn es una referencia; no constituye por sí sola autorización de lectura. Se soportarán primero archivos exportados por el titular o carga manual. Una integración oficial requiere permisos específicos y evaluación legal/técnica.

## Consecuencias

Mayor volumen de metadatos, a cambio de verificabilidad y control humano. La conciliación queda en Sprint 2 y no se implementa como heurística silenciosa.
