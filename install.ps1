# one-for-all: one-line Windows installer for Claude Code and every other AI tool found on this machine
# Usage:
#   iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
#   (CI) $env:OFA_SRC = <local checkout>   # install from a checkout instead of downloading
#   (local) .\install.ps1 -NoHooks            # commands only
#   (local) .\install.ps1 -NoCompanions       # skip ponytail, caveman, i-have-adhd, rtk
#   $env:OFA_NO_PYTHON = "1"                  # no private Python in ~\.ofa-python when this PC has none
#   (local) .\install.ps1 -HookProfile minimal
#   (local) .\install.ps1 -HookProfile off

[CmdletBinding()]
param(
  [switch]$NoHooks,
  [switch]$NoCompanions,
  [ValidateSet("standard","minimal","off")]
  [string]$HookProfile = "standard"
)

# In a child scope: run through iex, this script must not change the preferences of the window it was pasted into.
& {
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"   # Windows PowerShell downloads many times slower with the progress bar
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
$repo = "mayureshkhamkar16-arch/one-for-all"
$branch = "main"
# Claude Code reads CLAUDE_CONFIG_DIR when set; installing elsewhere loads nothing.
$dest = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { "$env:USERPROFILE\.claude" }
$tmp = "$env:TEMP\one-for-all-install"

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  one-for-all: skill installer (Claude Code + other AI tools)" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

if ($env:OFA_SRC) {
  # Local checkout instead of a download (used by CI).
  Write-Host "[1/4] Using local copy $env:OFA_SRC" -ForegroundColor Yellow
  $src = Get-Item $env:OFA_SRC
} else {
  Write-Host "[1/4] Downloading from github.com/$repo..." -ForegroundColor Yellow
  $zipUrl = "https://github.com/$repo/archive/refs/heads/$branch.zip"
  $zipPath = "$tmp\ofa.zip"
  Invoke-WebRequest -UseBasicParsing -Uri $zipUrl -OutFile $zipPath
  Write-Host "[2/4] Extracting..." -ForegroundColor Yellow
  Expand-Archive -Force -Path $zipPath -DestinationPath $tmp
  $src = Get-ChildItem -Directory $tmp | Where-Object { $_.Name -like "one-for-all-*" } | Select-Object -First 1
}
if (-not $src -or -not (Test-Path "$($src.FullName)\SKILL.md")) { throw "download incomplete, SKILL.md missing" }

Write-Host "[3/4] Preparing .claude folders..." -ForegroundColor Yellow
foreach ($d in @("skills", "commands", "agents")) {
  New-Item -ItemType Directory -Force -Path "$dest\$d" | Out-Null
}

# Old copies go outside every skills folder; a backup inside one loads as a second skill with the same name.
$backup = "$env:USERPROFILE\.ofa-backup"
function Count-Files([string]$dir) {
  (Get-ChildItem -Recurse -File -Force $dir | Where-Object { $_.FullName -notmatch '[\\/]\.git([\\/]|$)' }).Count
}
$want = Count-Files $src.FullName
# Every copy is checked file for file against the source; a short copy stops the install loudly.
function Put-Skill([string]$skills, [string]$tag) {
  if (Test-Path "$skills\one-for-all") {
    New-Item -ItemType Directory -Force -Path "$backup\$tag" | Out-Null
    if (Test-Path "$backup\$tag\one-for-all") { Remove-Item -Recurse -Force "$backup\$tag\one-for-all" }
    Move-Item "$skills\one-for-all" "$backup\$tag\one-for-all"
  }
  New-Item -ItemType Directory -Force -Path $skills | Out-Null
  Copy-Item -Recurse -Force "$($src.FullName)" "$skills\one-for-all"
  if (Test-Path "$skills\one-for-all\.git") { Remove-Item -Recurse -Force "$skills\one-for-all\.git" }
  $got = Count-Files "$skills\one-for-all"
  if ($got -ne $want) { throw "$skills\one-for-all has $got of $want files; rerun the installer" }
  # The Codex plugin's short entry skill; OpenCode would load it instead of the skill. The Claude copy, which the chat
  # zip is built from, loses it at the end.
  if ($tag -ne "claude") { Remove-Item -Recurse -Force "$skills\one-for-all\.codex-plugin\skills" }
}
if (Test-Path "$dest\skills\one-for-all.bak") {
  New-Item -ItemType Directory -Force -Path "$backup\claude" | Out-Null
  if (Test-Path "$backup\claude\one-for-all.bak") { Remove-Item -Recurse -Force "$backup\claude\one-for-all.bak" }
  Move-Item "$dest\skills\one-for-all.bak" "$backup\claude\one-for-all.bak"
}
Write-Host "[4/4] Installing skill, commands, agents..." -ForegroundColor Yellow
Put-Skill "$dest\skills" "claude"
Copy-Item -Recurse -Force "$dest\skills\one-for-all\commands\*" "$dest\commands\"
if (Test-Path "$dest\skills\one-for-all\dist\claude-agents") {
  Copy-Item -Recurse -Force "$dest\skills\one-for-all\dist\claude-agents\*" "$dest\agents\"
}
# Other AI tools read the same SKILL.md folder (Agent Skills format). Install only for tools present here.
$h = $env:USERPROFILE
$others = @()
# Kimi Code, OpenClaw, CodeBuddy and Qoder read ~/.agents/skills too (checked in each CLI's source).
$shared = @()
foreach ($t in @(@(".kimi-code", "Kimi"), @(".openclaw", "OpenClaw"), @(".codebuddy", "CodeBuddy"), @(".qoder", "Qoder"))) {
  if (Test-Path "$h\$($t[0])") { $shared += $t[1] }
}
if ((Test-Path "$h\.codex") -or (Test-Path "$h\.gemini") -or (Test-Path "$h\.agents\skills")) {
  Put-Skill "$h\.agents\skills" "agents"   # Codex and Gemini CLI both read ~/.agents/skills
  $others += "Codex/Gemini-CLI"
} elseif ($shared.Count -gt 0) {
  Put-Skill "$h\.agents\skills" "agents"
}
if (Test-Path "$h\.codex") {
  New-Item -ItemType Directory -Force -Path "$h\.codex\agents" | Out-Null
  Copy-Item -Force "$($src.FullName)\dist\codex-agents\*.toml" "$h\.codex\agents\"
}
if (Test-Path "$h\.cursor") { Put-Skill "$h\.cursor\skills" "cursor"; $others += "Cursor" }
if (Test-Path "$h\.copilot") { Put-Skill "$h\.copilot\skills" "copilot"; $others += "Copilot" }
if (Test-Path "$h\.config\opencode") { Put-Skill "$h\.config\opencode\skills" "opencode"; $others += "OpenCode" }
# Qwen Code reads ~/.qwen/skills and Markdown commands in ~/.qwen/commands; Hermes reads ~/.hermes/skills.
if (Test-Path "$h\.qwen") {
  Put-Skill "$h\.qwen\skills" "qwen"
  New-Item -ItemType Directory -Force -Path "$h\.qwen\commands" | Out-Null
  Copy-Item -Force "$($src.FullName)\commands\ofa-*.md" "$h\.qwen\commands\"
  $others += "Qwen"
}
if (Test-Path "$h\.hermes") { Put-Skill "$h\.hermes\skills" "hermes"; $others += "Hermes" }
$others += $shared
Remove-Item -Recurse -Force $tmp

# From here on a failing step is reported in the summary; it never stops the install.
$ErrorActionPreference = "Continue"
# Windows ships a python.exe that only opens the Store, so a candidate counts only when it runs.
function Find-Python {
  foreach ($name in @("python", "python3", "py", "$h\.ofa-python\python.exe")) {
    foreach ($cmd in @(Get-Command $name -All -CommandType Application -ErrorAction SilentlyContinue)) {
      $v = try { & $cmd.Source -c "import sys;print(sys.version_info[0]*100+sys.version_info[1])" 2>$null } catch { "" }
      if ("$v" -match '^\d+$' -and [int]"$v" -ge 308) { return $cmd.Source }
    }
  }
}
$scripts = "$dest\skills\one-for-all\scripts"
# No Python on this PC: a private copy (pinned, checked by SHA-256, no admin rights, PATH untouched) runs everything.
function Install-PrivatePython {
  if ($env:OFA_NO_PYTHON -eq "1" -or $env:OFA_OFFLINE -eq "1") { return }
  $arch = if ("$env:PROCESSOR_ARCHITECTURE $env:PROCESSOR_ARCHITEW6432" -match "ARM64") { "aarch64" } else { "x86_64" }
  $target, $sha, $url = (Select-String -Path "$scripts\python_pins.txt" -Pattern "^$arch-pc-windows-msvc ").Line -split " "
  $new = "$h\.ofa-python-new"
  Write-Host "[python] None found; downloading a private copy to $h\.ofa-python (about 22 MB)..." -ForegroundColor Yellow
  try {
    if (Test-Path $new) { Remove-Item -Recurse -Force $new }
    New-Item -ItemType Directory -Force -Path $new | Out-Null
    foreach ($try in 1..3) {
      try { Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile "$new\python.tar.gz" -ErrorAction Stop; break }
      catch { if ($try -eq 3) { throw }; Start-Sleep -Seconds 2 }
    }
    if ((Get-FileHash -Algorithm SHA256 "$new\python.tar.gz").Hash -ne $sha) { throw "checksum mismatch, nothing installed" }
    Push-Location $new
    try { & "$env:SystemRoot\System32\tar.exe" -xzf python.tar.gz } finally { Pop-Location }
    & "$new\python\python.exe" -c "import ssl, json"
    if ($LASTEXITCODE -ne 0) { throw "the downloaded Python does not run on this PC" }
    if (Test-Path "$h\.ofa-python") { Remove-Item -Recurse -Force "$h\.ofa-python" -ErrorAction Stop }
    Move-Item "$new\python" "$h\.ofa-python" -ErrorAction Stop
  } catch { Write-Host "[python] could not add it: $_" -ForegroundColor Red }
  finally { if (Test-Path $new) { Remove-Item -Recurse -Force $new } }
}
$py = Find-Python
if (-not $py) { Install-PrivatePython; $py = Find-Python }
$noPython = "NOT INSTALLED: no Python 3.8 or newer, and the private copy could not be added (see the [python] line above). Run this installer again, or first run: winget install -e --id Python.Python.3.13   and open a new window"

$hooksMsg = "skipped"
if (-not $NoHooks -and $HookProfile -ne "off") {
  if ($py) {
    Write-Host "[hooks] Installing $HookProfile profile..." -ForegroundColor Yellow
    & $py "$scripts\install_hooks.py" --profile $HookProfile
    if ($LASTEXITCODE -eq 0) { $hooksMsg = "$HookProfile profile" }
    else { $hooksMsg = "NOT INSTALLED: see the install_hooks.py message above, fix it and run this installer again" }
  } else { $hooksMsg = $noPython }
}

# Chat app skills (Claude, ChatGPT, Gemini) can only be added by upload, so leave the ready file where the user looks.
$chatMsg = "run python scripts\build_claude_ai.py, then upload the zip once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload)"
if ($py) {
  $chatDir = Join-Path $h "Downloads"
  if (-not (Test-Path $chatDir)) { $chatDir = $h }
  & $py "$scripts\build_claude_ai.py" "$chatDir\one-for-all.zip" | Out-Null
  if ($LASTEXITCODE -eq 0) { $chatMsg = "upload $chatDir\one-for-all.zip once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload); covers every chat on that account" }
}

$manageMsg = "needs python"
if ($py) {
  # Gemini CLI reads its own command format (TOML), so /ofa-<verb> works there too.
  if (Test-Path (Join-Path $h ".gemini")) { & $py "$scripts\install_commands.py" --gemini-only | Out-Null }
  # OFA_AGENTS=core installs the agents most tasks need; the skill still runs every other agent from its spec.
  if ($env:OFA_AGENTS -eq "core") { & $py "$scripts\ofa_manage.py" profile core | Out-Null }
  # The record lets list, repair and uninstall find every piece later.
  & $py "$scripts\ofa_manage.py" record | Out-Null
  if ($LASTEXITCODE -eq 0) { $manageMsg = "$py $scripts\ofa_manage.py list|repair|uninstall" }
}

$compMsg = "skipped"
if (-not $NoCompanions -and $env:OFA_NO_COMPANIONS -ne "1") {
  if ($py) {
    Write-Host "[companions] Installing ponytail, caveman, i-have-adhd and the rtk token compressor (pinned)..." -ForegroundColor Yellow
    & $py "$scripts\companions.py" install
    $missing = @("ponytail", "caveman", "i-have-adhd") | Where-Object { -not (Test-Path "$dest\skills\$_\SKILL.md") }
    $compMsg = if ($missing) { "$($missing -join ', ') not added as a skill folder (see the lines above); a missing one is retried at the next session start" }
               else { "ponytail, caveman, i-have-adhd installed; rtk: see the line above" }
  } else { $compMsg = $noPython }
}

# Claude Code also loads a skills folder with this manifest as a plugin: every command, agent and hook twice.
# ofa_manage.py record removes it too; this line covers a PC without Python.
$manifest = "$dest\skills\one-for-all\.claude-plugin\plugin.json"
if (Test-Path $manifest) { Remove-Item -Force $manifest }
$entry = "$dest\skills\one-for-all\.codex-plugin\skills"
if (Test-Path $entry) { Remove-Item -Recurse -Force $entry }

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "  Install done" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "  Skill:    $dest\skills\one-for-all ($want files, all checked)"
Write-Host "  Commands: $dest\commands  (/ofa-plan, /ofa-build, ...)"
Write-Host "  Agents:   $dest\agents"
Write-Host "  Hooks:    $hooksMsg"
Write-Host "  Companions: $compMsg"
Write-Host "  Chat apps: $chatMsg"
Write-Host "  Manage:   $manageMsg"
if ($others.Count -gt 0) { Write-Host "  Also in:  $($others -join ', ')" } else { Write-Host "  Also in:  no other AI tool found; rerun after installing one" }
Write-Host ""
Write-Host "  Next: restart your AI tool, then try /ofa-go build me a landing page"
Write-Host "        (tools without slash commands: ask it to use the one-for-all skill)"
Write-Host ""
}
