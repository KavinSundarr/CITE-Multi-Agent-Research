#!/usr/bin/env python3
"""
Research OS installer.

Scaffolds (or upgrades) an Obsidian vault with the Research OS pipeline: the vault
structure + templates, the Claude commands/agents, the parameterized scripts, the
Semantic Scholar MCP server, and machine-specific config — with no hardcoded paths.

Usage:
  python setup.py                       # interactive
  python setup.py --vault "/path/vault" # install into an existing vault
  python setup.py --new   "/path/vault" # create a new vault folder and install
  python setup.py --zotero "/path/Zotero" --no-mcp
"""
import argparse, json, os, platform, shutil, subprocess, sys, urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent
TEMPLATE = REPO / "vault-template"
SCRIPTS_SRC = REPO / "scripts"
COMMANDS_SRC = REPO / ".claude" / "commands"
AGENTS_SRC = REPO / ".claude" / "agents"
MCP_GIT = "git+https://github.com/FujishigeTemma/semantic-scholar-mcp"
OBSIDIAN_PLUGINS = {
    "realclaudian": "YishenTu/claudian",
    "dataview": "blacksmithgu/obsidian-dataview",
    "obsidian-zotero-desktop-connector": "obsidian-community/obsidian-zotero-integration",
}
BBT_REPO = "retorquere/zotero-better-bibtex"
WIN = platform.system() == "Windows"


def info(msg): print(f"  {msg}")


def obsidian_config():
    if WIN:
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData/Roaming"))
        return base / "obsidian" / "obsidian.json"
    if platform.system() == "Darwin":
        return Path.home() / "Library" / "Application Support" / "obsidian" / "obsidian.json"
    return Path.home() / ".config" / "obsidian" / "obsidian.json"


def list_vaults():
    cfg = obsidian_config()
    if not cfg.exists():
        return []
    try:
        data = json.loads(cfg.read_text(encoding="utf-8"))
        return [Path(v["path"]) for v in data.get("vaults", {}).values() if "path" in v]
    except Exception:
        return []


def choose_vault(args):
    if args.vault:
        return Path(args.vault).expanduser()
    if args.new:
        p = Path(args.new).expanduser(); p.mkdir(parents=True, exist_ok=True); return p
    vaults = list_vaults()
    print("\nWhere should Research OS be installed?")
    for i, v in enumerate(vaults, 1):
        print(f"  {i}. {v}")
    print("  n. create a NEW vault folder")
    choice = input("Pick a number, or 'n': ").strip().lower()
    if choice == "n" or not vaults:
        path = input("New vault path: ").strip()
        p = Path(path).expanduser(); p.mkdir(parents=True, exist_ok=True); return p
    return vaults[int(choice) - 1]


def copy_tree(src, dst):
    copied = skipped = 0
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        rel = Path(root).relative_to(src)
        (dst / rel).mkdir(parents=True, exist_ok=True)
        for f in files:
            if f == ".gitkeep" or f.endswith(".pyc"):
                continue
            t = dst / rel / f
            if t.exists():
                skipped += 1; continue
            shutil.copy2(Path(root) / f, t); copied += 1
    return copied, skipped


def install_mcp():
    if not shutil.which("uv"):
        info("! uv not found — skipping MCP install. Install uv (https://docs.astral.sh/uv/) and re-run,")
        info("  or run:  uv tool install " + MCP_GIT)
        return None
    info("installing Semantic Scholar MCP (uv tool install)...")
    subprocess.run(["uv", "tool", "install", MCP_GIT], check=False)
    exe = "semantic-scholar-mcp" + (".exe" if WIN else "")
    cand = Path.home() / ".local" / "bin" / exe
    if cand.exists():
        return cand
    found = shutil.which("semantic-scholar-mcp")
    return Path(found) if found else None


