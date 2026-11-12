# CV IA — Plataforma inteligente de currículums (Sprint 0)

**Para retomar el proyecto:** empieza por [CONTINUAR.md](CONTINUAR.md). La landing
está en `/` y el estudio de plantillas en `/studio`. La revisión visual de la
landing nueva está en curso; no se considera aprobada.

> Estado: **base técnica en desarrollo**. Incluye API ejecutable, interfaz React y tres plantillas de CV con datos sintéticos. **Todavía no admite cargar ni modificar CV reales**; esas capacidades pertenecen a Sprints 1–3. No es un producto de contratación listo para producción.

**Diseño con Taste:** abre la sección Plantillas para comparar Esencial, Editorial y Técnico, elegir color y espaciado e imprimir el CV ficticio desde el navegador. [Sistema de diseño](docs/DESIGN_SYSTEM.md). Esta demostración no sustituye la importación ni el servicio de exportación previstos en el SRS.

## ¿Qué vamos a construir?

Una aplicación para importar datos profesionales desde PDF, Word `.docx` y fuentes de LinkedIn suministradas por el titular; conciliarlos en un CV maestro editable; generar PDF/HTML y adaptar el CV a ofertas de empleo **sin inventar experiencia ni certificaciones**.

**LinkedIn:** pegar un enlace no autoriza ni garantiza acceso a todo el perfil. La importación de datos descargados por su propietario se programa para Sprint 1; una API oficial necesitaría autorización específica. No se realiza scraping.

## Requisitos para Windows + VS Code

- Visual Studio Code con extensiones **Python**, **Pylance**, **ESLint** (opcional) y **Prettier** (opcional).
- Python **3.11–3.13**; `py -3.11` en los ejemplos (cambia a `py -3.13` si es tu instalación).
- Node.js **22.12+** o **24 LTS**, con npm.
- Git.

### Inicio con un solo comando por paso (Windows)

Desde la raíz del proyecto:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup-windows.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-windows.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\dev-windows.ps1
```

`setup` instala dependencias y crea configuración local sin sobrescribir `.env` ni
`frontend/.env.local`. Necesita internet. `check` ejecuta Ruff, pruebas, tipos y
compilación. `dev` inicia API y web, comprueba que respondan y escribe logs en
`.local/logs`; mantener la terminal abierta y detener con Ctrl+C. El arranque
conjunto no recarga Python automáticamente; la tarea individual de API sí.
`ExecutionPolicy Bypass` solo se aplica al proceso invocado, sin cambiar la
política global de Windows.

En VS Code: **Terminal → Ejecutar tarea → Proyecto: preparar entorno / verificar
todo / iniciar API y web**. Web: http://127.0.0.1:5173; API: http://127.0.0.1:8000/docs.
Los puertos locales de este arranque son 8000 y 5173; si se cambian, actualizar
también tareas, configuración de Vite, URL del frontend y CORS.

Ver [verificación y backlog](docs/VERIFICACION_Y_BACKLOG.md) para el alcance real.

### 1. Preparar backend (terminal integrada PowerShell de VS Code)

```powershell
cd cv-ia
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".\backend[dev]"
uvicorn cvia.main:app --reload --host 127.0.0.1 --port 8000
```

Si la política PowerShell bloquea `Activate.ps1`, puedes usar directamente ` .\.venv\Scripts\python.exe -m pip ...` y ` .\.venv\Scripts\python.exe -m uvicorn ...`; no es necesario modificar la política global del equipo.

Visita [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) (debe mostrar `status: ok`) y [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) (Swagger/OpenAPI solo en desarrollo).

### 2. Preparar frontend (segunda terminal PowerShell)

```powershell
cd cv-ia\frontend
npm ci
npm run dev
```

En VS Code también puedes ejecutar `Terminal → Run Task → API: iniciar FastAPI` y `Web: iniciar Vite` después de instalar las dependencias.

Abrir [http://127.0.0.1:5173](http://127.0.0.1:5173). La portada consulta `/health` y el catálogo de fuentes al backend. Debe indicar **API conectada** si ambos procesos funcionan.

**Verificación local, 11-11-2026:** archivo `package-lock.json` generado; tipos, 3 pruebas frontend y compilación aprobados. Vite 7.3.8 y Vitest 4.1.12; npm reportó 0 vulnerabilidades en la consulta. CI usa `npm ci`; su ejecución en GitHub sigue pendiente.

### 3. Ejecutar pruebas

```powershell
# En la raíz, con .venv activado
python -m pytest backend/tests -q
# Configura PYTHONPATH si aún no instalaste el paquete editable:
# $env:PYTHONPATH = "backend/src"

