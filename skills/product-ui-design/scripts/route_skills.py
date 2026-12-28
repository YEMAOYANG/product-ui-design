"""Recommend task-specific instructions. Read-only. Does not grant permission or run skills."""
import argparse
import json
import os
from pathlib import Path
import re

SURFACES = {
    "site": ("design-taste-frontend", "web-design-guidelines"),
    "product": ("interface-design", "baseline-ui"),
    "mobile": ("mobile-native", "adapt"),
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
    "research": ("ui-ux-pro-max",),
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
    for gap in needs:
        selected.extend(NEEDS[gap])
    return list(dict.fromkeys(selected))


def resolve(names, roots):
    result = dict.fromkeys(names)
    for root in roots:
        if not root.is_dir():
            continue
        for file in sorted(root.glob("*/SKILL.md")):
            if not any(file.parent.name == n or file.parent.name.startswith(n + "-") for n in names):
                continue
            try:
                with file.open(encoding="utf-8-sig") as f:
                    front = f.read(16384).split("---", 2)
                match = re.search(r"""(?m)^name:\s*['"]?([\w-]+)""", front[1]) if len(front) == 3 else None
                if match and match[1] in result and not result[match[1]]:
                    result[match[1]] = str(file)
            except (OSError, UnicodeError):
                continue
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("surface", choices=SURFACES)
    parser.add_argument("stage", choices=TRANSITIONS)
    parser.add_argument("needs", nargs="*", help=", ".join(NEEDS))
    parser.add_argument("--root", type=Path, action="append", help="restrict lookup to these skills directories")
    args = parser.parse_args()
    for need in args.needs:
        if need not in NEEDS:
            parser.error(f"Invalid task need: {need}. See --help.")
    home = Path.home()
    config = Path(os.environ.get("CODEX_HOME", home / ".codex"))
    here = Path(__file__).resolve().parents[2]
    roots = args.root or [here, home / ".agents/skills", config / "skills", config / "skills/.system"]
    names = choose(args.surface, args.stage, args.needs)
    print(json.dumps(resolve(names, roots), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
