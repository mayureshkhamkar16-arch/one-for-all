# one-for-all: one-line Windows installer for Claude Code
# Usage:
#   iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
#   (local) .\install.ps1 -NoHooks            # commands only
#   (local) .\install.ps1 -NoCompanions       # skip ponytail, caveman, i-have-adhd
#   (local) .\install.ps1 -HookProfile minimal
#   (local) .\install.ps1 -HookProfile off

[CmdletBinding()]
param(
  [switch]$NoHooks,
  [switch]$NoCompanions,
  [ValidateSet("standard","minimal","off")]
  [string]$HookProfile = "standard"
)

$ErrorActionPreference = "Stop"
$repo = "mayureshkhamkar16-arch/one-for-all"
$branch = "main"
$dest = "$env:USERPROFILE\.claude"
$tmp = "$env:TEMP\one-for-all-install"

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  one-for-all: Claude Code skill installer" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

Write-Host "[1/4] Downloading from github.com/$repo..." -ForegroundColor Yellow
$zipUrl = "https://github.com/$repo/archive/refs/heads/$branch.zip"
$zipPath = "$tmp\ofa.zip"
Invoke-WebRequest -UseBasicParsing -Uri $zipUrl -OutFile $zipPath

Write-Host "[2/4] Extracting..." -ForegroundColor Yellow
Expand-Archive -Force -Path $zipPath -DestinationPath $tmp
$src = Get-ChildItem -Directory $tmp | Where-Object { $_.Name -like "one-for-all-*" } | Select-Object -First 1

Write-Host "[3/4] Preparing .claude folders..." -ForegroundColor Yellow
foreach ($d in @("skills", "commands", "agents")) {
  New-Item -ItemType Directory -Force -Path "$dest\$d" | Out-Null
}

if (Test-Path "$dest\skills\one-for-all") {
  if (Test-Path "$dest\skills\one-for-all.bak") { Remove-Item -Recurse -Force "$dest\skills\one-for-all.bak" }
  Rename-Item "$dest\skills\one-for-all" "one-for-all.bak"
}

Write-Host "[4/4] Installing skill, commands, agents..." -ForegroundColor Yellow
Copy-Item -Recurse -Force "$($src.FullName)" "$dest\skills\one-for-all"
Copy-Item -Recurse -Force "$dest\skills\one-for-all\commands\*" "$dest\commands\"
if (Test-Path "$dest\skills\one-for-all\dist\claude-agents") {
  Copy-Item -Recurse -Force "$dest\skills\one-for-all\dist\claude-agents\*" "$dest\agents\"
}

Remove-Item -Recurse -Force $tmp

$hooksMsg = "skipped"
if (-not $NoHooks -and $HookProfile -ne "off") {
  $python = Get-Command python -ErrorAction SilentlyContinue
  if (-not $python) { $python = Get-Command python3 -ErrorAction SilentlyContinue }
  if ($python) {
    $pyVer = & $python.Source -c "import sys;print(sys.version_info[0]*100+sys.version_info[1])" 2>$null
    if ([int]$pyVer -ge 308) {
      Write-Host "[hooks] Installing $HookProfile profile..." -ForegroundColor Yellow
      & $python.Source "$dest\skills\one-for-all\scripts\install_hooks.py" --profile $HookProfile
      if ($LASTEXITCODE -eq 0) { $hooksMsg = "$HookProfile profile" }
      else { $hooksMsg = "install_hooks.py exited $LASTEXITCODE; run manually" }
    } else {
      $hooksMsg = "python < 3.8 found; run install_hooks.py manually after upgrading"
    }
  } else {
    $hooksMsg = "python not on PATH; run scripts\install_hooks.py manually (3.8+)"
  }
}

$compMsg = "skipped"
if (-not $NoCompanions -and $env:OFA_NO_COMPANIONS -ne "1") {
  $py = Get-Command python -ErrorAction SilentlyContinue
  if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
  if ($py) {
    Write-Host "[companions] Installing ponytail, caveman, i-have-adhd (pinned commits)..." -ForegroundColor Yellow
    & $py.Source "$dest\skills\one-for-all\scripts\companions.py" install
    $compMsg = "see lines above; OFA bundled styles work either way"
  }
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "  Install done" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "  Skill:    $dest\skills\one-for-all"
Write-Host "  Commands: $dest\commands  (/ofa-plan, /ofa-build, ...)"
Write-Host "  Agents:   $dest\agents"
Write-Host "  Hooks:    $hooksMsg"
Write-Host "  Companions: $compMsg"
Write-Host ""
Write-Host "  Next: restart Claude Code, then try /ofa-go build me a landing page"
Write-Host ""
