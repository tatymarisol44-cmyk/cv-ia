$ErrorActionPreference = 'Stop'
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$pythonPath = Join-Path $projectRoot '.venv\Scripts\python.exe'
if (!(Test-Path $pythonPath)) { throw 'Ejecuta primero scripts/setup-windows.ps1.' }

Push-Location $projectRoot
try {
    & $pythonPath -m pip check
    if ($LASTEXITCODE -ne 0) { throw 'Dependencias Python incompatibles.' }
    & $pythonPath -m ruff check --config backend/pyproject.toml backend/src backend/tests scripts
    if ($LASTEXITCODE -ne 0) { throw 'Fallo Ruff.' }
    & $pythonPath -m mypy --config-file backend/pyproject.toml backend/src
    if ($LASTEXITCODE -ne 0) { throw 'Fallo mypy estricto.' }
    & $pythonPath scripts/check_srs.py
    if ($LASTEXITCODE -ne 0) { throw 'Fallo la validacion del SRS.' }
    & $pythonPath -m pytest backend/tests -q --cov=cvia --cov-branch --cov-config=backend/pyproject.toml --cov-fail-under=85 --cov-report=term-missing
    if ($LASTEXITCODE -ne 0) { throw 'Fallaron las pruebas del backend.' }
    foreach ($taskName in @('lint', 'check', 'test:coverage', 'build')) {
        & npm.cmd --prefix frontend run $taskName
        if ($LASTEXITCODE -ne 0) { throw "Fallo frontend: $taskName" }
    }
    Write-Host 'Verificacion local completada.'
} finally {
    Pop-Location
}
