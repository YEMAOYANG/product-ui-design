"""Diagnostic invariants for same-viewport comparisons. No aesthetic thresholds."""
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"
sys.path.insert(0, str(SCRIPTS))
from compare_composition import compare


@unittest.skipUnless(importlib.util.find_spec("PIL"), "Optional Pillow diagnostics")
class CompositionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)

    def screen(self, name, divider, fill="white", size=(60, 60)):
        from PIL import Image
        path = self.folder / name
        img = Image.new("RGB", size, "black")
        if divider is not None:
            img.paste(fill, (divider, 0, size[0], size[1]))
        img.save(path)
        return path

    def test_equal_geometry_distinct_color_and_moved_edge(self):
        a = self.screen("a.png", 30)
        b = self.screen("b.png", 30, "red")
        c = self.screen("c.png", 10)
        before = {p: p.read_bytes() for p in self.folder.iterdir()}
        result = compare(a, b)
        self.assertEqual(result["edge_overlap_pct"], 100)
        self.assertNotEqual(result["first"]["top_color_bins"], result["second"]["top_color_bins"])
        self.assertEqual(result["first"]["top_color_bins"][0]["area_pct"], 50)
        self.assertEqual(compare(a, c)["edge_overlap_pct"], 0)
        self.assertEqual(before, {p: p.read_bytes() for p in self.folder.iterdir()})

    def test_mirrored_color_block_survives_a_palette_change(self):
        from PIL import Image
        paths = []
        for name, box, color in [("left", (2, 14, 17, 28), "red"), ("right", (43, 14, 58, 28), "blue")]:
            frame = Image.new("RGB", (60, 60), "white")
            frame.paste(color, box)
            paths.append(self.folder / (name + ".png"))
            frame.save(paths[-1])
        result = compare(*paths)
        self.assertEqual(result["chroma_overlap_pct"], 0)
        self.assertEqual(result["mirrored_chroma_overlap_pct"], 100)
        self.assertGreater(result["mirrored_edge_overlap_pct"], result["edge_overlap_pct"])

    def test_no_signal_is_not_a_match(self):
        a = self.screen("a.png", None, size=(97, 65))
        b = self.screen("b.png", 76, size=(97, 65))
        self.assertIsNone(compare(a, b)["edge_overlap_pct"])
        self.assertIsNone(compare(a, a)["first"]["edge_share_pct"])
        self.assertIsNone(compare(a, b)["mirrored_edge_overlap_pct"])
        self.assertIsNone(compare(b, b)["mirrored_chroma_overlap_pct"])

    def test_invalid_inputs_do_not_create_a_verdict(self):
        from PIL import Image
        a = self.screen("a.png", 30)
        b = self.screen("b.png", 31, size=(60, 61))
        c = self.folder / "c.png"
        Image.new("RGBA", (60, 60)).save(c)
        d = self.folder / "d.gif"
        Image.new("RGB", (60, 60)).save(d, save_all=True, append_images=[Image.new("RGB", (60, 60), "red")])
        for path in (b, c, d):
            with self.subTest(path=path), self.assertRaises(ValueError):
                compare(a, path)
