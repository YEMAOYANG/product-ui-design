"""The offline board needs standard Python only. Pixel masks also need Pillow."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/product-ui-design/scripts"
DEMO = ROOT / "demos/fidelity"


class ReviewBoardTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.folder = Path(work.name)
        self.board = self.folder / "review.html"
        for name in ("approved.png", "before.png", "after.png"):
            (self.folder / name).write_bytes((DEMO / name).read_bytes())

    def command(self, script, *args, status=0):
        result = subprocess.run([sys.executable, "-B", SCRIPTS / script, *args],
                                cwd=self.folder, capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def review(self, *args, status=0):
        return self.command("review_board.py", self.board, "--title", "<First> & last",
                            "--item", 'A</script><script>alert(1)', "approved.png",
                            *args, status=status)

    def test_offline_relocatable_escaped_and_no_overwrite(self):
        (self.folder / "a #.html").write_text("<title>Local prototype</title>", encoding="utf-8")
        result = self.review("--item", "B", "before.png", "a #.html",
                             "--item", "C", "after.png", "--lang", "en")
        self.assertEqual(json.loads(result)["items"], 3)
        page = self.board.read_text(encoding="utf-8")
        self.assertIn("&lt;First&gt; &amp; last", page)
        self.assertIn("a%20%23.html", page)
        self.assertNotIn("<title>Local prototype", page)
        self.assertNotIn("</script><script>", page)
        self.assertNotIn(str(self.folder), page)
        self.review("--item", "B", "before.png", status=2)
        self.assertEqual(self.board.read_text(encoding="utf-8"), page)

    def test_reject_missing_remote_escaped_and_mismatched_inputs(self):
        shot = (DEMO / "before.png").read_bytes()
        (self.folder / "cut.png").write_bytes(shot[:-8])
        (self.folder / "size.png").write_bytes(shot[:16] + (500).to_bytes(4, 'big') + shot[20:])
        (self.folder / "animated.png").write_bytes(shot[:33] + bytes(4) + b"acTL" + shot[33:])
        for value in ("cut.png", "size.png", "animated.png", "missing.png", "../a.png",
                      "//host/a.png", "https://site/a.png", "file:///foo.png"):
            with self.subTest(path=value):
                self.review("--item", "B", value, status=2)
        self.review(status=2)
        self.review("--item", "B", "before.png", "https://site/app.html", status=2)
        self.assertFalse(self.board.exists())

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "Optional Pillow not installed")
    def test_compare_exit_status_json_and_mask_agree_with_demo(self):
        from PIL import Image

        expected = json.loads((DEMO / "evidence.json").read_text(encoding="utf-8"))
        for case in ("before", "after"):
            evidence = expected[case]
            mask = self.folder / (case + "-mask.png")
            result = self.command("compare_screens.py", "approved.png", evidence["image"],
                                  "--diff", mask, status=evidence["exit_code"])
            self.assertEqual(json.loads(result), evidence["comparison"])
            with Image.open(mask) as img:
                self.assertEqual(img.histogram()[255], evidence["comparison"]["different_pixels"])
                self.assertEqual(img.size, tuple(evidence["comparison"]["size_px"]))
        self.command("compare_screens.py", "approved.png", "before.png", "--diff", "approved.png", status=2)
        self.assertEqual((self.folder / "approved.png").read_bytes(), (DEMO / "approved.png").read_bytes())
