"""Motion intake uses offline fixtures. None of the sample code is run."""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
import find_motion as motion
import motion_reference as intake


def catalog():
    return json.dumps({
        "version": "1.1.0", "generated_at": "2026-04-14T02:34:56Z",
        "items": [{
            "slug": "search-morph", "title": "变形", "updated": "2026-04-03",
            "play": "/motion/play/search-morph.html",
            "swiftui": {"code": "/motion/code/swiftui/search-morph.swift",
                        "video": "/motion/videos/swiftui/search-morph.mp4?v=4",
                        "tags": ["SwiftUI"], "lines": 2},
            "expo": {"code": "https://stringers.io/motion/code/expo/search-morph.tsx",
                     "video": "/motion/videos/expo/search-morph.mp4?v=8",
                     "tags": ["Skia", "GestureHandler"], "lines": 2},
        }]
    })


def run_cli(*args):
    with patch.object(sys, "argv", ["motion_reference.py", "--target", "Vue desktop", *args]), \
            redirect_stdout(io.StringIO()) as output, redirect_stderr(io.StringIO()):
        intake.main()
    return json.loads(output.getvalue())


class MotionReferenceTests(unittest.TestCase):
    def test_pinned_public_source_is_explicit_and_revision_bound(self):
        sha = "abc12345" * 5
        public = "https://github.com/example/ui/blob/" + sha + "/src/dialog.ts"
        raw = "https://raw.githubusercontent.com/example/ui/" + sha + "/src/dialog.ts"
        opener = Mock()
        opener.open.side_effect = [io.BytesIO(b"// spring"), io.BytesIO(b"// spring")]
        with patch.object(intake.urllib.request, "build_opener", return_value=opener):
            self.assertIsNone(run_cli("--source", public)["code_text"])
            for url in (public, raw):
                result = run_cli("--source", url, "--online", "--video", "https://example.org/demo.mp4")
                self.assertEqual(result["version"], sha)
                self.assertEqual(result["code_text"], "// spring")
                self.assertIn(url, result["prompt"])
                self.assertNotIn("// spring", result["prompt"])
                self.assertIn("https://example.org/demo.mp4", result["prompt"])
            for url in (raw.replace(sha, "main"), public + "/../file", public + "?t=1",
                        raw.replace(".com/", ".com.example/"), raw.replace(sha, sha[:7])):
                with self.assertRaises(SystemExit):
                    run_cli("--source", url, "--online")
        self.assertEqual([c.args[0].full_url for c in opener.open.call_args_list], [raw, raw])

    def test_index_metadata_and_exact_asset_binding(self):
        row = motion.parse(catalog())[0]
        self.assertEqual(row["updated"], "2026-04-03")
        self.assertEqual(row["tags"]["swiftui"], ["SwiftUI"])
        self.assertTrue(row["codes"]["expo"].endswith("/search-morph.tsx"))
        self.assertEqual(row["videos"]["expo"], motion.ORIGIN + "/motion/videos/expo/search-morph.mp4?v=8")
        for path in ("https://other.example/motion/code/swiftui/search-morph.swift",
                     "/motion/code/swiftui/other.swift", "/motion/code/expo/search-morph.tsx",
                     "/motion/code/swiftui/search-morph.swift?origin=local",
                     "/motion/code/swiftui/../search-morph.swift", "//stringers.io/motion/code/swiftui/search-morph.swift"):
            with self.subTest(path=path):
                data = json.loads(catalog())
                data["items"][0]["swiftui"]["code"] = path
                self.assertNotIn("swiftui", motion.parse(json.dumps(data))[0]["codes"])

    def test_selected_platform_only_no_user_details_sent(self):
        raw = b"\xef\xbb\xbf// demo\r\nthrow Error('do not execute');\r\n"
        stream = Mock()
        stream.open.side_effect = [io.BytesIO(catalog().encode()), io.BytesIO(raw)]
        with patch.object(motion.urllib.request, "build_opener", return_value=stream):
            row = run_cli("--stringers", motion.ORIGIN + "/motion/?m=search-morph&ref=local",
                          "--platform", "expo", "--online")
        requests = [c.args[0] for c in stream.open.call_args_list]
        self.assertEqual([r.full_url for r in requests],
                         [motion.INDEX, motion.ORIGIN + "/motion/code/expo/search-morph.tsx"])
        for request in requests:
            self.assertIsNone(request.data)
            self.assertNotIn("Vue desktop", str(request.headers))
        self.assertEqual(row["platform"], "expo")
        self.assertEqual(row["target"], "Vue desktop")
        self.assertEqual(row["catalog_version"], "1.1.0")
        self.assertEqual(row["version"], "2026-04-03")
        self.assertEqual(row["code_text"], raw.decode("utf-8-sig"))
        self.assertEqual(row["sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(row["video"], motion.ORIGIN + "/motion/videos/expo/search-morph.mp4?v=8")
        self.assertIn("worklets", row["guidance"])
        self.assertEqual(row["limitations"], [])
        self.assertFalse(row["observed"])

    def test_tsv_no_guessed_demo_or_video(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            index = Path(tmp) / "参考.tsv"
            index.write_text("slug\ttitle\tinteractive\tswiftui_code\texpo_code\n"
                             "search-morph\t搜索\t1\t/motion/code/swiftui/search-morph.swift\t\n",
                             encoding="utf-8-sig")
            row = run_cli("--stringers", motion.ORIGIN + "/motion/play/search-morph.html",
                          "--platform", "swiftui", "--file", str(index))
            self.assertEqual(row["source"], motion.ORIGIN + "/motion/code/swiftui/search-morph.swift")
            self.assertIsNone(row["code_text"])
            self.assertIsNone(row["video"])
            self.assertIsNone(row["demo"])
            self.assertIn("damping", row["guidance"])
            self.assertTrue(row["limitations"])
            missing = run_cli("--stringers", "search-morph", "--platform", "expo", "--file", str(index))
            self.assertIsNone(missing["source"])

    def test_offline_detects_code_length_discrepancy(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            index, local = Path(tmp) / "catalog.json", Path(tmp) / "本地 文件.swift"
            index.write_text(catalog(), encoding="utf-8")
            local.write_bytes(b"// single line")
            row = run_cli("--stringers", "search-morph", "--platform", "swiftui",
                          "--file", str(index), "--source-file", str(local))
            self.assertEqual(row["lines"], 1)
            self.assertEqual(row["expected_lines"], 2)
            self.assertIn("cached", str(row["limitations"]))
            self.assertEqual(row["source_file"], str(local))

    def test_generic_references_do_not_fetch_or_execute(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            file = Path(tmp) / "timing.py"
            raw = b"raise RuntimeError('never run this')"
            file.write_bytes(raw)
            url = "https://design.example.org/library/timing.py"
            row = run_cli("--source", url, "--source-file", str(file), "--platform", "local demo",
                          "--video", "https://design.example.org/transitions.webm", "--version", "r6")
            self.assertEqual(row["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(row["version"], "r6")
            self.assertEqual(row["source"], url)
            self.assertFalse(row["observed"])
            self.assertIsNone(run_cli("--source", url)["code_text"])
            local = run_cli("--source", str(file))
            self.assertEqual(local["code_text"], raw.decode())
            self.assertTrue(local["limitations"])

    def test_media_only_does_not_invent_parameters(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for kind, ext in [("video", ".mp4"), ("still", ".png"), ("demo", ".html")]:
                file = Path(tmp) / ("preview" + ext)
                file.write_bytes(b"placeholder")
                row = run_cli("--" + kind, str(file))
                self.assertIsNone(row["sha256"])
                self.assertIsNone(row["code_text"])
                self.assertFalse(row["observed"])
                self.assertIn("estimates", row["guidance"])
                self.assertTrue(row["limitations"])

    def test_unavailable_or_bad_inputs_never_trigger_implicit_network(self):
        with patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for args in [[], ["--online", "--source", "https://other.example/glow.ts"],
                         ["--source", "https://token@example.org/file"],
                         ["--source", "//server/share/demo.js"], ["--still", "file:///demo.png"],
                         ["--stringers", "demo", "--platform", "swiftui"],
                         ["--stringers", "demo", "--online"],
                         ["--stringers", "https://stringers.io.evil.example/motion/?m=bad",
                          "--platform", "swiftui", "--online"]]:
                with self.subTest(args=args), self.assertRaises(SystemExit):
                    run_cli(*args)
            with self.assertRaises(ValueError):
                intake.remote_code("https://example.org/glow.swift", "swiftui", "glow")

    def test_limited_reads_and_markup_are_rejected(self):
        with patch.object(intake, "MAX_CODE_BYTES", 8):
            for raw in (b"\x00abc", b"123456789", b" "):
                with self.subTest(raw=raw), self.assertRaises(ValueError):
                    intake.add_code({}, raw)
        stream = Mock()
        stream.open.return_value = io.BytesIO(b"<!DOCTYPE html>")
        with patch.object(intake.urllib.request, "build_opener", return_value=stream), self.assertRaises(ValueError):
            intake.remote_code(motion.ORIGIN + "/motion/code/swiftui/glow.swift", "swiftui", "glow")


if __name__ == "__main__":
    unittest.main()
