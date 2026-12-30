"""Exercise the full-design path, its lighter fallback, and reusable cross-project probes."""
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "skills/product-ui-design"
SCRIPTS = CORE / "scripts"
sys.path.insert(0, str(SCRIPTS))
from check_design_evidence import check
from compare_directions import compare


def sample():
    # Exercise structural checks offline with non-reserved fixture hosts.
    guide = (CORE / "references/design-evidence.md").read_text(encoding="utf-8").replace(".example/", "-fixture.dev/")
    base = json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1])
    extension = json.loads(re.search(r"```jsonc\n(.*?)\n```", guide, re.S)[1])
    base["review"].update(extension.pop("review"))
    base.update(extension)
    return base


class ArtDirectionTests(unittest.TestCase):
    def test_both_stages_and_legacy_record(self):
        data = sample()
        for stage in ("design", "review"):
            result = check(data, stage, ROOT, art_direction=True)
            self.assertEqual(result["status"], "complete", result)
            self.assertTrue(result["art_direction_checked"])
        data.pop("art_direction")
        data["review"].pop("critique")
        self.assertFalse(check(data, "review", ROOT)["art_direction_checked"])
        run = subprocess.run([sys.executable, "-B", str(SCRIPTS / "check_design_evidence.py"),
                              "--stage", "design", "--art-direction"], cwd=ROOT,
                             input=json.dumps(data).encode(), capture_output=True, timeout=15)
        self.assertEqual(run.returncode, 1, run)
        self.assertTrue(any("art_direction" in gap for gap in json.loads(run.stdout)["gaps"]))

    def test_a_different_motion_was_observed_and_all_were_rejected(self):
        data = sample()
        for item in data["motion"]:
            item["decision"] = "skip"
        study = data["art_direction"]["study"]
        study["source"] = data["motion"][1]["source"]
        self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        data["motion"][1]["seen"] = data["motion"][0].pop("seen")
        self.assertEqual(check(data, base=ROOT)["status"], "complete")
        study["source"] = "attachment:刻度.png"
        self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        study["kind"] = "visual"
        self.assertEqual(check(data, base=ROOT)["status"], "complete")
        study["observation"] = "TODO"
        self.assertEqual(check(data, base=ROOT)["status"], "incomplete")

    def test_gallery_fragments_select_distinct_actions_on_one_site(self):
        data = sample()
        url = "https://threejs.org/examples/#webgl_"
        data["motion"][0]["source"] = url + "a"
        data["review"]["reference"] = url + "a"
        study = data["art_direction"]["study"]
        study["source"] = url + "b"
        self.assertEqual(check(data, "review", ROOT)["status"], "incomplete")
        study["source"] = url + "a"
        self.assertEqual(check(data, "review", ROOT)["status"], "complete")
        data["motion"][1]["source"] = url + "b"
        self.assertEqual(check(data, "review", ROOT)["motion_sources"], 2)

    def test_missing_critique_or_rework_overrides_motion_approval(self):
        data = sample()
        review = data.pop("review")
        report = check(data, "review", ROOT, art_direction=True)
        self.assertEqual(report["status"], "incomplete")
        self.assertTrue(any("review.critique" in item for item in report["gaps"]))
        data["review"] = review
        critique = review.pop("critique")
        self.assertEqual(check(data, "design", ROOT)["status"], "complete")
        self.assertEqual(check(data, "review", ROOT)["status"], "incomplete")
        for missing in ("peer_swap", "recognition", "friction", "revision", "retest", "method"):
            review["critique"] = {k: v for k, v in critique.items() if k != missing}
            self.assertEqual(check(data, "review", ROOT)["status"], "incomplete", missing)
        review["critique"] = dict(critique, method="independent", verdict="keep")
        self.assertEqual(check(data, "review", ROOT)["status"], "incomplete")
        review["critique"]["reason"] = "Kept the native keyboard shortcut and selection anchor"
        self.assertEqual(check(data, "review", ROOT)["status"], "complete")
        review["critique"]["verdict"] = "rework"
        data["limitations"] = ["No native device"]
        self.assertEqual(check(data, "review", ROOT)["status"], "mismatch")

    def test_no_duplicate_alternative_or_unintended_strict_redesign(self):
        data = sample()
        art = data["art_direction"]
        art["alternative"] = art["layout"]
        self.assertEqual(check(data, base=ROOT)["status"], "incomplete")
        with self.assertRaises(ValueError):
            check(dict(data, mode="strict"), base=ROOT)

    def test_direction_changes_replan_search_without_claiming_observations(self):
        probes = {
            "agent": ("web", "分支重试 branch retry", "铁路道岔 railway switch"),
            "brand": ("web", "织物对照 fabric comparison", "样布册 swatch book"),
            "commerce": ("web", "模块拼接 module join", "墙面标尺 wall ruler"),
            "component": ("mobile", "连续打点 cue markers", "计圈表 lap counter"),
            "data": ("web", "缺测读数 missing samples", "记录仪 chart recorder"),
            "electron": ("electron", "重名定位 filename conflict", "校样 proof sheets"),
            "flutter": ("flutter", "领取状态 collection state", "行李牌 baggage tag"),
            "saas": ("web", "排班冲突 overlapping shifts", "交接表 duty roster"),
        }
        for key, (target, focus, analogy) in probes.items():
            with self.subTest(task=key):
                path = ROOT / f"tests/fixtures/art-direction/{key}.json"
                query = json.loads(path.read_text(encoding="utf-8"))["task"]
                run = subprocess.run([sys.executable, "-B", str(SCRIPTS / "research_design.py"),
                                      query, "--quick", "--target", target, "--focus", focus,
                                      "--analogy", analogy], check=True, capture_output=True, timeout=15)
                report = json.loads(run.stdout)
                self.assertEqual(report["target"], target)
                self.assertFalse(report["catalogs"])
                self.assertEqual([x["terms"] for x in report["follow_up"]], [focus, analogy])
                for line in report["follow_up"]:
                    self.assertFalse(line["observed"])
                    self.assertEqual({x["region"] for x in line["proposals"]}, {"cn", "global"})

    def test_eight_different_briefs_and_a_deliberate_copy(self):
        folder = ROOT / "tests/fixtures/art-direction"
        files = sorted(folder.glob("*.json"))
        self.assertEqual({p.stem for p in files}, {"agent", "brand", "commerce", "component",
                                                  "data", "electron", "flutter", "saas"})
        cases = [json.loads(p.read_text(encoding="utf-8")) for p in files]
        for case in cases:
            with self.subTest(task=case["task"]):
                for key in ("input", "surface", "counterexample"):
                    self.assertTrue(case[key].strip())
                self.assertGreaterEqual(len({c["action"] for c in case["checks"] if c["expect"]}), 2)
                # A task and a layout alone do not establish research or a passing review.
                self.assertEqual(check(case, "design", ROOT)["status"], "incomplete")
        self.assertFalse(any(pair["strict_match"] for pair in compare(cases)["overlaps"]))
        repeated = deepcopy(cases)
        repeated[-1]["art_direction"] = repeated[0]["art_direction"]
        self.assertTrue(any(p["records"] == [1, 8] and p["strict_match"]
                            for p in compare(repeated)["overlaps"]))
