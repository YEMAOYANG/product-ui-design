"""Select local guides and optionally read their full text. Never execute their commands."""
import argparse
import json
import os
from pathlib import Path
import re
import sys

SURFACES = {
    "component": ("interface-design", "baseline-ui"),
    "site": ("design-taste-frontend", "web-design-guidelines"),
    "product": ("interface-design", "baseline-ui"),
    "mobile": ("mobile-native", "adapt"),
    "flutter": ("mobile-native", "adapt"),
    "electron": ("interface-design", "harden"),
    "ios": ("apple-design", "mobile-native"),
    "android": ("mobile-native", "adapt"),
    "desktop": ("interface-design", "harden"),
    "stitch": ("enhance-prompt", "site-md"),
}
NEEDS = {
    "data": ("ui-ux-pro-max",),
    "brand": ("awesome-design-md", "design-taste-frontend"),
    "art": ("imagegen",),
    "review": ("improve-ui", "impeccable"),
    "copy": ("clarify",),
    "responsive": ("adapt",),
    "edge": ("harden",),
    "a11y": ("fixing-accessibility",),
    "seo": ("fixing-metadata",),
    "motion": ("motion-design", "animate"),
    "motion-review": ("improve-animations", "fixing-motion-performance"),
    "sequence": ("choreograph",),
    "terms": ("animation-vocabulary",),
    "ios": ("apple-design",),
    "expo": ("animate-expo",),
    "gsap": ("gsap-core",),
    "scroll": ("gsap-scrolltrigger",),
    "timeline": ("gsap-timeline",),
    "plugins": ("gsap-plugins",),
    "helpers": ("gsap-utils",),
    "react": ("gsap-react",),
    "framework": ("gsap-frameworks",),
    "perf": ("gsap-performance",),
    "web-code": ("frontend-engineering",),
    "host": ("desktop-bridge",),
    "api": ("backend-contracts",),
}
TRANSITIONS = {
    "research": (),
    "preview": (),
    "build": (),
    "review": ("improve-ui",),
}


def choose(surface, stage, needs):
    visual, review = SURFACES[surface]
    base = [review if stage == "review" else visual]
    if surface == "stitch":
        base = [review if stage == "build" else visual]
    selected = base + list(TRANSITIONS[stage])
    if surface in {"flutter", "electron", "ios", "android"}:
        if stage == "review":
            selected.append("fixing-accessibility")
    if stage != "review" and any(k in needs for k in ("sequence", "terms", "motion")):
        selected.append("motion-design")
    for gap in needs:
        selected.extend(NEEDS[gap])
    return list(dict.fromkeys(selected))


def disabled_paths(config):
    """Respect explicit Codex path switches, including on Python 3.9 and 3.10."""
    file = config / "config.toml"
    if not file.is_file():
        return set()
    raw = file.read_text(encoding="utf-8-sig")
    try:
        import tomllib
    except ImportError:
        paths = set()
        for chunk in re.split(r"(?m)^\s*\[\[skills\.config\]\].*$", raw)[1:]:
            chunk = re.split(r"(?m)^\s*\[", chunk, 1)[0]
            key = re.search(r"""(?m)^\s*path\s*=\s*(['"])(.+?)\1\s*(?:#.*)?$""", chunk)
            if key and re.search(r"(?m)^\s*enabled\s*=\s*false\s*(?:#.*)?$", chunk):
                paths.add(Path(key[2]).expanduser().resolve())
        return paths
    return {Path(item["path"]).expanduser().resolve()
            for item in tomllib.loads(raw).get("skills", {}).get("config", [])
            if "path" in item and item.get("enabled") is False}


def resolve(names, roots, disabled=()):
    result = dict.fromkeys(names)
    for root in roots:
        if not root.is_dir():
            continue
        if all(result.values()):
            break
        files = sorted(root.glob("*/SKILL.md")) + sorted(root.glob("*/GUIDE.md"))
        for file in files:
            if not any(not result[n] and (file.parent.name == n or file.parent.name.startswith(n + "-"))
                       for n in names):
                continue
            try:
                if file.resolve() in disabled:
                    continue
                with file.open(encoding="utf-8-sig") as f:
                    front = f.read(16384).split("---", 2)
                match = re.search(r"""(?m)^name:\s*['"]?([\w-]+)""", front[1]) if len(front) == 3 else None
                if match and match[1] in result and not result[match[1]]:
                    result[match[1]] = str(file)
            except (OSError, UnicodeError):
                continue
    return result


def sections(body, query=None):
    """List headings or return one matching section without adjacent guidance."""
    headings = []
    fence = None
    lines = body.splitlines()
    for i, line in enumerate(lines):
        start = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if start:
            marker = start.group(1)
            if not fence:
                fence = marker
            elif marker.startswith(fence) and line.strip() == marker:
                fence = None
            continue
        heading = None if fence else re.match(r"^(#{1,6})\s+(.+)", line)
        if heading:
            headings.append((i, len(heading[1]), heading[2].strip()))
    if query is None:
        return [lines[i] for i, _, _ in headings]
    matches = [(i, depth, title) for i, depth, title in headings if query.casefold() in title.casefold()]
    matches = [row for row in matches if row[2].casefold() == query.casefold()] or matches
    if not query.strip() or len(matches) != 1:
        raise ValueError("Choose one unambiguous heading using --outline")
    first, level, _ = matches[0]
    end = next((i for i, depth, _ in headings if i > first and depth <= level), len(lines))
    return "\n".join(lines[first:end]).rstrip()


def read_guides(paths, outline=False, section=None):
    guides = {}
    for name, location in paths.items():
        if not location:
            guides[name] = None
            continue
        file = Path(location)
        if file.stat().st_size > 512 * 1024:
            raise ValueError(f"Guide too large, review directly: {file}")
        body = file.read_text(encoding="utf-8-sig")
        guides[name] = {"path": str(file.resolve())}
        if outline:
            guides[name]["headings"] = sections(body)
        else:
            guides[name]["text"] = sections(body, section) if section is not None else body
    return guides


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("surface", choices=SURFACES)
    parser.add_argument("stage", choices=TRANSITIONS)
    parser.add_argument("needs", nargs="*", help=", ".join(NEEDS))
    parser.add_argument("--root", type=Path, action="append", help="restrict lookup to these skills directories")
    parser.add_argument("--only", help="select one known specialist by ID")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--read", action="store_true", help="include full text for selected guides")
    output.add_argument("--outline", action="store_true", help="list section titles only")
    output.add_argument("--section", help="one heading or a unique fragment, requires --only")
    args = parser.parse_args()
    for need in args.needs:
        if need not in NEEDS:
            parser.error(f"Invalid task need: {need}. See --help.")
    home = Path.home()
    config = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    here = Path(__file__).resolve().parents[2]
    skill = Path(__file__).resolve().parents[1]
    roots = args.root or [here, home / ".agents/skills", config / "skills", config / "skills/.system",
                          skill / "specialists"]
    if not args.root and (here.parent / "tools/catalog.json").is_file():
        roots.append(here.parent / "companions")
    names = choose(args.surface, args.stage, args.needs)
    if args.only is not None:
        known = {n for table in (SURFACES, NEEDS, TRANSITIONS) for group in table.values() for n in group}
        if args.only not in known:
            parser.error("Unknown specialist ID")
        names = [args.only]
    elif args.section is not None:
        parser.error("--section requires --only")
    try:
        paths = resolve(names, roots, disabled_paths(config))
        if args.read or args.outline or args.section is not None:
            paths = read_guides(paths, args.outline, args.section)
        print(json.dumps(paths, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
