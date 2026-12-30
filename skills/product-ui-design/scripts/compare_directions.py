"""Flag repeated wording in local art directions and optional review.flow states."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import re
import unicodedata

from check_design_evidence import FLOW_ROLES, local_file, text
from compare_motion import unique

FIELDS = ("layout", "signature", "feedback")
STATE_FIELDS = ("layout", "focus", "motion")


def normalized(value):
    return " ".join(unicodedata.normalize("NFKC", text(value)).casefold().split())


def phrases(value):
    # Adjacent words in English, adjacent characters in Chinese. Preserve order.
    words = re.findall(r"[\u3400-\u9fff]|[^\W_\u3400-\u9fff]+", value)
    return set(zip(words, words[1:]))


def matches(a, b, fields):
    exact, similar = [], []
    for field in fields:
        if a[field] == b[field]:
            exact.append(field)
            continue
        left, right = phrases(a[field]), phrases(b[field])
        common = len(left & right)
        # A short shared control label alone is too weak a clue.
        if common >= 3 and 3 * common >= 2 * max(len(left), len(right)):
            similar.append(field)
    return exact, similar


def states(data, index):
    review = data.get("review", {})
    if not isinstance(review, dict):
        raise ValueError(f"Record {index} needs a review object")
    if "flow" not in review:
        return []
    flow = review["flow"]
    if not isinstance(flow, list) or not flow:
        raise ValueError(f"Record {index} needs a non-empty review.flow array")
    result = []
    for pos, state in enumerate(flow, 1):
        if not isinstance(state, dict) or state.get("role") not in FLOW_ROLES:
            raise ValueError(f"Record {index} state {pos} needs a valid role")
        values = {field: normalized(state.get(field)) for field in STATE_FIELDS}
        for field, value in values.items():
            if not text(value) or not any(c.isalnum() for c in value):
                raise ValueError(f"Record {index} state {pos} needs text for {field}")
        result.append((index, pos, {"role": state["role"], **values}))
    return result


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
    values["states"] = states(data, index)
    return values


def compare_states(flow, rows):
    warnings = []
    # Compare by position as well as role. A generic finish can echo an earlier
    # error even within a single product, or appear at a different step elsewhere.
    for (i, p, a), (j, q, b) in combinations(flow, 2):
        exact, similar = matches(a, b, STATE_FIELDS)
        if len(exact) + len(similar) < 2:
            continue
        left, right = rows[i - 1], rows[j - 1]
        warnings.append({
            "records": [i, j], "states": [p, q], "roles": [a["role"], b["role"]],
            "exact": exact, "similar": similar,
            "same_task": left["task"] == right["task"],
            "shared_system": bool(left["system"] and left["system"] == right["system"]),
            "reason": "within_record" if i == j else "across_records",
        })
    return warnings


def compare(records):
    rows = [direction(data, i) for i, data in enumerate(records, 1)]
    flow = [state for row in rows for state in row["states"]]
    if len(rows) < 2 and len(flow) < 2:
        raise ValueError("Supply two design records or one with at least two review.flow states")
    overlaps = []
    for (i, a), (j, b) in combinations(enumerate(rows, 1), 2):
        exact, similar = matches(a, b, FIELDS)
        if exact or similar:
            same = a["task"] == b["task"]
            shared = bool(a["system"] and a["system"] == b["system"])
            overlaps.append({"records": [i, j], "exact": exact, "similar": similar,
                             "same_task": same, "shared_system": shared,
                             "strict_match": len(exact) == len(FIELDS) and not same and not shared})
    result = {"records": len(rows), "overlaps": overlaps,
              "scope": "Input numbers start at 1. Compare the actual screens and interactions. "
                       "Wording alone cannot establish visual similarity or originality."}
    if flow:
        result["state_overlaps"] = compare_states(flow, rows)
        result["scope"] += " State numbers start at 1 within each record. State overlaps are advisory."
    return result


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
