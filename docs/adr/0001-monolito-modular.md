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
