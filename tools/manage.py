"""Manage personal skill copies. No elevated permissions or Python packages needed."""
import sys
sys.dont_write_bytecode = True
if sys.version_info < (3, 9):
    sys.exit("The installer requires Python 3.9 or newer.")

import argparse
import contextlib
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import secrets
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


def check_path(path):
    """Reject redirects within a user or custom configuration tree before writing."""
    for part in (path, *path.parents):
        if present(part):
            plain(part)
        if part == HOME:
            break


def runtime_cache(file):
    return file.name in (".DS_Store", "Thumbs.db") or (
        file.parent.name == "__pycache__" and file.suffix == ".pyc")


def skip_runtime_cache(folder, names):
    return [n for n in names if runtime_cache(Path(folder) / n) and (Path(folder) / n).is_file()]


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
        if runtime_cache(file):
            continue
        files[rel] = hashlib.sha256(file.read_bytes()).hexdigest()
    return files


def version(root):
    value = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", value):
        raise ValueError("Invalid VERSION")
    return value


def rule_file():
    check_path(CONFIG)
    override = CONFIG / "AGENTS.override.md"
    if present(override):
        plain(override)
        if not override.is_file():
            raise ValueError(f"Invalid Codex override path: {override}")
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
        if not file.is_file() or file.stat().st_nlink > 1:
            raise ValueError(f"Codex instructions must be a regular, unlinked file: {file}")
    old = file.read_bytes() if exists else b""
    old.decode("utf-8")
    created = not exists
    if managed:
        created = managed["created"]
        original = managed["block"].encode("utf-8")
        if (not original or old.count(original) != 1
                or not original.lstrip().startswith(b"<!-- product-ui-design:begin -->")
                or not original.rstrip().endswith(b"<!-- product-ui-design:end -->")):
            raise ValueError(f"Your managed rule block changed. Review {file} before continuing.")
        if not remove:
            # Consent to an earlier block is not consent to rewrite it on update.
            return managed, None
    elif NAME.encode() in old.lower():
        print(f"Existing personal design rules preserved: {file}")
        return None, None
    if remove:
        result = old.replace(original, b"", 1)
        return None, (file, old, None if created and not result else result)
    sample = (root / "examples/AGENTS.ui.md").read_text(encoding="utf-8").strip()
    if not sample.startswith("<!-- product-ui-design:begin -->") or not sample.endswith("<!-- product-ui-design:end -->"):
        raise ValueError("Invalid rules template")
    newline = "\r\n" if b"\r\n" in old else "\n"
    prefix = newline * 2 if old else ""
    block = prefix + sample.replace("\n", newline) + newline
    result = old + block.encode()
    details = {"file": str(file), "block": block, "prefix": prefix, "created": created}
    return details, None if old == result else (file, old if exists else None, result)


def write_rules(edit, backup):
    file, old, new = edit
    check_path(file)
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
    if old is None or new.startswith(old):
        # Enabling the prompt never replaces an existing instruction file.
        prefix = old or b""
        suffix = new[len(prefix):]
        with file.open("r+b" if old is not None else "x+b", buffering=0) as stream:
            if stream.read() != prefix or os.fstat(stream.fileno()).st_nlink != 1:
                raise ValueError(f"Concurrent modification: {file}")
            try:
                if stream.write(suffix) != len(suffix):
                    raise OSError(f"Incomplete append: {file}")
            except BaseException:
                stream.seek(0)
                if new.startswith(stream.read()):
                    stream.truncate(len(prefix))
                raise
        return
    # Windows may report a directory as writable but allow only AGENTS.md.
    # A single exclusive create avoids tempfile's lengthy retry on denial.
    path = file.parent / (".p" + secrets.token_hex(8) + ".tmp")
    try:
        temp = open(path, "xb", opener=lambda name, flags: os.open(name, flags, 0o600))
    except PermissionError:
        # Only an exact suffix can be undone safely without a sibling file.
        if not old.startswith(new):
            raise PermissionError(f"Removing a section before later edits requires write access to {file.parent}")
        with file.open("r+b", buffering=0) as stream:
            if stream.read() != old or os.fstat(stream.fileno()).st_nlink != 1:
                raise ValueError(f"Concurrent modification: {file}")
            stream.truncate(len(new))
        return
    try:
        with temp:
            temp.write(new)
        shutil.copymode(file, path)
        if file.read_bytes() != old or file.stat().st_nlink != 1:
            raise ValueError(f"Concurrent modification: {file}")
        os.replace(path, file)
    finally:
        path.unlink(missing_ok=True)


