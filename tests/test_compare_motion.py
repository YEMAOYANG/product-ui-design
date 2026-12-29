"""Offline comparisons from measured times, without browser or video dependencies."""
import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "skills/product-ui-design"
SCRIPT = CORE / "scripts/compare_motion.py"
sys.path.insert(0, str(SCRIPT.parent))
from compare_motion import compare, compare_file


def example():
    doc = (CORE / "references/motion-comparison.md").read_text(encoding="utf-8")
    return json.loads(re.search(r"```json\n(.*?)\n```", doc, re.S)[1])


class MotionTests(unittest.TestCase):
    def setUp(self):
        self.data = example()
        self.actual = self.data["actual"]

    def cli(self, status, raw=None, *args):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], cwd=ROOT,
                                input=raw, capture_output=True, timeout=12)
        self.assertEqual(result.returncode, status, result.stderr + result.stdout)
        self.assertNotIn(b"Traceback", result.stderr)
        if result.stdout:
            return json.loads(result.stdout)

    def test_documented_sample_has_irregular_ticks_and_runs_on_stdin(self):
        result = self.cli(0, json.dumps(self.data).encode(), "-")
        self.assertTrue(result["matches"])
        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["tracks"]["y"]["reference_excursion"], [2, 0])
        self.assertAlmostEqual(result["tracks"]["scale"]["max_error"], 0)
        self.assertEqual(result["event_delta_ms"]["peak"], 0)
        for track in result["tracks"].values():
            self.assertAlmostEqual(track["mean_abs_error"], 0)
            self.assertAlmostEqual(track["max_velocity_error"], 0)

    def test_velocity_is_per_second_and_opt_in_for_each_track(self):
        self.actual["samples"][1]["y"] = 4.5
        baseline = compare(self.data)
        self.assertTrue(baseline["matches"])
        y = baseline["tracks"]["y"]
        self.assertAlmostEqual(y["mean_abs_error"], 5 / 60)
        self.assertEqual(y["max_velocity_error"], 50)
        self.assertEqual(y["velocity_interval_ms"], [0, 10])
        self.assertNotIn("velocity_tolerance", y)
        self.data["tracks"]["y"]["velocity_tolerance"] = 50
        self.assertTrue(compare(self.data)["matches"])
        self.data["tracks"]["y"]["velocity_tolerance"] = 49.9
        result = self.cli(1, json.dumps(self.data).encode())
        self.assertEqual(result["issues"], ["velocity: y"])
        self.assertEqual(result["tracks"]["y"]["velocity_tolerance"], 49.9)

    def test_crossing_mid_segment_uses_two_triangles_and_signed_velocity(self):
        # Opposite velocities of magnitude 50 px/s. Position errors cross at 20 ms.
        def path(values):
            return {"trigger": "drag", "events_ms": {"stop": 30},
                    "samples": [{"ms": t, "x": x} for t, x in values]}

        record = {"tracks": {"x": {"unit": "px", "tolerance": 2}},
                  "max_gap_ms": 50, "timing_tolerance_ms": 0,
                  "reference": path([(0, 0), (30, 1.5), (80, 1.5)]),
                  "actual": path([(0, 2), (30, 0.5), (80, 0.5)])}
        result = compare(record)["tracks"]["x"]
        self.assertAlmostEqual(result["mean_abs_error"], (20 + 5 + 50) / 80)
        self.assertAlmostEqual(result["max_velocity_error"], 100)
        self.assertEqual(result["velocity_interval_ms"], [0, 30])
        # More observations on a straight segment cannot change its time weighting.
        record["actual"]["samples"].insert(1, {"ms": 15, "x": 1.25})
        dense = compare(record)["tracks"]["x"]
        self.assertAlmostEqual(dense["mean_abs_error"], result["mean_abs_error"])
        self.assertAlmostEqual(dense["max_velocity_error"], result["max_velocity_error"])
        self.assertEqual(dense["velocity_interval_ms"], [0, 15])
        record["reference"], record["actual"] = record["actual"], record["reference"]
        self.assertEqual(compare(record)["tracks"]["x"], dense)

    def test_off_tick_spike_despite_identical_endpoints(self):
        self.actual["samples"][1]["y"] = -7
        result = self.cli(1, json.dumps(self.data).encode())
        self.assertFalse(result["matches"])
        self.assertEqual(result["tracks"]["y"]["at_ms"], 10)
        self.assertEqual(result["tracks"]["y"]["max_error"], 11)
        self.assertIn("undershoot: y", result["issues"])
        # Swapping recordings must still catch the spike at the reference-only tick.
        self.data["actual"], self.data["reference"] = self.data["reference"], self.actual
        self.assertEqual(compare(self.data)["tracks"]["y"]["at_ms"], 10)

    def test_greater_rebound_with_pointwise_errors_in_range(self):
        self.actual["samples"][2]["scale"] = 1.055
        self.actual["samples"][-1]["scale"] = 0.985
        self.assertEqual(compare(self.data)["issues"], ["overshoot: scale"])

    def test_sequence_order_even_inside_timing_budget(self):
        self.data["reference"]["events_ms"]["reveal"] = 25
        self.actual["events_ms"]["reveal"] = 19
        self.assertIn("event order: reveal", compare(self.data)["issues"])
        self.actual["events_ms"]["reveal"] = 25
        self.actual["events_ms"]["at_rest"] = 49
        result = compare(self.data)
        self.assertIn("event timing: at_rest", result["issues"])
        self.assertEqual(result["event_delta_ms"]["at_rest"], 9)

    def test_synchronous_chart_highlights(self):
        self.data["reference"]["events_ms"] = {"axis": 20, "series": 20}
        self.actual["events_ms"] = {"axis": 14, "series": 26}
        self.assertEqual(compare(self.data)["issues"], ["event synchrony: axis, series"])
        self.actual["events_ms"]["series"] = 22
        self.assertEqual(compare(self.data)["status"], "matched")

    def test_scrub_interrupt_and_reverse_with_missing_midpoint(self):
        trace = {"trigger": "scrub and reverse", "events_ms": {"reverse": 50, "release": 90},
                 "samples": [{"ms": t, "position": x} for t, x in [(0, 0), (50, 90), (90, 30)]]}
        record = {"tracks": {"position": {"unit": "percent", "tolerance": 1}},
                  "reference": trace, "actual": copy.deepcopy(trace),
                  "max_gap_ms": 50, "timing_tolerance_ms": 5}
        record["actual"]["samples"].insert(2, {"ms": 70, "position": 60})
        self.assertTrue(compare(record)["matches"])
        record["actual"]["samples"][2]["position"] = 90
        self.assertIn("trajectory: position", compare(record)["issues"])

    def test_invalid_or_incomparable_cannot_pass(self):
        for edit in [
            lambda d: d.pop("tracks"),
            lambda d: d["tracks"]["scale"].pop("unit"),
            lambda d: d["actual"]["samples"][1].pop("y"),
            lambda d: d["actual"]["samples"][2].update(ms=10),
            lambda d: d["actual"]["samples"][0].update(ms=1),
            lambda d: d["reference"]["samples"][-1].update(ms=55),
            lambda d: d["reference"]["samples"][1].update(scale=True),
            lambda d: d["reference"]["samples"][1].update(y=float("nan")),
            lambda d: d["actual"]["events_ms"].pop("peak"),
            lambda d: d["actual"].update(trigger="cancel"),
            lambda d: d["reference"]["events_ms"].update(at_rest=61),
            lambda d: d.update(max_gap_ms=19),
            lambda d: d.update(timing_tolerance_ms=-1),
            lambda d: d["tracks"]["scale"].update(tolerance=float("inf")),
            lambda d: d["tracks"]["y"].update(velocity_tolerance=float("nan")),
            lambda d: d["tracks"]["y"].update(velocity_tolerance=-0.01),
            lambda d: d["tracks"]["y"].update(velocity_tolerance=True),
            lambda d: d["tracks"]["y"].update(velocity_tolerance=None),
            lambda d: d["tracks"]["y"].pop("tolerance"),
        ]:
            data = copy.deepcopy(self.data)
            edit(data)
            with self.subTest(line=edit.__code__.co_firstlineno):
                with self.assertRaises(ValueError):
                    compare(data)
        self.cli(2, b"{")
        self.cli(2, json.dumps(self.data).replace('"ms": 0', '"ms": 9, "ms": 0').encode())
        self.cli(2, json.dumps(dict(self.data, metadata=float("nan"))).encode())

    def test_utf8_file_and_no_output_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "浮层 轨迹.json"
            path.write_bytes(json.dumps(self.data).encode("utf-8-sig"))
            original = path.read_bytes()
            self.assertEqual(self.cli(0, None, str(path)), compare_file(path))
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(list(path.parent.iterdir()), [path])


if __name__ == "__main__":
    unittest.main()
