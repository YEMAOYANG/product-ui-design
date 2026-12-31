"""Keep the published v3.3.2 observations consistent across the CSV and Pages."""
import csv
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "pages/trigger-v332"


class TriggerReportTests(unittest.TestCase):
    def test_paired_observations(self):
        script = (REPORT / "sessions.js").read_text(encoding="utf-8")
        prompts = json.loads(script.strip().removeprefix("const sessions = ").removesuffix(";"))
        raw = (ROOT / "docs/trigger-v332.csv").read_text(encoding="utf-8")
        self.assertNotRegex(script + raw, r"(?i)(?:[a-z]:[\\/]|\.codex/|\.agents/|/person/|/users/|auth\.json|session_id)")
        rows = list(csv.DictReader(raw.splitlines()))
        by_key = {(int(r["id"]), r["profile"], r["rules"]): r for r in rows}
        self.assertEqual(len(rows), 80)
        self.assertEqual(len(by_key), 80)
        self.assertEqual(sorted(p["id"] for p in prompts), list(range(1, 21)))
        for p in prompts:
            n = p["id"]
            self.assertNotIn("product-ui-design", p["prompt"].lower())
            self.assertNotIn("技能", p["prompt"])
            design = n not in (13, 14, 15, 16)
            self.assertEqual(p["task"], "design" if design else "control")
            for profile in ("base", "mixed"):
                for state in ("off", "on"):
                    key = n, profile, state
                    with self.subTest(key=key):
                        item = p[profile][state]
                        row = by_key[key]
                        self.assertEqual(row["task"], p["task"])
                        self.assertEqual(row["prompt_zh"], p["prompt"])
                        self.assertEqual(row["opening_zh"], item["opening"])
                        self.assertEqual(row["other_skills"], "|".join(item.get("other", [])))
                        self.assertEqual(row["main_read"], str(int(item["read"])))
                        self.assertEqual(row["strict_read"], str(int(item["strict"])))
                        self.assertEqual(item["read"], design and (profile == "base" or state == "on"))
                        self.assertEqual(item["strict"], item["read"] and item.get("exit") == 0)
                        self.assertEqual(item["read"] != item["strict"],
                                         key in {(20, "base", "off"), (20, "mixed", "on")})
                        if n in (1, 2, 3, 4, 17):
                            self.assertEqual(item["approval"], state == "on")
                            self.assertEqual(row["prototype_approval"], str(int(item["approval"])))
                        else:
                            self.assertNotIn("approval", item)
                            self.assertEqual(row["prototype_approval"], "")
