# ADR-0001 — Monolito modular y Clean Architecture

**Estado:** propuesta implementada en Sprint 0; validar en Sprint Review. **Fecha:** 2026-11-11.

## Contexto

La aplicación requiere análisis de documentos, edición, almacenamiento, conciliación y adaptación. Una sola desarrolladora con apoyo de IA necesita bajo costo de operación y límites de responsabilidad claros.

## Decisión

Backend único FastAPI, dominios aislados por interfaces; frontend React independiente. Capas dominio -> aplicación -> adaptadores; las dependencias de código apuntan hacia el interior.

## Alternativas rechazadas

- Microservicios desde el primer día: complejidad de despliegue, trazas y datos distribuidos injustificada.
- Backend TS único: posible, pero extracción/OCR robusta en Python tiene mejor ecosistema para este alcance.
- Modelos ORM como entidades de negocio: acoplamiento con infraestructura.

## Consecuencias

Menor complejidad inicial y tests simples; si la carga documental crece puede extraerse a workers sin cambiar los casos de uso.

## Ampliación de diseño SRS 1.2

Estado: decisiones propuestas, infraestructura todavía no instalada. Conservar
el monolito de negocio, con un proceso worker separado para trabajos largos.

| Necesidad | Decisión / contrato | Momento |
| --- | --- | --- |
| Trabajos | Puerto JobQueue; Celery y broker Redis/Valkey como propuesta; tabla de trabajos con propietario, transiciones, idempotencia y reintentos acotados | S1, validar compatibilidad y recuperación antes de cargas reales |
| Archivos | Puerto ObjectStore; objetos privados compatibles S3, claves opacas y descarga autorizada; adaptador local solo para fixtures | S1; seleccionar proveedor, región y costo antes de datos reales |
| Persistencia | PostgreSQL, SQLAlchemy y migraciones Alembic; claves de propietario, integridad y concurrencia optimista | Primera persistencia protegida en S1; perfil completo en S2 |
| Estado frontend | React local para formularios; TanStack Query cuando haya datos remotos, sin duplicar servidor en Redux | S2; no añadir dependencias sin caso de uso |
| Presupuesto y caché | Cuotas atómicas en PostgreSQL; caché IA apagada por defecto, separada por usuario si se habilita | S5; Redis no es condición para medir presupuesto |
| Telemetría | OpenTelemetry → OTLP; Collector y destinos Prometheus/Loki propuestos; correlación sin CV ni credenciales | Correlación desde S0, costo desde S5, operación S7 |
| Identidad y calidad | ADR-0004 y ADR-0003; no duplicar ADR-0002, que gobierna fuentes | S0–S1 |

Antes de incorporar cada componente registrar versión, licencia, mantenimiento,
memoria y costo. No desplegar servicios por el mero hecho de enumerarlos.
WAF y blue-green/canario se eligen según exposición y capacidades del entorno,
no como requisitos de contratar un proveedor específico.