# Alternativa desde la carpeta backend:
cd backend
python -m pytest -q
ruff check src tests
```

```powershell
# En frontend, después de npm install:
cd frontend
npm run check
npm run test
npm run build
```

## Estructura

```text
cv-ia/
├── backend/
│   ├── src/cvia/
│   │   ├── domain/                 # Reglas de negocio, sin frameworks
│   │   ├── application/            # Casos de uso
│   │   ├── interfaces/http/        # Adaptadores FastAPI
│   │   ├── infrastructure/         # Futuras implementaciones I/O
│   │   ├── config.py
│   │   └── main.py                 # Composition root
│   ├── tests/
│   └── pyproject.toml
├── frontend/
│   └── src/
│       ├── components/atoms/      # Atomic Design
│       ├── components/molecules/
│       ├── components/organisms/
│       ├── lib/                   # Utilidades puras
│       ├── services/              # API client
│       └── types/                 # Contratos tipados
├── docs/
│   ├── SRS_CV_IA_v1.1.md
│   ├── PLAN_SCRUM_v1.1.md
│   ├── architecture.md
│   ├── risks.md
│   └── adr/
├── .github/workflows/ci.yml
└── .env.example
```

## Contratos disponibles en Sprint 0

| Método | Ruta | Función |
|---|---|---|
| GET | `/health` | Estado del backend |
| GET | `/api/v1/meta/import-capabilities` | Fuentes previstas y estado REAL de implementación |
| GET | `/openapi.json` | Contrato OpenAPI generado por FastAPI |

**No hay endpoints de carga/edición aún.** El estado `planned` del catálogo no significa que los documentos ya puedan procesarse.

## Arquitectura y trabajo

- SRS: [docs/SRS_CV_IA_v1.1.md](docs/SRS_CV_IA_v1.1.md)
- Plan Scrum: [docs/PLAN_SCRUM_v1.1.md](docs/PLAN_SCRUM_v1.1.md)
- Diseño modular: [docs/architecture.md](docs/architecture.md)
- Decisiones ADR: [docs/adr/](docs/adr/)
- Riesgos: [docs/risks.md](docs/risks.md)
- Evidencia de Sprint 0: [docs/SPRINT_0_RESULTADOS.md](docs/SPRINT_0_RESULTADOS.md)
- Prompt para agente de VS Code: [docs/PROMPT_VERIFICAR_SPRINT_0.md](docs/PROMPT_VERIFICAR_SPRINT_0.md)

## Seguridad

- **No uses CV reales ni datos personales para las pruebas del Sprint 0.**
- No subir CV personales a GitHub ni introducir tokens en archivos versionados.
- Endpoints de solo lectura en Sprint 0; autenticación, almacenamiento seguro, control de acceso por usuario y cargas estarán en próximos sprints.
- Validar extensión no significa validar seguridad de un archivo: esa verificación se implementará en Sprint 1.
- CORS local no sustituye autenticación ni controles de acceso.

## GitHub

Inicializar localmente:

```powershell
git init
git add .
git commit -m "chore: inicializar proyecto CV IA Sprint 0"
```

Crea un repositorio privado en GitHub si deseas publicarlo allí; conecta el remoto desde VS Code y revisa que no se incluyan datos personales. **El proyecto no se ha subido ni desplegado automáticamente.**

## Pendientes para cerrar Sprint 0 en tu PC

1. Revisar visualmente el frontend conectado con FastAPI (humo HTTP aprobado).
2. Revisar y registrar archivos del repositorio Git local, inicializado dentro de `cv-ia`.
3. Crear un remoto privado y ejecutar GitHub Actions.
4. Revisar Sprint 0 y sus decisiones pendientes. El backlog siguiente está en `docs/VERIFICACION_Y_BACKLOG.md`.