def skill_name(directory):
    file = directory / "SKILL.md"
    if not file.is_file():
        return None
    plain(file)
    with file.open(encoding="utf-8-sig") as stream:
        text = stream.read(32768)
    header = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not header or len(re.findall(r"(?m)^name:", header[1])) != 1:
        return None
    match = re.search(r"""(?m)^name:[ \t]*(['"]?)([A-Za-z0-9_.-]+)\1[ \t]*(?:#.*)?$""", header[1])
    return match[2] if match else None


def disabled_codex_paths():
    """Prefer the already enabled copy without editing the user's host settings."""
    config = CONFIG / "config.toml"
    if not config.is_file():
        return set()
    text = config.read_text(encoding="utf-8-sig")
    try:
        import tomllib
    except ImportError:  # Standard Codex path entries on Python 3.9 and 3.10
        result = set()
        for section in re.split(r"(?m)^\s*\[\[skills\.config\]\]\s*$", text)[1:]:
            section = re.split(r"(?m)^\s*\[", section, 1)[0]
            match = re.search(r"""(?m)^\s*path\s*=\s*(['"])(.+?)\1\s*$""", section)
            if match and re.search(r"(?m)^\s*enabled\s*=\s*false\s*$", section):
                result.add(Path(match[2]).expanduser())
        return result
    return {Path(row["path"]).expanduser() for row in tomllib.loads(text).get("skills", {}).get("config", [])
            if row.get("enabled") is False and "path" in row}


def locations(agent, name, managed_only=False):
    """Never add a second copy when a recognized legacy or versioned folder exists."""
    hits = []
    for parent in dict.fromkeys([TARGETS[agent], LEGACY.get(agent, TARGETS[agent])]):
        check_path(parent)
        if not parent.is_dir():
            continue
        for folder in (parent / name, *sorted(parent.glob(name + "-[0-9]*"))):
            if not present(folder):
                continue
            if folder.name != name and not re.fullmatch(re.escape(name) + r"-\d+(?:\.\d+)*(?:[-+][\w.-]+)?", folder.name):
                continue
            if managed_only and not present(folder / RECEIPT):
                continue
            plain(folder)
            if not managed_only and skill_name(folder) != name and not (
                    not present(folder / "SKILL.md") and read_receipt(folder, name, agent)):
                if folder.name == name:
                    raise ValueError(f"Different or invalid skill at {folder}. No overwrite.")
                continue
            if not any(folder.samefile(other) for other in hits):
                hits.append(folder)
        # A host may discover the same frontmatter name in a differently named folder.
        # Never adopt such an alias as an update or uninstall target.
        if not managed_only:
            for entry in parent.glob("*/SKILL.md"):
                other = entry.parent
                if other in hits or other.name == name:
                    continue
                try:
                    alias = skill_name(other)
                except (OSError, ValueError):
                    continue
                if alias == name:
                    raise ValueError(f"Conflicting skill name in {other}. No changes made.")
    disabled = disabled_codex_paths() if agent == "codex" and len(hits) > 1 else set()
    hits.sort(key=lambda p: (p / "SKILL.md" in disabled, not (p / RECEIPT).is_file(), p.name != name))
    return hits if hits or managed_only else [TARGETS[agent] / name]


