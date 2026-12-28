"""Manage personal skill copies. No elevated permissions or Python packages needed."""
import sys
sys.dont_write_bytecode = True
if sys.version_info < (3, 9):
    sys.exit("The installer requires Python 3.9 or newer.")

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import stat
import tempfile
import zipfile

import sources

ROOT = Path(__file__).resolve().parent.parent
NAME = "product-ui-design"
RECEIPT = ".product-ui-design.json"
HOME = Path.home()
CONFIG = Path(os.environ.get("CODEX_HOME") or HOME / ".codex").expanduser()
TARGETS = {
    "codex": HOME / ".agents/skills",
    "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or HOME / ".claude").expanduser() / "skills",
    "antigravity": HOME / ".gemini/config/skills",
}
LEGACY = {"codex": CONFIG / "skills", "antigravity": HOME / ".gemini/antigravity/skills"}
BACKUPS = HOME / ".product-ui-design/backups"


def present(path):
    return path.exists() or path.is_symlink()


def plain(path):
    attrs = getattr(path.lstat(), "st_file_attributes", 0)
    if path.is_symlink() or attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 1024):
        raise ValueError(f"Linked path requires manual review: {path}")


def inventory(folder, installed=False):
    files = {}
    plain(folder)
    for file in sorted(folder.rglob("*")):
        plain(file)
        rel = file.relative_to(folder).as_posix()
        if file.is_dir() or (installed and rel == RECEIPT):
            continue
        if not file.is_file() or rel == RECEIPT:
            raise ValueError(f"Unexpected file: {file}")
        files[rel] = hashlib.sha256(file.read_bytes()).hexdigest()
    return files


def version(root):
    value = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", value):
        raise ValueError("Invalid VERSION")
    return value


def rule_file():
    override = CONFIG / "AGENTS.override.md"
    if override.is_file() and override.read_bytes().strip():
        return override
    return CONFIG / "AGENTS.md"


def rule_plan(previous, root, remove, requested):
    """Only manage the exact bytes inserted by this tool. Preserve user text around them."""
    managed = previous.get("rules")
    if not managed and not requested:
        return None, None
    file = rule_file()
    if managed and managed["file"] != str(file):
        raise ValueError("Active Codex instructions changed. Review the previous rules location first.")
    exists = present(file)
    if exists:
        plain(file)
    old = file.read_bytes() if exists else b""
    old.decode("utf-8")
    created = not exists
    if managed:
        created = managed["created"]
        original = managed["block"].encode("utf-8")
        if not original or old.count(original) != 1 or not original.lstrip().startswith(b"<!-- product-ui-design:begin -->"):
            raise ValueError(f"Your managed rule block changed. Review {file} before continuing.")
    elif NAME.encode() in old:
        raise ValueError(f"Existing design rules in {file}. Omit --with-rules and merge manually.")
    if remove:
        result = old.replace(original, b"", 1)
        return None, (file, old, None if created and not result else result)
    sample = (root / "examples/AGENTS.ui.md").read_text(encoding="utf-8").strip()
    if not sample.startswith("<!-- product-ui-design:begin -->") or not sample.endswith("<!-- product-ui-design:end -->"):
        raise ValueError("Invalid rules template")
    newline = "\r\n" if b"\r\n" in old else "\n"
    prefix = managed["prefix"] if managed else (newline * 2 if old else "")
    block = prefix + sample.replace("\n", newline) + newline
    result = old.replace(original, block.encode(), 1) if managed else old + block.encode()
    details = {"file": str(file), "block": block, "prefix": prefix, "created": created}
    return details, None if old == result else (file, old if exists else None, result)


def plan(agent, name, src, ver, root, command, with_rules):
    dest = TARGETS[agent] / name
    remove = command in ("remove", "uninstall")
    if agent in LEGACY and not remove:
        alt = LEGACY[agent] / name
        if present(alt) and alt.resolve() != dest.resolve():
            raise ValueError(f"Existing legacy copy: {alt}. Compare it before installing a second copy.")
    current = {}
    if present(dest):
        plain(dest)
        receipt = dest / RECEIPT
        if not receipt.is_file():
            raise ValueError(f"Unmanaged skill. No changes made to {dest}")
        plain(receipt)
        current = json.loads(receipt.read_text(encoding="utf-8"))
        if current.get("name") != name or current.get("agent") != agent:
            raise ValueError(f"Invalid receipt: {receipt}")
        if inventory(dest, installed=True) != current.get("files"):
            raise ValueError(f"Local edits detected in {dest}. Keep a copy and reconcile before updating or removing.")
    elif remove:
        print(f"{agent}: {name} is absent")
        return None
    elif command == "update":
        raise ValueError(f"Not installed: {dest}. Use install first.")
    rule_edit = details = None
    if agent == "codex" and name == NAME:
        details, rule_edit = rule_plan(current, root, remove, with_rules)
    new = None
    if not remove:
        files = inventory(src)
        if "SKILL.md" not in files:
            raise ValueError(f"No SKILL.md found for {name}")
        header = (src / "SKILL.md").read_text(encoding="utf-8-sig").split("---", 2)
        if len(header) != 3 or not re.search(r"(?m)^name:\s*['\"]?" + re.escape(name) + r"""['"]?\s*$""", header[1]):
            raise ValueError(f"Unexpected skill name in {src}")
        new = dict(name=name, agent=agent, version=ver, files=files)
        if details:
            new["rules"] = details
        if current == new and not rule_edit:
            print(f"{agent}: {name} {ver} already installed")
            return None
        if current and command == "install" and current["files"] != files:
            raise ValueError("A different version is installed. Use update or update --local.")
        if command == "update" and tuple(map(int, ver.split("."))) < tuple(map(int, current["version"].split("."))):
            raise ValueError("Refusing to downgrade this installation.")
    return dest, src, new, current, rule_edit


