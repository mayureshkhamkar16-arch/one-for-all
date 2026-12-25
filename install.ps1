# one-for-all: one-line installer for Windows PowerShell 5.1+ and PowerShell 7+ (Windows, macOS, Linux).
#   irm https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/v3.8.0/install.ps1 | iex
#   & ([scriptblock]::Create((irm https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/v3.8.0/install.ps1))) -DryRun
#   same with -Uninstall, -List, -Tool gemini,qwen, -RtkHook, -NoCompanions, -HookProfile minimal|off
# The download is the pinned release zip, checked against the release SHA256SUMS before it is unpacked.
# Uses return, never exit, so a piped run (irm | iex) does not close your PowerShell window.
# Env: OFA_SRC (local checkout, no download), OFA_VERSION=vX.Y.Z, OFA_NO_COMPANIONS=1, OFA_AGENTS=core,
#      OFA_NO_PYTHON=1 (no private Python in ~\.ofa-python when this PC has none), CLAUDE_CONFIG_DIR (Claude Code's own).

[CmdletBinding()]
param(
  [switch]$DryRun,
  [switch]$Uninstall,
  [switch]$List,
  [string[]]$Tool = @(),
  [switch]$RtkHook,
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
$version = if ($env:OFA_VERSION) { $env:OFA_VERSION } else { "v3.8.0" }
if ($version -notmatch '^v\d+\.\d+\.\d+$') { throw "OFA_VERSION must look like v1.2.3" }
# Same order as the Python scripts use, so both agree on the home folder.
$h = if ($env:HOME) { $env:HOME } else { $env:USERPROFILE }
$dest = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $h ".claude" }
$skill = Join-Path (Join-Path $dest "skills") "one-for-all"
if ($NoHooks) { $HookProfile = "off" }

