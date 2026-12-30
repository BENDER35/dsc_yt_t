$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = Resolve-Path (Join-Path $ScriptDir "..")
$py = Get-Command py -ErrorAction SilentlyContinue
if ($py) { & py -3 (Join-Path $Root "src\dsc_yt_t.py") @args; exit $LASTEXITCODE }
$python = Get-Command python -ErrorAction SilentlyContinue
if ($python) { & python (Join-Path $Root "src\dsc_yt_t.py") @args; exit $LASTEXITCODE }
Write-Error "Python 3 not found. Install Python 3.9+ from https://www.python.org/downloads/"
