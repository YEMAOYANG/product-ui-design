"""Recall scoped design preferences locally. Preview all changes unless --apply is given."""
import argparse
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

TITLE = "# Product UI Design · TASTE"
SCOPE = r"[a-z][a-z0-9-]{0,47}"
ENTRY = re.compile(rf"## ({SCOPE}) / ({SCOPE}) · (prefer|avoid)\n- ([^\n]+)\n- Why · ([^\n]+)")


def name(value):
    if not re.fullmatch(SCOPE, value):
        raise ValueError("Use a short lowercase key such as list-return")
    return value


def phrase(value):
    if not value.strip() or not value.isprintable() or len(value) > 320:
        raise ValueError("Provide a brief single line of plain text (1–320 characters)")
    return value.strip()


def read(path):
    for item in (path.parent, path):
        if item.is_symlink() or (item.exists() and
                getattr(item.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError("Linked taste paths require manual review")
    if not path.exists():
        return None, {}
    if not path.is_file() or path.stat().st_size > 256 * 1024:
        raise ValueError("Expected a small local TASTE.md")
    raw = path.read_bytes()
    blocks = raw.decode("utf-8-sig").replace("\r\n", "\n").rstrip("\n").split("\n\n")
    if blocks[0] != TITLE:
        raise ValueError("Unrecognized TASTE.md. Preserve personal notes and review manually.")
    items = {}
    for block in blocks[1:]:
        match = ENTRY.fullmatch(block)
        if not match:
            raise ValueError("Unexpected TASTE.md entry. Review manually.")
        scope, key, choice, note, reason = match.groups()
        if (scope, key) in items:
            raise ValueError("Duplicate preference. Resolve manually.")
        items[scope, key] = dict(scope=scope, key=key, choice=choice,
                                 note=phrase(note), reason=phrase(reason))
    return raw, items


def save(path, before, entries):
    blocks = [TITLE] + ["## {scope} / {key} · {choice}\n- {note}\n- Why · {reason}".format(**item)
                        for item in entries]
    payload = ("\n\n".join(blocks) + "\n").encode("utf-8")
    if len(payload) > 256 * 1024:
        raise ValueError("Review or shorten your preferences first")
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        staged = Path(tmp.name)
    try:
        staged.write_bytes(payload)
        if read(path)[0] != before:
            raise ValueError("Preferences changed during edit. Read again.")
        os.replace(staged, path)
    finally:
        staged.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    show = commands.add_parser("show", help="filter by context, always include general notes")
    show.add_argument("--scope", type=name, action="append")
    for action in ("prefer", "avoid", "forget"):
        cmd = commands.add_parser(action)
        cmd.add_argument("key", type=name)
        cmd.add_argument("--scope", type=name, required=True)
        if action != "forget":
            cmd.add_argument("note", type=phrase)
            cmd.add_argument("--why", type=phrase, required=True)
        cmd.add_argument("--apply", action="store_true", help="write only with explicit permission")
    args = parser.parse_args()
    path = Path.home() / ".product-ui-design" / "TASTE.md"
    raw, items = read(path)
    if args.action == "show":
        return {"preferences": [v for (s, k), v in items.items()
                                if not args.scope or s == "general" or s in args.scope]}
    index = args.scope, args.key
    old = items.pop(index, None)
    if args.action != "forget":
        items[index] = dict(scope=args.scope, key=args.key, choice=args.action,
                            note=args.note, reason=args.why)
    new = items.get(index)
    write = args.apply and old != new
    if write:
        save(path, raw, items.values())
    return {"before": old, "after": new, "written": write}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(main(), ensure_ascii=False))
    except (OSError, ValueError) as exc:
        sys.exit("Taste error: " + str(exc))
