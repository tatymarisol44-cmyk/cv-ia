# Mantener esta terminal abierta. Ctrl+C detiene los servidores iniciados aqui.
$ErrorActionPreference = 'Stop'
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$pythonPath = Join-Path $projectRoot '.venv\Scripts\python.exe'
$vitePath = Join-Path $projectRoot 'frontend\node_modules\vite\bin\vite.js'
$logPath = Join-Path $projectRoot '.local\logs'
$apiProcess = $null
$webProcess = $null
if (!(Test-Path $pythonPath) -or !(Test-Path $vitePath) -or !(Test-Path "$projectRoot\.env")) {
    throw 'Ejecuta primero scripts/setup-windows.ps1.'
}
foreach ($portNumber in @(8000, 5173)) {
    $listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, $portNumber)
    try { $listener.Start() }
    catch { throw "El puerto $portNumber esta ocupado. Deten el servidor anterior." }
    finally { $listener.Stop() }
}
New-Item -ItemType Directory -Force -Path $logPath | Out-Null
try {
    # Sin --reload: el proceso Python queda bajo control de esta terminal.
    $apiProcess = Start-Process -FilePath $pythonPath -WorkingDirectory $projectRoot -WindowStyle Hidden -PassThru -ArgumentList @(
        '-m', 'uvicorn', 'cvia.main:app', '--env-file', '.env', '--host', '127.0.0.1', '--port', '8000'
    ) -RedirectStandardOutput "$logPath\api.log" -RedirectStandardError "$logPath\api-error.log"
    $webProcess = Start-Process -FilePath (Get-Command node).Source -WorkingDirectory "$projectRoot\frontend" -WindowStyle Hidden -PassThru -ArgumentList @(
        "`"$vitePath`"", '--host', '127.0.0.1'
    ) -RedirectStandardOutput "$logPath\web.log" -RedirectStandardError "$logPath\web-error.log"
    $ready = $false
    for ($attempt = 0; $attempt -lt 30; $attempt++) {
        if ($apiProcess.HasExited -or $webProcess.HasExited) { throw "Un servidor fallo. Consulta $logPath" }
        try {
            $health = Invoke-RestMethod http://127.0.0.1:8000/health -TimeoutSec 1
            $web = Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing -TimeoutSec 1
            if ($health.status -eq 'ok' -and $web.StatusCode -eq 200) { $ready = $true; break }
        } catch { Start-Sleep -Milliseconds 500 }
    }
    if (!$ready) { throw "Los servidores no respondieron. Consulta $logPath" }
    Write-Host 'API: http://127.0.0.1:8000/docs'
    Write-Host 'Web: http://127.0.0.1:5173'
    Write-Host "Logs: $logPath. Ctrl+C para detener."
    while (!$apiProcess.HasExited -and !$webProcess.HasExited) { Start-Sleep -Seconds 1 }
    throw "Un servidor se detuvo. Consulta $logPath"
} finally {
    foreach ($ownedProcess in @($apiProcess, $webProcess)) {
        if ($null -ne $ownedProcess -and !$ownedProcess.HasExited) { Stop-Process -Id $ownedProcess.Id }
    }
}