def write_rules(edit, backup):
    file, old, new = edit
    file.parent.mkdir(parents=True, exist_ok=True)
    if present(file):
        plain(file)
    if (file.read_bytes() if present(file) else None) != old:
        raise ValueError(f"Concurrent modification: {file}")
    if old is not None:
        shutil.copy2(file, backup / file.name)
    if new is None:
        file.unlink()
        return
    temp = tempfile.NamedTemporaryFile(dir=file.parent, delete=False)
    try:
        with temp:
            temp.write(new)
        if old is not None:
            shutil.copymode(file, temp.name)
        os.replace(temp.name, file)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def apply(change):
    dest, src, new, current, rule_edit = change
    dest.parent.mkdir(parents=True, exist_ok=True)
    backup = None
    if current or (rule_edit and rule_edit[1] is not None):
        BACKUPS.mkdir(parents=True, exist_ok=True)
        prefix = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-")
        backup = Path(tempfile.mkdtemp(dir=BACKUPS, prefix=prefix))
        print("Backup:", backup)
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix=".product-stage-") as temp:
        staged = Path(temp) / dest.name
        if new:
            shutil.copytree(src, staged)
            if inventory(staged) != new["files"]:
                raise ValueError("Staging verification failed")
            (staged / RECEIPT).write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if current:
            if inventory(dest, installed=True) != current["files"]:
                raise ValueError("Concurrent skill modification")
            dest.rename(backup / dest.name)
        elif present(dest):
            raise ValueError(f"Concurrent installation: {dest}")
        placed = False
        try:
            if new:
                staged.rename(dest)
                placed = True
            if rule_edit:
                write_rules(rule_edit, backup)
        except Exception:
            if placed:
                dest.rename(staged)
            if current:
                (backup / dest.name).rename(dest)
            raise
    print("Installed" if new else "Uninstalled", dest, new["version"] if new else "")
    if rule_edit:
        print("Updated Codex instructions:", rule_edit[0])


def doctor(agents, catalog):
    print(f"{NAME} {version(ROOT)} | Python {sys.version.split()[0]} | Pillow (optional):",
          "available" if importlib.util.find_spec("PIL") else "missing")
    for agent in agents:
        roots = [TARGETS[agent]]
        if agent in LEGACY:
            roots.append(LEGACY[agent])
        if agent == "codex":
            roots.append(CONFIG / "skills/.system")
            print("Codex instructions:", rule_file())
        if agent == "antigravity":
            roots.append(HOME / ".agents/skills")
        print(f"\n[{agent}] {roots[0]}")
        found = {}
        for folder in roots:
            if folder.is_dir():
                for entry in folder.glob("*/SKILL.md"):
                    try:
                        front = entry.read_text(encoding="utf-8-sig")[:8192].split("---", 2)
                        match = re.search(r"""(?m)^name:\s*['"]?([\w.-]+)""", front[1]) if len(front) == 3 else None
                        found.setdefault(match[1] if match else entry.parent.name, entry.parent)
                    except (OSError, UnicodeError):
                        print("Cannot read:", entry)
        for name, info in {NAME: {}, **catalog}.items():
            if name in found:
                state = "present " + str(found[name])
                receipt = found[name] / RECEIPT
                if receipt.is_file():
                    try:
                        state += " @" + json.loads(receipt.read_text(encoding="utf-8"))["version"]
                    except (ValueError, KeyError, OSError):
                        state += " (invalid receipt)"
            else:
                state = "missing" if name == NAME else ("optional: add " + name if "repo" in info else "optional: detect only")
            print(f"  {name}: {state}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["install", "update", "uninstall", "doctor", "add", "remove"])
    parser.add_argument("skill", nargs="?", help="optional skill ID, for add/remove only")
    parser.add_argument("--agent", choices=[*TARGETS, "all"], default="codex")
    parser.add_argument("--with-rules", action="store_true", help="install the optional Codex UI instructions")
    parser.add_argument("--local", action="store_true", help="update from this checkout instead of the latest release")
    args = parser.parse_args()
    cmd = args.command
    agents = list(TARGETS) if args.agent == "all" else [args.agent]
    catalog = json.loads((ROOT / "tools/catalog.json").read_text(encoding="utf-8"))
    if args.with_rules and (cmd != "install" or "codex" not in agents):
        parser.error("--with-rules requires install for codex or all")
    if args.local and cmd != "update":
        parser.error("--local is for update only")
    if cmd in ("add", "remove"):
        if args.skill not in catalog or "repo" not in catalog[args.skill]:
            parser.error("Choose an installable optional skill. See doctor.")
    elif args.skill:
        parser.error("Only add/remove take a skill ID")
    if cmd == "doctor":
        doctor(agents, catalog)
        return
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        root = sources.release(tmp) if cmd == "update" and not args.local else ROOT
        name = args.skill or NAME
        src = root / "skills" / NAME
        ver = version(root)
        if args.skill:
            info = catalog[args.skill]
            ver = info["commit"]
            if cmd == "add":
                print("Fetching", info["repo"], "at", ver, flush=True)
                src = sources.optional(info, tmp)
        plans = [plan(a, name, src, ver, root, cmd, args.with_rules) for a in agents]
        for change in plans:
            if change:
                apply(change)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        sys.exit(f"Error: {error}")
