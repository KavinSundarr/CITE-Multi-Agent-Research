# Research OS bootstrap (Windows) — installs the prerequisites, then sets up a vault.
# Usage:  powershell -ExecutionPolicy Bypass -File bootstrap.ps1
$ErrorActionPreference = "Continue"
Write-Host "=== Research OS bootstrap (Windows) ===" -ForegroundColor Cyan

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
  Write-Host "winget not found. Install 'App Installer' from the Microsoft Store, then re-run." -ForegroundColor Red
  exit 1
}

$pkgs = @(
  @{ id = "Obsidian.Obsidian";     name = "Obsidian" },
  @{ id = "DigitalScholar.Zotero"; name = "Zotero" },
  @{ id = "Python.Python.3.12";    name = "Python" },
  @{ id = "Git.Git";               name = "git" },
  @{ id = "astral-sh.uv";          name = "uv" }
)
foreach ($p in $pkgs) {
  Write-Host "Installing $($p.name)…" -ForegroundColor Yellow
  winget install -e --id $p.id --accept-package-agreements --accept-source-agreements --silent
}

Write-Host "`nScaffolding the vault (community plugins + Better BibTeX + MCP)…" -ForegroundColor Cyan
if (Get-Command python -ErrorAction SilentlyContinue) {
  python "$PSScriptRoot\setup.py" --plugins --bbt
} else {
  Write-Host "Python was just installed and isn't on this terminal's PATH yet." -ForegroundColor Yellow
  Write-Host "Close and reopen the terminal, then run:" -ForegroundColor Yellow
  Write-Host "    python `"$PSScriptRoot\setup.py`" --plugins --bbt"
}

Write-Host "`nDone. Remaining manual steps: open the vault in Obsidian, turn on community plugins," -ForegroundColor Green
Write-Host "install the staged Better BibTeX .xpi in Zotero, fill in CLAUDE.md, and sign into Claude." -ForegroundColor Green
