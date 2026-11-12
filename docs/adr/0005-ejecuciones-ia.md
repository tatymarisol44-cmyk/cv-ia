# ADR-0005 — Trazabilidad, costos y evaluación de IA

Fecha: 11-11-2026. Estado: diseño para S4–S5, no implementado.

AdaptationRun referencia una versión del CV y de la vacante, proveedor/modelo,
versión y hash de prompt, reglas y esquema, parámetros, hashes de entradas,
costos estimados/reales y decisiones humanas. El contenido sensible se mantiene
en almacenamiento autorizado; no se duplica en logs. Guardar metadatos permite
auditar, pero no garantiza repetir exactamente una respuesta probabilística.

PostgreSQL será la autoridad de reservas y consumo: reserva atómica antes de
llamar, reconciliación al responder y liberación ante fallo. Presupuesto por
usuario/día, tokens, timeout y reintentos se configuran; sin valores aprobados
las llamadas reales quedan apagadas. Circuit breaker: propuesta inicial de
apertura tras 5 fallos consecutivos y prueba semiaabierta tras 60 s; ajustar en
evaluación, no exponer mensajes privados del proveedor.

Caché de respuestas apagada por defecto. Si se habilita: clave por propietario,
hash de entrada, versión de CV, modelo, prompt y parámetros; TTL y retención
aprobados, borrado junto al dato, sin reutilizar respuestas de otras cuentas.
No se requiere Redis para reservar presupuesto. Proveedor de respaldo opcional
y solo tras aprobar privacidad, región, costos y condiciones aplicables.

Antes de cambiar modelo, prompt o reglas: corpus sintético versionado,
regresión factual, revisión humana de calidad y pares equivalentes que varían
atributos no pertinentes al puesto. Tolerancia cero a acreditaciones inventadas;
umbrales de utilidad y criterio de sesgo se fijan y firman antes del uso real.
No se afirma que una métrica aislada elimine sesgos.

Los CP-48, CP-49 y CP-54 evalúan este contrato. La IA no puede aprobar sus
propias sugerencias ni modificar el maestro; el editor/exportador manual
seguirán funcionando ante fallo, presupuesto agotado o feature flag apagado.
