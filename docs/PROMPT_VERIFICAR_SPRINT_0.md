# Prompt para el agente de desarrollo en VS Code — Cierre Sprint 0

Actúa como ingeniero de software senior y especialista en calidad. Estás en el repositorio `cv-ia`.

Lee, en este orden, `README.md`, `docs/SRS_CV_IA_v1.1.md`, `docs/PLAN_SCRUM_v1.1.md`, `docs/architecture.md`, `docs/adr/0001-monolito-modular.md`, `docs/SPRINT_0_RESULTADOS.md` y el código existente.

**Alcance exclusivo:** terminar la verificación del Sprint 0; NO implementar importación real, edición, IA, autenticación ficticia ni despliegues de Sprint 1 en adelante. No subir datos personales, no introducir credenciales en el repositorio y no ejecutar cambios destructivos.

Trabaja así:

1. Comprueba las versiones de Python, Node.js, npm y Git en Windows.
2. Instala dependencias de backend en `.venv` con Python compatible. No modifiques el Python global.
3. Ejecuta `pytest`, `ruff` y revisión de módulos. Repara fallos justificando cualquier cambio.
4. En `frontend` ejecuta `npm install`, genera `package-lock.json`, y después cambia CI a `npm ci`.
5. Ejecuta `npm run check`, `npm run test` y `npm run build`. No declares resultados que no mediste.
6. Inicia ambos procesos; abre el navegador en `http://127.0.0.1:5173`; verifica que `/health` y el catálogo se consultan. Revisa consola de navegador, contraste y vista móvil.
7. Verifica que ningún endpoint afirme permitir cargas reales y que la URL LinkedIn sea tratada solo como referencia.
8. Revisa `.gitignore` y confirma que no hay documentos reales, secretos ni rutas privadas en Git.
9. Si GitHub ya tiene un repositorio remoto aprobado, crea rama de trabajo y PR. Si NO existe, informa pasos de creación y solicita autorización antes de publicar.
10. Actualiza `docs/SPRINT_0_RESULTADOS.md` con comandos, resultados, incidencias y pruebas de aceptación. A continuación prepara una Sprint Review con demo del estado real.

**Definition of Done Sprint 0:** backend y frontend corren localmente; pruebas, typecheck, lint y build pasan; CI pasa una vez subido a GitHub; lockfile de npm generado; arquitectura y ADR documentados; Product Owner aprueba.

Detente al finalizar el Sprint 0 y presenta la evidencia. No inicies Sprint 1 automáticamente.
