# one-for-all: one-line Windows installer for Claude Code
# Usage: iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex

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

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "  Install done" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "  Skill:    $dest\skills\one-for-all"
Write-Host "  Commands: $dest\commands  (/ofa-plan, /ofa-build, ...)"
Write-Host "  Agents:   $dest\agents"
Write-Host ""
Write-Host "  Next: restart Claude Code, then try /ofa-plan build a landing page"
Write-Host ""
