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
    "research": ("ui-ux-pro-max", "motion-design"),
    "preview": ("motion-design",),
    "build": (),
    "review": ("improve-ui", "improve-animations"),
}


def choose(surface, stage, needs):
    visual, review = SURFACES[surface]
    base = [review if stage == "review" else visual]
    if surface == "stitch":
        base = [review if stage == "build" else visual]
    selected = base + list(TRANSITIONS[stage])
    if surface in {"flutter", "electron", "ios", "android"}:
        if stage == "build":
            selected.append("motion-design")
        if stage == "review":
            selected.append("fixing-accessibility")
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
        for file in sorted(root.glob("*/SKILL.md")):
            if not any(file.parent.name == n or file.parent.name.startswith(n + "-") for n in names):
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


def read_guides(paths):
    guides = {}
    for name, location in paths.items():
        if not location:
            guides[name] = None
            continue
        file = Path(location)
        if file.stat().st_size > 512 * 1024:
            raise ValueError(f"Guide too large, review directly: {file}")
        guides[name] = {"path": str(file.resolve()), "text": file.read_text(encoding="utf-8-sig")}
    return guides


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("surface", choices=SURFACES)
    parser.add_argument("stage", choices=TRANSITIONS)
    parser.add_argument("needs", nargs="*", help=", ".join(NEEDS))
    parser.add_argument("--root", type=Path, action="append", help="restrict lookup to these skills directories")
    parser.add_argument("--read", action="store_true", help="include selected SKILL.md text for task-specific use")
    args = parser.parse_args()
    for need in args.needs:
        if need not in NEEDS:
            parser.error(f"Invalid task need: {need}. See --help.")
    home = Path.home()
    config = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    here = Path(__file__).resolve().parents[2]
    roots = args.root or [here, home / ".agents/skills", config / "skills", config / "skills/.system"]
    names = choose(args.surface, args.stage, args.needs)
    try:
        paths = resolve(names, roots, disabled_paths(config))
        print(json.dumps(read_guides(paths) if args.read else paths, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
