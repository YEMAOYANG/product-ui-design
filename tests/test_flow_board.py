"""The comparison board is an offline artifact. A state may have more than one view."""
import base64
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/product-ui-design/scripts/flow_board.py"
# One grayscale pixel. Keep the release and CI independent of image libraries.
JPEG = ("/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQNDAsLDBkSEw8UHRofHh0aHBwg"
        "JC4nICIsIxwcKDcpLDAxNDQ0Hyc5PTgyPC4zNDL/wAALCAABAAEBAREA/8QAFAABAAAAAAAAAAAAAAAA"
        "AAAACP/EABQQAQAAAAAAAAAAAAAAAAAAAAD/2gAIAQEAAD8AP7//2Q==")


class FlowBoardTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.dest = self.root / "board.html"
        self.folder = self.root / "private-path"
        self.folder.mkdir()
        self.record = self.folder / "record.json"
        self.jpg = self.folder / "shot.JPG"
        self.jpg.write_bytes(base64.b64decode(JPEG))

    def run_cli(self, *args, status=0):
        result = subprocess.run([sys.executable, "-B", SCRIPT, self.dest, *args],
                                cwd=self.root, capture_output=True, timeout=15)
        self.assertEqual(status, result.returncode, result.stderr)
        self.assertNotIn(b"private", result.stdout + result.stderr)
        return result.stdout

    def write(self, flow):
        data = {"task": "Track 1</script>", "review": {"flow": flow, "other": "private review"}}
        self.record.write_text(json.dumps(data), encoding="utf-8-sig")

    def test_portable_grouping_and_annotation_allowlist(self):
        (self.folder / "frames").mkdir()
        (self.folder / "frames/test.png").write_bytes((ROOT / "demos/fidelity/before.png").read_bytes())
        self.write([{"role": "complete", "image": "shot.JPG", "private": "private note"},
                    {"role": "next", "image": "frames/test.png", "layout": "<img onerror=bad>"},
                    {"role": "next", "image": "shot.JPG", "focus": "cue"}])
        second = self.root / "two.json"
        second.write_text(self.record.read_text(encoding="utf-8-sig").replace("frames/", "private-path/frames/")
                          .replace("shot.JPG", "private-path/shot.JPG"), encoding="utf-8")
        self.assertEqual(json.loads(self.run_cli(self.record, second)), {"projects": 2, "screens": 6})
        page = self.dest.read_text(encoding="utf-8")
        self.assertNotIn("private", page)
        self.assertNotIn("shot.JPG", page)
        self.assertIn("&lt;img onerror=bad&gt;", page)
        self.assertIn("Track 1&lt;/script&gt;", page)
        self.assertIn("data:image/jpeg;base64," + JPEG, page)
        self.assertIn("data:image/png;base64,", page)
        self.assertLess(page.index("01 · 下一步 · 2"), page.index("01 · 完成 · 1"))
        self.assertIn("02 · 下一步 · 1", page)
        self.run_cli(self.record, status=2)
        self.assertEqual(page, self.dest.read_text(encoding="utf-8"))

    def test_invalid_image_paths_records_and_types(self):
        (self.root / "outside.jpg").write_bytes(self.jpg.read_bytes())
        for name in ("bad.png", "bad.jpg", "bad.svg"):
            (self.folder / name).write_bytes(b"\xff\xd8<script>bad</script>\xff\xd9")
        for name in ("bad.png", "bad.jpg", "bad.svg", "missing.jpg", "https://private/x.jpg",
                     "//private/x.png", r"\\private\x.png", "../outside.jpg", str(self.jpg), None):
            with self.subTest(name=name):
                self.write([{"role": "entry", "image": name}])
                self.run_cli(self.record, status=2)
        for flow in ([], True, ["oops"], [{"role": "unknown", "image": "shot.JPG"}]):
            self.write(flow)
            self.run_cli(self.record, status=2)
        self.record.write_text('{"review":{},"review":{"flow":[{"role":"next","image":"shot.JPG"}]}}')
        self.run_cli(self.record, status=2)
        self.assertFalse(self.dest.exists())

    def test_linked_directory_cannot_escape(self):
        try:
            (self.folder / "alias").symlink_to(self.root, target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks unavailable")
        (self.root / "outside.jpg").write_bytes(self.jpg.read_bytes())
        self.write([{"role": "entry", "image": "alias/outside.jpg"}])
        self.run_cli(self.record, status=2)
        self.assertFalse(self.dest.exists())
