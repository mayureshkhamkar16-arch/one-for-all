# Install lifecycle check for PowerShell in a throwaway home: install, doctor, smoke, uninstall, assert zero
# leftovers, reinstall, assert identical state; 3 rounds. Never touches the real home folder.
#   pwsh -File gold/lifecycle.ps1 [-Src <checkout>] [-Rounds 3]
param([string]$Src = (Split-Path -Parent $PSScriptRoot), [int]$Rounds = 3)
$ErrorActionPreference = "Stop"
$t = Join-Path ([IO.Path]::GetTempPath()) ("ofa-life-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $t | Out-Null
$env:HOME = $t; $env:USERPROFILE = $t; $env:OFA_SRC = $Src; $env:PYTHONDONTWRITEBYTECODE = "1"
if (-not $env:OFA_NO_COMPANIONS) { $env:OFA_NO_COMPANIONS = "1" }
Remove-Item Env:CLAUDE_CONFIG_DIR -ErrorAction SilentlyContinue
foreach ($d in @(".gemini", ".qwen", ".codex", "Downloads", ".claude")) { New-Item -ItemType Directory -Force -Path (Join-Path $t $d) | Out-Null }
$settings = Join-Path $t ".claude\settings.json"
[IO.File]::WriteAllText($settings, '{"theme":"mine"}')
# One string, not two: -ne between arrays filters elements instead of comparing them.
function Snap { ((Get-ChildItem -Recurse -Force $t | ForEach-Object { $_.FullName.Substring($t.Length) } | Sort-Object) -join "`n") + "`n--- settings.json`n" + [IO.File]::ReadAllText($settings) }
function State { (Get-ChildItem -Recurse -Force -File $t | Where-Object { $_.FullName -notmatch '[\\/]\.one-for-all[\\/]' -and $_.Name -ne 'one-for-all.zip' } |
  ForEach-Object { $_.FullName.Substring($t.Length) + " " + (Get-FileHash $_.FullName).Hash } | Sort-Object) -join "`n" }
$py = (Get-Command python -ErrorAction SilentlyContinue).Source; if (-not $py) { $py = (Get-Command python3).Source }
$before = Snap
try {
  for ($i = 1; $i -le $Rounds; $i++) {
    & (Join-Path $Src "install.ps1") | Out-Null
    $s1 = State
    & $py -I (Join-Path $t ".claude\skills\one-for-all\scripts\doctor.py") --install
    if ($LASTEXITCODE -ne 0) { throw "doctor failed, round $i" }
    $plan = & $py -I (Join-Path $t ".claude\skills\one-for-all\scripts\route.py") "build a landing page"
    if (-not ($plan -match "MODE:")) { throw "smoke failed, round $i" }
    & (Join-Path $Src "install.ps1") -Uninstall | Out-Null
    $after = Snap
    if ($after -ne $before) { Compare-Object ($before -split "`n") ($after -split "`n") | Select-Object -First 30 | Format-Table | Out-String | Write-Host; throw "leftovers, round $i" }
    & (Join-Path $Src "install.ps1") | Out-Null
    if ((State) -ne $s1) { throw "reinstall differs, round $i" }
    & (Join-Path $Src "install.ps1") -Uninstall | Out-Null
    Write-Host "lifecycle round $i`: ok"
  }
} finally { Remove-Item -Recurse -Force $t -ErrorAction SilentlyContinue }