def signature(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def read_receipt(folder, name, agent):
    record = folder / RECEIPT
    if not present(record):
        return {}
    plain(record)
    data = json.loads(record.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("name") != name:
        raise ValueError(f"Receipt does not match {folder}")
    if data.get("agent") == "portable":
        if name != NAME or set(data) != {"name", "agent", "version", "files", "guides"}:
            raise ValueError(f"Invalid portable receipt in {folder}")
    elif data.get("agent") != agent:
        raise ValueError(f"Receipt does not match {folder}")
    if not isinstance(data.get("files"), dict) or not isinstance(data.get("version"), str):
        raise ValueError(f"Invalid receipt in {folder}")
    legacy = data.get("companions", [])
    if not isinstance(legacy, list) or not all(isinstance(item, str) for item in legacy):
        raise ValueError(f"Invalid companion list in {folder}")
    if name == NAME and not re.fullmatch(r"\d+\.\d+\.\d+", data["version"]):
        raise ValueError(f"Invalid installed version in {folder}")
    if "rules" in data:
        rule = data["rules"]
        if (name != NAME or agent != "codex" or not isinstance(rule, dict)
                or not isinstance(rule.get("block"), str) or not isinstance(rule.get("file"), str)
                or not isinstance(rule.get("created"), bool)):
            raise ValueError(f"Invalid rule receipt in {folder}")
    return data


def validate_name(name):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"Invalid skill name: {name}")


def bundle(root):
    catalog = json.loads((root / "tools/catalog.json").read_text(encoding="utf-8"))
    for name, info in catalog.items():
        validate_name(name)
        if name == NAME:
            raise ValueError("Core cannot also be a companion")
        if "guide" not in info:
            continue
        source = root / "companions" / name
        files = inventory(source)
        if (skill_name(source) != name or "LICENSE" not in files
                or not re.fullmatch(r"[0-9a-f]{40}", info.get("commit", ""))
                or signature(files) != info["guide"]):
            raise ValueError(f"Invalid bundled skill: {name}")
    return catalog


def core_files(root, guides):
    """Plan a single discoverable skill without writing anything during --dry-run."""
    files = inventory(root / "skills" / NAME)
    if any(path.split("/")[0].casefold() == "specialists" for path in files):
        raise ValueError("The specialists directory is reserved for the installer")
    for name, expected in guides.items():
        source = inventory(root / "companions" / name)
        if signature(source) != expected:
            raise ValueError(f"Guide changed during install: {name}")
        for path, digest in source.items():
            relative = Path(path)
            if relative.name.casefold() == "guide.md":
                raise ValueError(f"Reserved guide filename in {name}: {path}")
            if relative.name.casefold() == "skill.md":
                relative = relative.with_name("GUIDE.md")
            files[f"specialists/{name}/{relative.as_posix()}"] = digest
    return files


def stage_guides(root, staged, names):
    """Keep all assets and licenses. Never register nested skill entry points."""
    for name in names:
        guide = staged / "specialists" / name
        shutil.copytree(root / "companions" / name, guide, ignore=skip_runtime_cache)
        for file in list(guide.rglob("*")):
            if file.is_file() and file.name.casefold() == "skill.md":
                file.rename(file.with_name("GUIDE.md"))


def prior_path(original, dest):
    # Only restore a backup belonging to the same host folder from our own backup tree.
    key = original["key"]
    if not re.fullmatch(r"\d{8}T\d{6}Z-[a-f0-9]{12}/\d+", key):
        raise ValueError("Invalid backup key")
    location = BACKUPS / key
    location.resolve().relative_to(BACKUPS.resolve())
    if not location.is_dir():
        raise ValueError(f"Original backup missing for {dest}. Restore {location} before continuing.")
    if original["dest"] != str(dest) or signature(inventory(location, True)) != original["digest"]:
        raise ValueError(f"Original backup changed: {location}. Check it before uninstalling.")
    return location


def plan(agent, dest, name, src, ver, root, command, with_rules, guides, key):
    remove = command in ("uninstall", "remove")
    exists = present(dest)
    current = read_receipt(dest, name, agent)
    if not current:
        if exists:
            raise ValueError(f"Unmanaged skill at {dest}. Preserved, no takeover or archive.")
        if remove:
            return None
        if command not in ("install", "add"):
            raise ValueError(f"No managed {name} at {dest}. Install it first.")
    before = inventory(dest, True) if exists else None
    if current and before != current["files"]:
        raise ValueError(f"Local edits in {dest}. Save or reconcile them before continuing.")
    if exists and ((dest / ".git").exists() or dest.resolve() == src.resolve()):
        raise ValueError(f"Refusing to replace a source checkout: {dest}")

    original = current.get("original")
    rules = edit = new = None
    if agent == "codex" and name == NAME:
        rules, edit = rule_plan(current, root, remove or command == "disable-rules", with_rules)
    if remove:
        src = prior_path(original, dest) if original else None
        files = inventory(src) if src else None
        action = "restore" if src else "remove"
    else:
        if skill_name(src) != name:
            raise ValueError(f"Skill name mismatch at {src}")
        files = core_files(root, guides) if name == NAME else inventory(src)
        new = dict(name=name, agent=agent, version=ver, files=files)
        if name == NAME:
            new["guides"] = guides
        else:
            new["standalone"] = True
        if rules:
            new["rules"] = rules
        if original:
            new["original"] = original
        if current:
            installed = current["version"]
            if name == NAME and tuple(map(int, installed.split("."))) > tuple(map(int, ver.split("."))):
                raise ValueError(f"Refusing to downgrade {dest} from {installed} to {ver}")
            if installed == ver and before != files:
                raise ValueError(f"Different build of {ver} at {dest}. Existing files preserved.")
            if command not in ("update", "migrate"):
                if installed != ver:
                    raise ValueError(f"Already installed at {dest} ({installed}). Use a manual update.")
                expected = dict(new, agent=current["agent"])
                if current.get("rules"):
                    expected["rules"] = current["rules"]
                else:
                    expected.pop("rules", None)
                if current != expected:
                    raise ValueError(f"Different build or receipt at {dest}. Existing files preserved.")
                if not edit:
                    print(f"Already installed {dest} ({installed}). No writes.")
                    return None
            if current == new and not edit:
                print(f"Already up to date: {dest} ({installed}).")
                return None
        action = "update managed" if exists else "install"
    receipt_only = bool(new and before == files and (edit or current.get("agent") == "portable"))
    if receipt_only:
        action = "own receipt only"
    print(f"{action:17} {dest}")
    if edit:
        file, old, result = edit
        if result is not None and result.startswith(old or b"") and rules:
            operation = "create" if old is None else "append only to"
            print(f"Codex: {operation} {file} (existing text stays intact).")
            print("Enhanced triggering helps Codex select this skill for UI tasks. Text to append:")
            # stdout performs its own newline translation on Windows.
            print("\n".join(rules["block"].strip().splitlines()))
        else:
            print(f"Codex: remove only our managed block from {file}.")
    return dict(dest=dest, src=src, files=files, before=before, current=current, receipt_only=receipt_only,
                new=new, edit=edit, key=key, agent=agent, name=name)


@contextlib.contextmanager
def staging_directory(parent):
    """Keep renames local, with no extra path length for a staged core skill."""
    if os.name != "nt":
        with tempfile.TemporaryDirectory(dir=parent, prefix=".product-stage-") as temp:
            yield Path(temp)
        return
    # Windows Python uses a private ACL for mkdtemp (mode 0700). It can lock
    # the creating restricted token out. Inherit the checked skills folder's
    # ACL just as a regular installation does. Never reuse a preexisting path.
    temp = parent / (".p" + secrets.token_hex(6))
    temp.mkdir()
    try:
        yield temp
    finally:
        check_path(temp)
        shutil.rmtree(temp)


def apply_all(plans):
    """Stage all copies, then replace them as one rollback group on the same volume."""
    if not plans:
        print("No changes needed.")
        return
    targets = [c["dest"].resolve() for c in plans]
    if len(set(targets)) != len(targets):
        raise ValueError("Two targets resolve to the same folder")
    backups = BACKUPS / plans[0]["key"].split("/")[0]
    edits = [c["edit"] for c in plans if c["edit"]]
    if len(edits) > 1:
        raise ValueError("Multiple copies tried to manage the same instruction file")
    history = []
    with contextlib.ExitStack() as stack:
        for c in plans:
            dest = c["dest"]
            check_path(dest)
            dest.parent.mkdir(parents=True, exist_ok=True)
            temp = stack.enter_context(staging_directory(dest.parent))
            staged = c["staged"] = temp / "s"
            if c["receipt_only"]:
                staged.write_text(json.dumps(c["new"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            elif c["src"]:
                shutil.copytree(c["src"], staged, ignore=skip_runtime_cache if c["new"] else None)
                if c["new"] and c["name"] == NAME:
                    stage_guides(c["src"].parents[1], staged, c["new"]["guides"])
                if inventory(staged) != c["files"]:
                    raise ValueError(f"Copy verification failed: {dest}")
                if c["new"]:
                    (staged / RECEIPT).write_text(json.dumps(c["new"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        existing = [c for c in plans if c["before"] is not None]
        if existing or (edits and edits[0][1] is not None):
            backups.mkdir(parents=True, exist_ok=False)
            mapping = {c["key"].split("/")[-1]: str(c["dest"]) for c in existing}
            (backups / "paths.json").write_text(json.dumps(mapping, indent=2), encoding="utf-8")
            print("Backup:", backups)
        try:
            for c in plans:
                dest = c["dest"]
                check_path(dest)
                saved = BACKUPS / c["key"]
                if c["before"] is not None:
                    if (inventory(dest, True) != c["before"]
                            or read_receipt(dest, c["name"], c["agent"]) != c["current"]):
                        raise ValueError(f"Concurrent skill modification: {dest}")
                    if c["receipt_only"]:
                        saved.mkdir()
                        dest, saved = dest / RECEIPT, saved / RECEIPT
                    dest.rename(saved)
                elif present(dest):
                    raise ValueError(f"Concurrent installation: {dest}")
                history.append(c)
                if c["src"]:
                    c["staged"].rename(dest)
            if edits:
                write_rules(edits[0], backups)
        except BaseException:
            for c in reversed(history):
                dest, saved = c["dest"], BACKUPS / c["key"]
                if c["receipt_only"]:
                    dest, saved = dest / RECEIPT, saved / RECEIPT
                if c["src"] and not present(c["staged"]) and present(dest):
                    dest.rename(c["staged"])
                if c["before"] is not None:
                    saved.rename(dest)
            raise
    if edits:
        print("Updated Codex instructions:", edits[0][0])
    print(f"Completed {len(plans)} skill change{'s' if len(plans) != 1 else ''}.")


def guide_map(catalog):
    guides = {n: item["guide"] for n, item in catalog.items() if "guide" in item}
    if not guides:
        raise ValueError("Missing internal guide catalog")
    return guides


def suite(agents, command, root, with_rules=False, one=None, dry_run=False):
    import uuid
    catalog = bundle(root)
    ver = version(root)
    guides = guide_map(catalog)
    if one and one not in guides:
        raise ValueError("Choose a bundled skill ID. See doctor.")
    run = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid.uuid4().hex[:12]
    plans = []
    for agent in agents:
        name = one or NAME
        source = root / ("companions" if one else "skills") / name
        pin = catalog[one]["commit"] if one else ver
        targets = locations(agent, name)
        if len(targets) > 1:
            raise ValueError(f"Multiple copies of {name}. Nothing archived. Review: " + ", ".join(map(str, targets)))
        dest = targets[0]
        current = read_receipt(dest, name, agent)
        legacy = current.get("companions", []) if not one else []
        is_v2 = bool(not one and current and current["version"].startswith("2."))
        if command == "migrate":
            if not is_v2 or not legacy:
                raise ValueError(f"Migration requires a managed v2 suite at {dest}.")
        elif is_v2 or legacy:
            raise ValueError(f"Legacy suite preserved at {dest}. Review migrate --dry-run first.")
        elif current and not one and not current["version"].startswith("3.") and command == "update":
            raise ValueError(f"Unsupported installation at {dest}. No changes made.")
        change = plan(agent, dest, name, source, pin, root, command,
                      with_rules, guides, f"{run}/{len(plans)}")
        if change:
            plans.append(change)
        # Only explicit migration can retire v2 companions. Require both receipts.
        for old in sorted(legacy):
            validate_name(old)
            if old not in guides:
                raise ValueError(f"Unknown legacy companion {old}. Review before migration.")
            copies = locations(agent, old, managed_only=True)
            if len(copies) > 1:
                raise ValueError(f"Duplicate managed copies of {old}. Review before migration.")
            for dest in copies:
                receipt = read_receipt(dest, old, agent)
                if not receipt or receipt.get("standalone"):
                    continue
                change = plan(agent, dest, old, root / "companions" / old, None, root,
                              "remove", False, guides, f"{run}/{len(plans)}")
                if change:
                    plans.append(change)
    if not any(c["edit"] for c in plans):
        print("Global instructions: unchanged. No configuration edits.")
    if any(c["before"] is not None or (c["edit"] and c["edit"][1] is not None) for c in plans):
        check_path(BACKUPS)
        if dry_run:
            print("Backup if applied:", BACKUPS / run)
    if dry_run:
        print(f"Preview only. Planned skill changes: {len(plans)}. No files written to skill or rule directories.")
        return set()
    apply_all(plans)
    return {c["agent"] for c in plans if c["name"] == NAME and c["before"] is None}


def verify(agents, root, with_rules=False):
    """Verify the sole entry point and every internal guide, including assets."""
    guides = guide_map(bundle(root))
    release = version(root)
    expected = core_files(root, guides)
    problems = []
    receipts = {}
    for agent in agents:
        passed = 0
        try:
            targets = locations(agent, NAME)
            dest = targets[0]
            if len(targets) > 1:
                raise ValueError(f"duplicate copies: {targets}")
            if not (dest / "SKILL.md").is_file():
                raise ValueError(f"missing SKILL.md in {dest}")
            current = read_receipt(dest, NAME, agent)
            if current.get("version") != release:
                raise ValueError(f"missing receipt or different version in {dest}")
            if current.get("guides") != guides:
                raise ValueError("internal guide list differs from package")
            actual = inventory(dest, True)
            recorded = current["files"]
            changed = sorted(path for path in set(expected) | set(actual) | set(recorded)
                             if expected.get(path) != actual.get(path) or recorded.get(path) != expected.get(path))
            affected = {p.split("/")[1] for p in changed if p.startswith("specialists/")}
            passed = len(guides) - len(affected.intersection(guides))
            if changed:
                raise ValueError(f"files or receipt differ from package in {dest}: " + ", ".join(changed[:10]))
            if agent == "codex":
                details, edit = rule_plan(current, root, False, with_rules)
                if edit or details != current.get("rules"):
                    raise ValueError(f"Codex rule block missing or out of date in {rule_file()}")
                if dest / "SKILL.md" in disabled_codex_paths():
                    raise ValueError(f"disabled in Codex at {dest}")
            print(f"[{agent}] {NAME} {release} at {dest}")
            receipts[agent] = current
            valid = 1
        except (ValueError, OSError, KeyError) as exc:
            problems.append(f"[{agent}] {NAME}: {exc}")
            valid = 0
        print(f"[{agent}] Verified {valid}/1 skill and {passed}/{len(guides)} internal guides on disk.")
    if problems:
        raise ValueError("Verification failed. No changes made by the check.\n" + "\n".join(problems))
    return receipts


def codex_follow_up(root, receipt, fresh, suppressed):
    """Offer once after verified first installation. Never prompt on stdin or write here."""
    if suppressed:
        return
    if receipt.get("rules"):
        print("[codex] enhanced-trigger=enabled (verified existing guidance)")
        return
    if not fresh:
        return
    try:
        # Reuse the actual opt-in plan so the displayed path and text match it.
        rules, edit = rule_plan(receipt, root, remove=False, requested=True)
    except (OSError, ValueError):
        print("[codex] enhanced-trigger=unknown (could not check guidance safely, skipped)")
        return
    if not edit:
        print("[codex] enhanced-trigger=personal (existing reference preserved, intent unknown)")
        return
    file, old, _ = edit
    print("[codex] enhanced-trigger=ask")
    print("安装已核验。推荐开启增强自动触发，尤其适合装了多个设计或动效技能的用户。")
    print(f"这条用户级引导跨项目生效。用自然语言说「重新设计首页」或「给按钮加回弹」时，Codex 更容易优先选用 {NAME}。")
    print("Installation verified. We recommend enabling enhanced automatic selection, "
          "especially if you have several design or motion skills.")
    print(f"This guidance helps Codex prioritize {NAME} across projects for natural language requests "
          "like “redesign the homepage” or “make the button bounce.”")
    print()
    print("开启时先备份已有文件，仅在末尾追加以下托管段，完整保留原文和顺序。文件不存在时才新建。")
    print("The manager backs up the existing file and appends only the section below, "
          "keeping all original text in order. It creates a file only if missing.")
    action = "新建 / Create" if old is None else "末尾追加 / Append only to"
    print(f"{action} → {file}")
    print("\n".join(rules["block"].strip().splitlines()))
    print()
    print("关闭时只移除本工具添加且未改动的托管段，保留个人规则和技能。")
    print("Disabling removes only this tool's unchanged section and keeps your instructions and the skill.")
    print("仅在用户明确同意且路径、操作和原文与预览一致时写入。拒绝或未答复就保持现状。")
    print("Write only with explicit consent and a matching preview of the path, operation and text. "
          "A refusal or no reply means no change.")
    print("代装 AI 请用用户的语言在安装回执中推荐开启，展示上述预览，并在末尾直接问一次。")
    print("The installing agent should recommend this option in the user's language, "
          "show the preview and ask once at the end of the installation reply.")
    print("Enable enhanced automatic selection for UI tasks? Choose Enable (recommended) or Not now.")
    print("是否开启增强自动触发？可选「开启（推荐）」或「暂不开启」。")


def doctor(agents, catalog):
    print(f"{NAME} {version(ROOT)} | Python {sys.version.split()[0]} | Pillow (optional):",
          "available" if importlib.util.find_spec("PIL") else "missing")
    for agent in agents:
        roots = [TARGETS[agent]]
        disabled = disabled_codex_paths() if agent == "codex" else set()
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
                        key = match[1] if match else entry.parent.name
                        if key not in found or found[key] / "SKILL.md" in disabled:
                            found[key] = entry.parent
                    except (OSError, UnicodeError):
                        print("Cannot read:", entry)
        for name, info in {NAME: {}, **catalog}.items():
            if name in found:
                state = "present " + str(found[name])
                if found[name] / "SKILL.md" in disabled:
                    state += " (disabled in Codex)"
                receipt = found[name] / RECEIPT
                if receipt.is_file():
                    try:
                        state += " @" + json.loads(receipt.read_text(encoding="utf-8"))["version"]
                    except (ValueError, KeyError, OSError):
                        state += " (invalid receipt)"
            else:
                state = "missing" if name == NAME else "external: detect only"
            if "guide" in info:
                available = NAME in found and (found[NAME] / "specialists" / name / "GUIDE.md").is_file()
                guide = "internal guide" if available else "missing internal guide"
                state = guide + (f"; standalone {state}" if name in found else "")
            print(f"  {name}: {state}")


def main():
    if sys.platform == "win32" and not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("command", choices=["install", "update", "migrate", "disable-rules", "uninstall", "doctor", "verify", "add", "remove"])
    parser.add_argument("skill", nargs="?", help="optional skill ID, for add/remove only")
    parser.add_argument("--agent", choices=[*TARGETS, "all"], default="codex")
    parser.add_argument("--with-rules", action="store_true", help="opt into appending a short Codex UI prompt (or verify it). Preserves existing text")
    parser.add_argument("--no-trigger-prompt", action="store_true", help="skip the optional Codex offer during installation")
    parser.add_argument("--release-tag", help="check the supplied release tag against the local installer package (offline)")
    parser.add_argument("--verify", action="store_true", help="check installed files after install or update")
    parser.add_argument("--local", action="store_true", help="update from this checkout instead of the latest release")
    parser.add_argument("--dry-run", action="store_true", help="preview changes without writing skills or rules")
    args = parser.parse_args()
    cmd = args.command
    agents = list(TARGETS) if args.agent == "all" else [args.agent]
    if args.no_trigger_prompt and (cmd != "install" or args.with_rules):
        parser.error("--no-trigger-prompt requires install without --with-rules")
    if args.release_tag is not None and cmd != "install":
        parser.error("--release-tag is for install only")
    if cmd == "install":
        tag = "v" + version(ROOT)
        if args.release_tag is not None and args.release_tag != tag:
            parser.error(f"Release tag mismatch. Package VERSION is {tag}. Check the official release and its INSTALL.md before installing.")
        print(f"Installer {tag} | 1 skill with internal guides | {sources.ORIGIN}")
        if args.dry_run:
            print("Cached instructions to register 31 skills or edit global rules by default are obsolete.")
            print(f"Package instructions: https://github.com/{sources.ORIGIN}/blob/{tag}/INSTALL.md")
            if "codex" in agents and not args.with_rules and not args.no_trigger_prompt:
                print("Use the package defaults. Enhanced triggering requires separate permission.")
    catalog = json.loads((ROOT / "tools/catalog.json").read_text(encoding="utf-8"))
    if args.with_rules and (cmd not in ("install", "verify") or "codex" not in agents):
        parser.error("--with-rules requires install or verify for codex or all")
    if cmd == "disable-rules" and args.agent != "codex":
        parser.error("disable-rules is for Codex only")
    if args.verify and (cmd not in ("install", "update", "migrate", "disable-rules") or args.dry_run):
        parser.error("--verify requires install, update, migrate or disable-rules without --dry-run")
    if args.local and cmd != "update":
        parser.error("--local is for update only")
    if cmd in ("add", "remove"):
        if args.skill not in catalog or "guide" not in catalog[args.skill]:
            parser.error("Choose an installable optional skill. See doctor.")
    elif args.skill:
        parser.error("Only add/remove take a skill ID")
    if cmd == "doctor":
        doctor(agents, bundle(ROOT))
        return
    if cmd == "verify":
        verify(agents, ROOT, args.with_rules)
        return

    def run(root):
        created = suite(agents, cmd, root, args.with_rules, args.skill, args.dry_run)
        if args.verify or (cmd == "install" and "codex" in created):
            receipts = verify(agents, root, args.with_rules)
            if cmd == "install" and "codex" in receipts:
                codex_follow_up(root, receipts["codex"], "codex" in created, args.no_trigger_prompt)

    if cmd == "update" and not args.local:
        with tempfile.TemporaryDirectory() as temp:
            run(sources.release(Path(temp)))
    else:
        run(ROOT)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        sys.exit(f"Error: {error}")
