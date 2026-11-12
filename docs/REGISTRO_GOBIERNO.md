# Gobierno del SRS 1.2

Fecha de apertura: 11-11-2026. Documento y políticas propuestos, sin firmas.
No registrar secretos, copias de identidad ni CV en estas tablas.

## Aprobaciones

| Rol | Responsable nominal | Versión | Decisión | Fecha | Evidencia |
| --- | --- | --- | --- | --- | --- |
| Producto | Por designar | 1.2 | Pendiente | Pendiente | Confirmar alcance, Must y capacidad |
| Arquitectura | Por designar | 1.2 | Pendiente | Pendiente | Revisar ADR-0001 a ADR-0005 |
| QA | Por designar | 1.2 | Pendiente | Pendiente | Revisar CP, umbrales y resultados reales |
| Privacidad / seguridad | Por designar | 1.2 | Pendiente | Pendiente | Responsable, jurisdicción, aviso, encargados y retención |

## Supuestos A-01 a A-07

| ID | Supuesto | Método de validación | Responsable | Última verificación | Resultado / evidencia |
| --- | --- | --- | --- | --- | --- |
| A-01 | Cuentas individuales sin colaboración avanzada | Review de alcance y prueba de aislamiento | Producto / QA | Pendiente | Propuesto; sin aceptación registrada |
| A-02 | Titular autorizado para cargar y tratar sus datos | Política y declaración de titular en S1 | Producto / privacidad | Pendiente | No se han habilitado cargas reales |
| A-03 | Fuentes pueden contradecirse y requieren revisión | Fixtures multifuente y CP-23–CP-26 | QA | Pendiente | Modelo documentado; lectores pendientes |
| A-04 | ATS orientativo, no certificación | Review de textos y CP-15 | Producto / QA | Pendiente | No hay motor ATS implementado |
| A-05 | Español inicial, inglés en beta | Inventario de todas las pantallas y CP-41 | Producto / QA | Pendiente | Interfaz actual en español; inglés pendiente |
| A-06 | No se compromete producción pública | Revisar alcance y autorización de despliegue | Producto | 11-11-2026 | Documentado; se guardó código privado, no se autorizó producción |
| A-07 | URL LinkedIn no garantiza importación completa | Validar formatos aportados y permisos oficiales antes de integración | Arquitectura / privacidad | Pendiente | Se documenta alternativa manual; acceso API no obtenido ni supuesto |

## Reevaluación FMEA

En cada Sprint Review y tras incidente o cambio de proveedor, actualizar
S/O/D/NPR residual, decisión y evidencia. No copiar una puntuación inicial
como si fuera un riesgo residual medido. Un riesgo grave exige revisión aun
si su NPR es bajo. Los valores iniciales permanecen en el SRS.

| Riesgo | Último sprint revisado | Fecha | Responsable | Evidencia | S/O/D/NPR residual | Próxima revisión |
| --- | --- | --- | --- | --- | --- | --- |
| R-01 | Pendiente | Pendiente | Arquitectura / QA | Extracción por formato | Pendiente | Review S1 |
| R-02 | Pendiente | Pendiente | Producto / QA | Corpus factual | Pendiente | Refinamiento S4 y Review S5 |
| R-03 | Pendiente | Pendiente | Seguridad / QA | Aislamiento A/B | Pendiente | Antes de cargas reales |
| R-04 | Pendiente | Pendiente | Seguridad / QA | Archivos hostiles / XSS | Pendiente | Review S1–S2 |
| R-05 | Pendiente | Pendiente | Seguridad / QA | Entradas adversariales | Pendiente | Review S5 |
| R-06 | Pendiente | Pendiente | QA | Texto reextraído | Pendiente | Review S3 |
| R-07 | Pendiente | Pendiente | Arquitectura | Fallo simulado del proveedor | Pendiente | Review S5 |
| R-08 | Pendiente | Pendiente | Producto | Horas disponibles y reserva | Pendiente | Cada planning y review |
| R-09 | Pendiente | Pendiente | Arquitectura / producto | Cuotas y costo sintético | Pendiente | Antes de llamadas reales |
| R-10 | Pendiente | Pendiente | Privacidad / QA | Inventario y borrado probado | Pendiente | Antes de datos reales y Review S7 |
| R-11 | Pendiente | Pendiente | Arquitectura / privacidad | Formatos y permisos autorizados | Pendiente | Review S1; API posterior a beta |
| R-12 | Pendiente | Pendiente | Producto / QA | Conflictos multifuente | Pendiente | Review S2 |
| R-13 | Pendiente | Pendiente | Seguridad / QA | DOCX hostiles y límites | Pendiente | Antes de cargas reales |

## Decisiones que bloquean datos reales

- Responsable y jurisdicción objetivo; fundamento aplicable y aviso de privacidad.
- Proveedor de identidad, región, MFA y recuperación compatibles con ADR-0004.
- Límites de carga y política de retención de originales, perfiles y respaldos.
- Encargados y contratos necesarios antes de cualquier transferencia a proveedor.
- Evidencia de autorización, aislamiento, CSRF y límites de intentos.

Estas decisiones no bloquean desarrollo con fixtures sintéticos. Deben cerrarse
antes del primer tratamiento real; no se posponen genéricamente a «antes de beta».
