$ErrorActionPreference = 'Stop'
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$pythonPath = Join-Path $projectRoot '.venv\Scripts\python.exe'

Push-Location $projectRoot
try {
    if (!(Test-Path $pythonPath)) {
        & py -3.11 -m venv .venv
        if ($LASTEXITCODE -ne 0) { throw 'No se pudo crear .venv. Instala Python 3.11.' }
    }
    & $pythonPath -c 'import sys; sys.exit(not ((3, 11) <= sys.version_info[:2] < (3, 14)))'
    if ($LASTEXITCODE -ne 0) { throw 'La version de Python no es compatible.' }
    $nodeVersion = [version]((& node --version).TrimStart('v'))
    if (!(($nodeVersion.Major -eq 22 -and $nodeVersion.Minor -ge 12) -or $nodeVersion.Major -ge 24)) {
        throw 'Instala Node 22.12+ o Node 24 LTS.'
    }
    & $pythonPath -m pip --isolated install --index-url https://pypi.org/simple -e './backend[dev]'
    if ($LASTEXITCODE -ne 0) { throw 'Fallo la instalacion del backend.' }
    & npm.cmd --prefix frontend ci --offline=false --cache "$projectRoot\.local\npm-cache"
    if ($LASTEXITCODE -ne 0) { throw 'Fallo la instalacion del frontend.' }
    if (!(Test-Path .env)) { Copy-Item .env.example .env }
    if (!(Test-Path frontend/.env.local)) {
        Set-Content frontend/.env.local 'VITE_API_BASE_URL=http://127.0.0.1:8000' -Encoding ascii
    }
    Write-Host 'Entorno listo. Verificar: powershell -File .\scripts\check-windows.ps1'
} finally {
    Pop-Location
}
