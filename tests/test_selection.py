"""The two examples in the guides must compose without breaking v2.7 records."""
import json
import re
import subprocess
import sys
import unittest

from test_art_direction import CORE, ROOT, SCRIPTS, check, sample
from test_flow_evidence import full


def selected(flow=False):
    data = full() if flow else sample()
    guide = (CORE / "references/selection.md").read_text(encoding="utf-8")
    data["art_direction"].update(json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1]))
    return data


class SelectionTests(unittest.TestCase):
    def test_explicit_or_automatic_with_older_paths_unchanged(self):
        old = full()
        self.assertEqual(check(old, "review", ROOT, flow=True)["status"], "complete")
        self.assertFalse(check(old, "review", ROOT)["selection_checked"])
        self.assertEqual(check(old, base=ROOT, curate=True)["status"], "incomplete")
        with self.assertRaisesRegex(ValueError, "strict"):
            check({"mode": "strict"}, base=ROOT, curate=True)
        new = selected()
        self.assertEqual(check(new, base=ROOT)["status"], "complete")
        self.assertTrue(check(new, base=ROOT)["selection_checked"])
        self.assertEqual(check(new, "review", ROOT)["status"], "incomplete")
        new["review"]["visual"] = old["review"]["visual"]
        self.assertEqual(check(new, "review", ROOT)["status"], "complete")
        new["review"]["visual"]["matches"] = False
        new["limitations"] = ["Touch gestures not tested"]
        self.assertEqual(check(new, "review", ROOT)["status"], "mismatch")

    def test_reference_indices_and_evidence(self):
        for bad in (0, 1, True, 2.0, -1, 3, "2", None):
            data = selected()
            data["art_direction"]["selection"]["contrast"] = bad
            self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        for attrs in ({"observed": False}, {"purpose": "film"}, {"purpose": "presentation"},
                      {"observed": "yes"}, {"purpose": "studio"}, {"purpose": "inspiration"}):
            data = selected()
            data["visual"][1].update(attrs)
            self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        for key in ("source", "product"):
            data = selected()
            data["visual"].append(dict(data["visual"][1], **{key: data["visual"][0][key]}))
            data["art_direction"]["selection"]["contrast"] = 3
            self.assertEqual(check(data, base=ROOT)["status"], "incomplete")

    def test_no_reused_placeholder_or_unacknowledged_failure(self):
        for field in ("why", "leave", "craft", "peak"):
            data = selected()
            data["art_direction"]["selection"][field] = "待定"
            self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        data = selected()
        choice = data["art_direction"]["selection"]
        choice["leave"] = choice["why"]
        self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        data["art_direction"]["selection"] = []
        with self.assertRaisesRegex(ValueError, "selection"):
            check(data, base=ROOT)

    def test_cli_stage_flow_and_limitations(self):
        data = selected(flow=True)
        command = [sys.executable, "-B", str(SCRIPTS / "check_design_evidence.py"),
                   "--curate", "--stage", "review", "--flow"]
        for limited in (False, True):
            if limited:
                data["visual"] = []
                data["limitations"] = ["Unavailable in offline preview"]
            proc = subprocess.run(command, input=json.dumps(data).encode(), cwd=ROOT,
                                  capture_output=True, timeout=15)
            self.assertEqual(proc.returncode, 3 if limited else 0, proc.stderr)
            result = json.loads(proc.stdout)
            self.assertTrue(all(result[k] for k in ("flow_checked", "selection_checked", "art_direction_checked")))
            self.assertEqual(result["status"], "limited" if limited else "complete")
