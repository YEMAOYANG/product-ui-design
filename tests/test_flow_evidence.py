"""Keep the documented multi-screen review and older lightweight paths runnable."""
import json
import re
import subprocess
import sys
import unittest

from test_art_direction import CORE, ROOT, SCRIPTS, check, sample


def full():
    record = sample()
    doc = (CORE / "references/flow-review.md").read_text(encoding="utf-8")
    record["review"].update(json.loads(re.search(r"```json\n(.*?)\n```", doc, re.S)[1]))
    return record


def review(record, **kw):
    return check(record, stage="review", base=ROOT, **kw)


class FlowTests(unittest.TestCase):
    def test_review_only_and_opt_in(self):
        self.assertFalse(review(sample())["flow_checked"])
        self.assertEqual(review(sample(), flow=True)["status"], "incomplete")
        data = full()
        self.assertFalse(check(data, base=ROOT)["flow_checked"])
        with self.assertRaisesRegex(ValueError, "stage"):
            check(data, base=ROOT, flow=True)
        self.assertEqual(review(data)["status"], "complete")
        self.assertTrue(review(data)["flow_checked"])
        del data["art_direction"]
        self.assertEqual(review(data)["status"], "incomplete")
        with self.assertRaisesRegex(ValueError, "strict"):
            review({"mode": "strict"}, flow=True)

    def test_visible_design_and_next_action(self):
        for key, field in (("visual", "composition"), ("visual", "critique"), ("visual", "craft"),
                           ("visual", "effect"), ("visual", "continuity"), ("chain", "first"),
                           ("chain", "next"), ("chain", "outcome"), ("chain", "fallback")):
            data = full()
            data["review"][key][field] = "TODO"
            result = review(data)
            self.assertEqual(result["status"], "incomplete")
            self.assertTrue(any(field in gap for gap in result["gaps"]))
        data = full()
        data["review"]["chain"]["next"] = data["review"]["chain"]["first"]
        self.assertEqual(review(data)["status"], "incomplete")

    def test_same_surface_can_stay_stable_but_replay_must_change(self):
        data = full()
        for row in data["review"]["flow"]:
            row.update(layout="chapter rail", focus="chapter number", motion="still")
        self.assertEqual(review(data)["status"], "complete")
        for row in data["review"]["flow"]:
            row.update(action="tap", result="done")
        self.assertEqual(review(data)["status"], "incomplete")
        del row["focus"]
        self.assertIn("focus", " ".join(review(data)["gaps"]))

    def test_a_branch_can_be_absent_with_a_reason(self):
        data = full()
        part = data["review"]
        part["omitted"] = {"exception": "This local reader has no network branch."}
        with self.assertRaisesRegex(ValueError, "conflicts"):
            review(data)
        del part["flow"][2:4]
        part["omitted"]["recovery"] = "待定"
        self.assertEqual(review(data)["status"], "incomplete")
        part["omitted"]["recovery"] = "No failed request to retry."
        self.assertEqual(review(data)["status"], "complete")
        part["omitted"]["next"] = "skip"
        with self.assertRaisesRegex(ValueError, "omitted"):
            review(data)

    def test_explicit_failure_wins_even_with_limits(self):
        for key in ("chain", "visual", "flow"):
            data = full()
            data["limitations"] = ["Touch input unavailable"]
            item = data["review"][key]
            item = item[3] if key == "flow" else item
            item["matches"] = False
            self.assertEqual(review(data)["status"], "mismatch")
            item["matches"] = "yes"
            with self.assertRaisesRegex(ValueError, "boolean"):
                review(data)

    def test_malformed_fields(self):
        for key, value in (("flow", {}), ("flow", [True]), ("flow", [{"role": "unknown"}]),
                           ("visual", []), ("chain", "text"), ("omitted", [])):
            data = full()
            data["review"][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                review(data)

    def test_cli_on_documented_example(self):
        cmd = [sys.executable, "-B", str(SCRIPTS / "check_design_evidence.py"), "--stage", "review", "--flow"]
        for data, code in ((full(), 0), (sample(), 1)):
            proc = subprocess.run(cmd, input=json.dumps(data).encode(), capture_output=True, cwd=ROOT, timeout=15)
            self.assertEqual(proc.returncode, code, proc.stderr)
            report = json.loads(proc.stdout)
            self.assertTrue(report["flow_checked"] and report["art_direction_checked"])
