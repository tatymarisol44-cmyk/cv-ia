# Matriz de riesgos inicial — Sprint 0

| ID | Riesgo | Severidad | Respuesta | Sprint |
|---|---|---|---|---|
| R-01 | PDFs escaneados y columnas se extraen mal | Alta | Clasificación, marcadores de incertidumbre, revisión | 1/6 |
| R-02 | DOCX con contenido peligroso, tipo falso o ZIP bomb | Alta | Validación profunda, aislamiento, cuotas, rechazo | 1 |
| R-03 | LinkedIn deniega acceso a API o scraping | Alta | Datos exportados por usuario, URL referencial, no scraping | 1 |
| R-04 | PDF/Word/LinkedIn contienen fechas incompatibles | Alta | Procedencia por campo, revisión explícita | 2 |
| R-05 | IA inventa logros y competencias | Crítica | Evidencias, validación de hechos, aprobación humana | 5 |
| R-06 | Usuario lee CV ajeno | Crítica | Autorización de objeto, tests con dos cuentas | 1/2 |
| R-07 | Exportación pierde texto o enlaces | Alta | Reextracción y pruebas de regresión con fixtures | 3 |
| R-08 | Costo LLM inesperado | Media | Cuotas por solicitud, tokens y presupuesto | 5 |
| R-09 | Servicios externos no responden | Media | Timeouts, fallback manual, reintentos limitados | 5/7 |
| R-10 | Dependencias frontend no verificadas en entorno de generación | Media | `npm install` en Windows, lockfile, CI remota | 0 |

Estos valores son clasificaciones iniciales, no resultados cuantitativos FMEA.