def write_mcp_json(vault, exe):
    cfg = {"mcpServers": {"semantic-scholar": {
        "type": "stdio",
        "command": str(exe) if exe else "{{SEMANTIC_SCHOLAR_MCP_PATH}}",
        "args": ["serve"],
    }}}
    (vault / ".claude").mkdir(parents=True, exist_ok=True)
    (vault / ".claude" / "mcp.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    info("wrote .claude/mcp.json" + ("" if exe else "  (fill in the MCP path once installed)"))


def configure_zotero(vault, args):
    if args.zotero:
        zd = Path(args.zotero).expanduser()
    else:
        default = Path.home() / "Zotero"
        if (default / "zotero.sqlite").exists():
            info(f"Zotero found at {default} (default) — no config needed."); return
        ans = input(f"Zotero not at {default}. Enter your Zotero data dir (blank to skip): ").strip()
        if not ans:
            info("skipped Zotero config — set RESEARCH_OS_ZOTERO or edit .research-os.json later."); return
        zd = Path(ans).expanduser()
    (vault / ".research-os.json").write_text(json.dumps({"zotero_dir": str(zd)}, indent=2), encoding="utf-8")
    info(f"wrote .research-os.json (zotero_dir = {zd})")


def next_steps(vault, args):
    step2 = ("Community plugins were downloaded + enabled. In Obsidian: Settings -> Community plugins ->\n"
             "     turn ON community plugins, then restart. Also turn ON Dataview's 'Enable JavaScript Queries'."
             if args.plugins else
             "Settings -> Community plugins -> install + enable Claudian, Zotero Integration, and Dataview\n"
             "     (also turn ON Dataview's 'Enable JavaScript Queries').")
    step3 = ("In Zotero: Tools -> Plugins -> gear -> Install Plugin From File -> pick the .xpi in your vault."
             if args.bbt else
             "In Zotero: install the Better BibTeX add-on.")
    print(f"""
[OK] Research OS installed into:  {vault}

Next steps (the parts that need a GUI):
  1. Open this folder as a vault in Obsidian (Open folder as vault).
  2. {step2}
  3. {step3}
  4. Open CLAUDE.md and fill in your topic, research questions, and scope.
  5. Restart Obsidian, then run:  /research status

Full guide: README.md and docs/ in this repo.
""")


def _gh_latest(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/releases/latest",
                                 headers={"User-Agent": "research-os-setup"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def _download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "research-os-setup"})
    with urllib.request.urlopen(req, timeout=60) as r:
        dest.write_bytes(r.read())


def install_obsidian_plugins(vault):
    info("installing Obsidian community plugins into the vault…")
    pdir = vault / ".obsidian" / "plugins"
    enabled = []
    for pid, repo in OBSIDIAN_PLUGINS.items():
        try:
            rel = _gh_latest(repo)
            assets = {a["name"]: a["browser_download_url"] for a in rel.get("assets", [])}
            target = pdir / pid
            target.mkdir(parents=True, exist_ok=True)
            got_main = False
            for name in ("manifest.json", "main.js", "styles.css"):
                if name in assets:
                    _download(assets[name], target / name)
                    got_main = got_main or name == "main.js"
            if got_main:
                enabled.append(pid); info(f"  + {pid} ({rel.get('tag_name','')})")
            else:
                info(f"  ! {pid}: no main.js asset — install from Obsidian's plugin browser instead")
        except Exception as e:
            info(f"  ! {pid}: {e} — install from Obsidian's plugin browser instead")
    if enabled:
        cpj = vault / ".obsidian" / "community-plugins.json"
        existing = json.loads(cpj.read_text(encoding="utf-8")) if cpj.exists() else []
        merged = list(dict.fromkeys(existing + enabled))
        cpj.write_text(json.dumps(merged, indent=2), encoding="utf-8")
        info(f"  enabled {len(enabled)} plugins (turn on community plugins in Obsidian once, then restart)")


def stage_better_bibtex(vault):
    info("staging Better BibTeX (.xpi)…")
    try:
        rel = _gh_latest(BBT_REPO)
        xpi = next((a for a in rel.get("assets", []) if a["name"].endswith(".xpi")), None)
        if not xpi:
            info("  ! no .xpi asset found"); return
        _download(xpi["browser_download_url"], vault / xpi["name"])
        info(f"  saved {xpi['name']} into the vault — in Zotero: Tools -> Plugins -> gear -> Install Plugin From File")
    except Exception as e:
        info(f"  ! could not fetch Better BibTeX: {e}")


def main():
    ap = argparse.ArgumentParser(description="Install Research OS into an Obsidian vault.")
    ap.add_argument("--vault", help="install into this existing vault path")
    ap.add_argument("--new", help="create a new vault folder at this path and install")
    ap.add_argument("--zotero", help="Zotero data directory (if not ~/Zotero)")
    ap.add_argument("--no-mcp", action="store_true", help="skip installing the Semantic Scholar MCP server")
    ap.add_argument("--plugins", action="store_true", help="download + enable the Obsidian community plugins into the vault")
    ap.add_argument("--bbt", action="store_true", help="download the Better BibTeX .xpi into the vault (install it in Zotero manually)")
    args = ap.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    print("Research OS - setup\n")
    vault = choose_vault(args)
    print(f"\nInstalling into: {vault}\n")

    c1, s1 = copy_tree(TEMPLATE, vault)
    info(f"vault template: {c1} files copied, {s1} skipped (already present)")
    c2, _ = copy_tree(COMMANDS_SRC, vault / ".claude" / "commands")
    c3, _ = copy_tree(AGENTS_SRC, vault / ".claude" / "agents")
    info(f"Claude commands/agents: {c2 + c3} files")
    c4, _ = copy_tree(SCRIPTS_SRC, vault / "scripts")
    info(f"scripts: {c4} files")

    exe = None if args.no_mcp else install_mcp()
    write_mcp_json(vault, exe)
    configure_zotero(vault, args)
    if args.plugins:
        install_obsidian_plugins(vault)
    if args.bbt:
        stage_better_bibtex(vault)
    next_steps(vault, args)


if __name__ == "__main__":
    main()
