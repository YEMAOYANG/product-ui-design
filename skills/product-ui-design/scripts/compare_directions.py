"""Flag repeated wording in local art direction records for human review."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import re
import unicodedata

from check_design_evidence import local_file, text
from compare_motion import unique

FIELDS = ("layout", "signature", "feedback")


def normalized(value):
    return " ".join(unicodedata.normalize("NFKC", text(value)).casefold().split())


def phrases(value):
    # Adjacent words in English, adjacent characters in Chinese. Preserve order.
    words = re.findall(r"[\u3400-\u9fff]|[^\W_\u3400-\u9fff]+", value)
    return set(zip(words, words[1:]))


def direction(data, index):
    art = data.get("art_direction") if isinstance(data, dict) else None
    if not isinstance(art, dict):
        raise ValueError(f"Record {index} needs an art_direction object")
    values = {field: normalized(art.get(field)) for field in FIELDS}
    values["task"] = normalized(data.get("task"))
    for field, value in values.items():
        if not value or not any(c.isalnum() for c in value):
            raise ValueError(f"Record {index} needs text for {field}")
    system = normalized(art.get("design_system"))
    if system in {"无", "未指定", "没有", "none", "null", "unspecified"} or not any(c.isalnum() for c in system):
        system = ""
    values["system"] = system
    return values


def compare(records):
    rows = [direction(data, i) for i, data in enumerate(records, 1)]
    if len(rows) < 2:
        raise ValueError("Supply at least two local design records")
    overlaps = []
    for (i, a), (j, b) in combinations(enumerate(rows, 1), 2):
        exact, similar = [], []
        for field in FIELDS:
            if a[field] == b[field]:
                exact.append(field)
                continue
            left, right = phrases(a[field]), phrases(b[field])
            common = len(left & right)
            # A short shared control label alone is too weak a clue.
            if common >= 3 and 3 * common >= 2 * max(len(left), len(right)):
                similar.append(field)
        if exact or similar:
            same = a["task"] == b["task"]
            shared = bool(a["system"] and a["system"] == b["system"])
            overlaps.append({"records": [i, j], "exact": exact, "similar": similar,
                             "same_task": same, "shared_system": shared,
                             "strict_match": len(exact) == len(FIELDS) and not same and not shared})
    return {"records": len(rows), "overlaps": overlaps,
            "scope": "Input numbers start at 1. Compare the actual screens and interactions. "
                     "Wording alone cannot establish visual similarity or originality."}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("records", nargs="+", help="Local UTF-8 JSON design records in comparison order")
    cli.add_argument("--strict", action="store_true",
                     help="Exit 1 for full text repeats across tasks without a shared design system")
    args = cli.parse_args()
    records = []
    paths = set()
    for i, name in enumerate(args.records, 1):
        try:
            path = local_file(name, Path.cwd())
            if not path or path in paths:
                cli.error(f"Record {i} must be a distinct local file")
            paths.add(path)
            records.append(json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique))
        except (OSError, ValueError, RuntimeError):
            cli.error(f"Cannot read record {i} as UTF-8 JSON with unique keys")
    try:
        result = compare(records)
    except ValueError as exc:
        cli.error(str(exc))
    print(json.dumps(result))
    return int(args.strict and any(item["strict_match"] for item in result["overlaps"]))


if __name__ == "__main__":
    raise SystemExit(main())