# Python 3.8+ runs the shared install engine (scripts/adapters.py); without it only Claude Code gets the skill.
# Windows ships a python.exe that only opens the Store, so a candidate counts only when it runs.
function Find-Python {
  foreach ($name in @("python", "python3", "py", (Join-Path $h ".ofa-python\python.exe"))) {
    foreach ($cmd in @(Get-Command $name -All -CommandType Application -ErrorAction SilentlyContinue)) {
      # PowerShell 5.1 turns native stderr into an error under Stop; a broken interpreter is just skipped.
      $v = try { & $cmd.Source -c "import sys;print(sys.version_info[0]*100+sys.version_info[1])" 2>$null } catch { "" }
      if ("$v" -match '^\d+$' -and [int]"$v" -ge 308) { return $cmd.Source }
    }
  }
}
# No Python on this PC: a private copy (pinned, checked by SHA-256, no admin rights, PATH untouched) runs everything.
function Install-PrivatePython([string]$scripts) {
  if ($env:OFA_NO_PYTHON -eq "1" -or $env:OFA_OFFLINE -eq "1" -or $env:OS -ne "Windows_NT") { return }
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
$toolArgs = @()
if ($Tool.Count -gt 0) { $toolArgs = @("--tool", "claude-code") + ($Tool | ForEach-Object { @("--tool", $_) }) }

if ($Uninstall) {
  $manage = Join-Path $skill "scripts\ofa_manage.py"
  if (-not $py) { throw "uninstall needs Python 3.8+" }
  if (-not (Test-Path $manage)) { Write-Host "one-for-all is not installed at $skill; nothing to remove"; return }
  if ($DryRun) { & $py -I $manage uninstall --purge --dry-run; return }
  # Run from a copy: the purge deletes the folder this script lives in.
  $run = Join-Path ([IO.Path]::GetTempPath()) ("ofa-run-" + [guid]::NewGuid())
  New-Item -ItemType Directory -Path $run | Out-Null
  foreach ($d in @("scripts", "commands", "dist", "hooks", ".claude-plugin", "SKILL.md")) {
    if (Test-Path (Join-Path $skill $d)) { Copy-Item -Recurse -Force (Join-Path $skill $d) $run }
  }
  try { & $py -I (Join-Path $run "scripts\ofa_manage.py") uninstall --purge } finally { Remove-Item -Recurse -Force $run }
  Write-Host "one-for-all removed. Restart your AI tool."
  return
}

$tmp = Join-Path ([IO.Path]::GetTempPath()) ("ofa-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $tmp | Out-Null
try {
  if ($env:OFA_SRC) {
    $src = (Get-Item $env:OFA_SRC).FullName
    Write-Host "[OFA] source: local copy $src"
  } else {
    $base = "https://github.com/$repo/releases/download/$version"
    $asset = "one-for-all-$version.zip"
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    Write-Host "[OFA] downloading $asset ($version, pinned)"
    Invoke-WebRequest -UseBasicParsing -Uri "$base/$asset" -OutFile (Join-Path $tmp $asset)
    Invoke-WebRequest -UseBasicParsing -Uri "$base/SHA256SUMS" -OutFile (Join-Path $tmp "SHA256SUMS")
    $want = (Get-Content (Join-Path $tmp "SHA256SUMS") | Where-Object { $_ -match "^([0-9a-f]{64})\s+\*?$([regex]::Escape($asset))$" } |
      Select-Object -First 1) -replace '\s.*$', ''
    $got = (Get-FileHash -Algorithm SHA256 (Join-Path $tmp $asset)).Hash.ToLower()
    if (-not $want -or $want -ne $got) { throw "checksum mismatch for $asset (want $want, got $got); nothing installed" }
    Write-Host "[OFA] checksum ok: $got"
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $zip = [IO.Compression.ZipFile]::OpenRead((Join-Path $tmp $asset))
    try {
      # Refuse absolute or parent paths before unpacking.
      foreach ($e in $zip.Entries) { if ($e.FullName -match '(^[\\/]|^[A-Za-z]:|(^|[\\/])\.\.([\\/]|$))') { throw "unsafe path in archive: $($e.FullName)" } }
    } finally { $zip.Dispose() }
    Expand-Archive -Force -Path (Join-Path $tmp $asset) -DestinationPath (Join-Path $tmp "x")
    $src = (Get-ChildItem -Directory (Join-Path $tmp "x") | Select-Object -First 1).FullName
  }
  if (-not $src -or -not (Test-Path (Join-Path $src "SKILL.md"))) { throw "download incomplete, SKILL.md missing" }
  $eng = Join-Path $src "scripts\adapters.py"
  $pyNew = -not (Test-Path (Join-Path $h ".ofa-python"))
  if (-not $py -and -not $List -and -not $DryRun) { Install-PrivatePython (Join-Path $src "scripts"); $py = Find-Python }

  if ($List) {
    if (-not $py) { throw "-List needs Python 3.8+" }
    & $py -I $eng list; return
  }

  if ($DryRun) {
    Write-Host "[OFA] dry run: nothing below is written"
    if (-not $py) { Write-Host "[claude-code] skill   would copy: $skill (Python 3.8+ missing: Claude Code only)"; return }
    & $py -I $eng plan --src $src @toolArgs
    if ($HookProfile -ne "off") { & $py -I (Join-Path $src "scripts\install_hooks.py") --profile $HookProfile --dry-run }
    if (-not $NoCompanions -and $env:OFA_NO_COMPANIONS -ne "1") {
      $c = @("install", "--dry-run"); if ($RtkHook) { $c += "--rtk-hook" }
      & $py -I (Join-Path $src "scripts\companions.py") @c
    }
    Write-Host "[OFA] would write: $(Join-Path $h '.one-for-all') (install state), $(Join-Path $h 'Downloads\one-for-all.zip') (chat app upload)"
    return
  }

  # Folders this install creates are recorded so a purge can remove them again when empty.
  $relDest = if ($dest.StartsWith($h)) { $dest.Substring($h.Length).TrimStart('\', '/') -replace '\\', '/' } else { ".claude" }
  $candidates = @($relDest, "$relDest/skills", "$relDest/commands", "$relDest/agents", ".agents", ".agents/skills",
    ".codex/agents", ".gemini/commands", ".qwen/skills", ".qwen/commands", ".copilot/skills", ".cline/skills",
    ".cursor/skills", ".config/opencode/skills", ".hermes/skills", ".local", ".local/bin", ".local/share")
  $newDirs = $candidates | Where-Object { -not (Test-Path (Join-Path $h $_)) }

  # Backups made by older installers sit inside the skills folder and load as a duplicate skill.
  $oldBak = Join-Path $dest "skills\one-for-all.bak"
  if (Test-Path $oldBak) {
    $bak = Join-Path $h ".ofa-backup\claude"
    New-Item -ItemType Directory -Force -Path $bak | Out-Null
    if (Test-Path (Join-Path $bak "one-for-all.bak")) { Remove-Item -Recurse -Force (Join-Path $bak "one-for-all.bak") }
    Move-Item $oldBak $bak
  }

  if (-not $py) {
    Write-Host "[OFA] Python 3.8+ not found: installing for Claude Code only"
    foreach ($d in @("skills", "commands", "agents")) { New-Item -ItemType Directory -Force -Path (Join-Path $dest $d) | Out-Null }
    if (Test-Path $skill) {
      $bak = Join-Path $h ".ofa-backup\claude"
      New-Item -ItemType Directory -Force -Path $bak | Out-Null
      if (Test-Path (Join-Path $bak "one-for-all")) { Remove-Item -Recurse -Force (Join-Path $bak "one-for-all") }
      Move-Item $skill $bak
    }
    Copy-Item -Recurse -Force $src $skill
    # Claude Code loads a skills folder holding a plugin manifest as a plugin too, so everything would load twice.
    foreach ($x in @(".git", ".claude-plugin\plugin.json", ".codex-plugin\skills")) {
      if (Test-Path (Join-Path $skill $x)) { Remove-Item -Recurse -Force (Join-Path $skill $x) }
    }
    Copy-Item -Force (Join-Path $src "commands\ofa-*.md") (Join-Path $dest "commands")
    Copy-Item -Force (Join-Path $src "dist\claude-agents\*.md") (Join-Path $dest "agents")
    Write-Host "  Hooks, other AI tools, companions: NOT INSTALLED: no Python 3.8 or newer, and the private copy could not be added (see the [python] line above). Run this installer again, or first run: winget install -e --id Python.Python.3.13   and open a new window"
    Write-Host "[OFA] done. Restart Claude Code, then try /ofa-go build me a landing page"
    return
  }

  # From here on a failing step is reported, never a PowerShell error that stops the install halfway.
  $ErrorActionPreference = "Continue"
  & $py -I $eng install --src $src @toolArgs
  if ($LASTEXITCODE -ne 0) { throw "install engine failed (exit $LASTEXITCODE)" }
  if (-not (Test-Path (Join-Path $skill "SKILL.md"))) { throw "$skill\SKILL.md missing after copy" }
  $hooksMsg = "off"
  if ($HookProfile -ne "off") {
    & $py -I (Join-Path $skill "scripts\install_hooks.py") --profile $HookProfile | Out-Null
    $hooksMsg = if ($LASTEXITCODE -eq 0) { "$HookProfile profile" } else { "install_hooks.py exited $LASTEXITCODE" }
  }
  if (-not $NoCompanions -and $env:OFA_NO_COMPANIONS -ne "1") {
    # Optional: a failed download is reported, never fatal; rtk falls back to token_saver.
    $c = @("install"); if ($RtkHook) { $c += "--rtk-hook" }
    & $py -I (Join-Path $skill "scripts\companions.py") @c
  }
  $chatDir = Join-Path $h "Downloads"; if (-not (Test-Path $chatDir)) { $chatDir = $h }
  $chatMsg = "run python $skill\scripts\build_claude_ai.py, then upload the zip in your chat app's Skills settings"
  # From the checked source, not the installed copy: the chat app needs the plugin manifest a skills folder must not hold.
  & $py -I (Join-Path $src "scripts\build_claude_ai.py") (Join-Path $chatDir "one-for-all.zip") | Out-Null
  if ($LASTEXITCODE -eq 0) { $chatMsg = "upload $(Join-Path $chatDir 'one-for-all.zip') once in Claude (Settings, Capabilities, Skills), ChatGPT or Gemini (Skills, Create, Upload)" }
  if ($env:OFA_AGENTS -eq "core") { & $py -I (Join-Path $skill "scripts\ofa_manage.py") profile core | Out-Null }
  $mine = @(".one-for-all", ".ofa-backup") + @(if ($pyNew -and (Test-Path (Join-Path $h ".ofa-python"))) { ".ofa-python" })
  $created = (@($newDirs | Where-Object { Test-Path (Join-Path $h $_) }) + $mine) -join " "
  & $py -I (Join-Path $skill "scripts\ofa_manage.py") record --created $created | Out-Null

  Write-Host ""
  Write-Host "  Installed one-for-all $version"
  Write-Host "  Hooks:     $hooksMsg"
  Write-Host "  Chat apps: $chatMsg"
  Write-Host "  Check:     $py $skill\scripts\doctor.py --install"
  Write-Host "  Remove:    & ([scriptblock]::Create((irm https://raw.githubusercontent.com/$repo/$version/install.ps1))) -Uninstall"
  Write-Host "  Next: restart your AI tool, then try /ofa-go build me a landing page"
  Write-Host ""
} finally {
  if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
}
}
