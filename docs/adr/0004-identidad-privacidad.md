# ADR-0004 — Identidad y puerta de privacidad

Fecha: 11-11-2026. Estado: diseño propuesto para S1; no implementado.

## Decisión

Delegar identidad a un proveedor OIDC con alta, canal verificado, recuperación,
MFA y revocación. Usar Authorization Code con PKCE y validaciones de state,
nonce, issuer, audience y expiración según el flujo. Evitar desarrollar un
repositorio propio de contraseñas durante S1. Proveedor y región siguen
pendientes de selección con evidencia de compatibilidad, costos y contratos.

La aplicación mantiene autorización por propietario en servidor. Una sesión
con cookies requiere CSRF; cookies HttpOnly, Secure fuera de localhost y
SameSite compatible con el retorno de identidad. CORS no equivale a identidad.
Propuesta de sesión: 30 minutos de inactividad y 12 horas absolutas, revisable
antes de datos reales. Recuperación y revocación deben probarse con dos cuentas.

MFA es un Must del alcance S1; se propone exigirlo antes de cargar CV reales y
en operadores. Si se aceptan contraseñas: longitud mínima propuesta 15,
admitir al menos 64, gestores y pegado, bloqueo de contraseñas comprometidas,
sin reglas arbitrarias de composición ni rotación sin indicio de compromiso.
Rate limit inicial propuesto: 5 intentos fallidos por cuenta en 15 minutos y
límite adicional por IP con backoff; revisar accesibilidad y evitar bloquear
cuentas ajenas indefinidamente. Configurar y verificar estos límites en S1.

## Puerta antes de CV reales

La responsable del producto debe identificar responsable del tratamiento,
jurisdicción, fundamento aplicable, aviso, retención y procedimiento de derechos.
Revisar cada encargado y su DPA cuando proceda antes de enviarle datos, también
OCR/LLM si se incorporan después. No se afirma que GDPR/CCPA se apliquen a toda
persona o a toda beta por igual. Sin estas decisiones: solo datos sintéticos.

Definir secretos con ámbito mínimo, almacenamiento externo, revocación y
rotación probada. El calendario depende del proveedor y riesgo; rotación
inmediata tras compromiso, sin valores en el repositorio ni en evidencia.

## Operación

Antes de beta remota: revisión de seguridad y pentest con alcance acordado,
hallazgos y correcciones; evaluar WAF por exposición. No sustituir controles de
aplicación con WAF ni imponer una factura de infraestructura sin seleccionarla.
CP-28 a CP-32, CP-50 y CP-55 son especificaciones pendientes de implementación.

Referencias: OWASP Authentication y CSRF Cheat Sheets, consultadas 11-11-2026.
