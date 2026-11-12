$ErrorActionPreference = 'Stop'
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$pythonPath = Join-Path $projectRoot '.venv\Scripts\python.exe'
if (!(Test-Path $pythonPath)) { throw 'Ejecuta primero scripts/setup-windows.ps1.' }

Push-Location $projectRoot
try {
    & $pythonPath -m pip check
    if ($LASTEXITCODE -ne 0) { throw 'Dependencias Python incompatibles.' }
    & $pythonPath -m ruff check backend/src backend/tests
    if ($LASTEXITCODE -ne 0) { throw 'Fallo Ruff.' }
    & $pythonPath -m pytest backend/tests -q
    if ($LASTEXITCODE -ne 0) { throw 'Fallaron las pruebas del backend.' }
    foreach ($taskName in @('check', 'test', 'build')) {
        & npm.cmd --prefix frontend run $taskName
        if ($LASTEXITCODE -ne 0) { throw "Fallo frontend: $taskName" }
    }
    Write-Host 'Verificacion local completada.'
} finally {
    Pop-Location
}
