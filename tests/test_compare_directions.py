"""Text overlap is a review prompt. Only explicit cross-task duplicates can gate CI."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"
sys.path.insert(0, str(SCRIPTS))
from compare_directions import compare


def record(task, **changes):
    art = {"layout": "Left rail with a fixed preview", "signature": "拖动分隔线比较照片的前后变化",
           "feedback": "Restore focus to the selected row"}
    art.update(changes)
    return {"task": task, "art_direction": art}


class CompareDirectionsTests(unittest.TestCase):
    def test_overlap_across_nonadjacent_records_and_two_languages(self):
        rows = [
            record("图片编辑器"),
            record("仓库拣货", layout="按货架顺序排列", signature="扫码点亮下个货位", feedback="数量扣减"),
            record("视频调色", signature="拖动分隔线比较画面的前后变化",
                   feedback="Restore focus to the selected frame"),
        ]
        self.assertEqual(compare(rows)["overlaps"], [
            {"records": [1, 3], "same_task": False, "shared_system": False,
             "exact": ["layout"], "similar": ["signature", "feedback"], "strict_match": False}
        ])

    def test_variants_and_shared_systems_stay_visible_without_blocking(self):
        a = record("Photo", design_system="Studio")
        b = record("PHOTO")
        c = record("Video", design_system="studio")
        ab, ac, bc = compare([a, b, c])["overlaps"]
        self.assertTrue(ab["same_task"])
        self.assertFalse(ab["strict_match"])
        self.assertTrue(ac["shared_system"])
        self.assertFalse(ac["strict_match"])
        self.assertTrue(bc["strict_match"])

    def test_unnamed_system_does_not_exempt_a_copy(self):
        for name in ("无", "未指定", "NONE", "null", "——"):
            rows = [record(task, design_system=name) for task in ("Photo", "Finance")]
            self.assertTrue(compare(rows)["overlaps"][0]["strict_match"], name)

    def test_incomplete_records_are_not_treated_as_clean(self):
        for item in ([], {}, record(None), record("editor", layout="  "), record("editor", signature=[]),
                     record("editor", feedback="TODO"), record("editor", feedback="——")):
            with self.subTest(item=item), self.assertRaises(ValueError):
                compare([record("player"), item])

    def test_cli_privacy_normalization_and_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            def run(status, *args):
                p = subprocess.run([sys.executable, "-B", SCRIPTS / "compare_directions.py", *args],
                                   cwd=tmp, capture_output=True)
                self.assertEqual(p.returncode, status, p.stderr)
                self.assertNotIn(tmp.encode(), p.stdout + p.stderr)
                self.assertNotIn(b"private", p.stdout + p.stderr)
                if status != 2:
                    return json.loads(p.stdout)

            names = ["private1.json", "private2.json"]
            for name, data in zip(names, (record("private editor"),
                                           record("private table", layout="ＬEFT rail  with a fixed preview"))):
                Path(tmp, name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8-sig")
            report = run(0, *names)
            self.assertEqual(report, run(1, "--strict", *names))
            self.assertTrue(report["overlaps"][0]["strict_match"])
            run(2, names[0])
            for bad in ("//host/private", "https://host/private", "missing-private", names[0]):
                run(2, names[0], bad)
            Path(tmp, names[1]).write_text('{"task":"private","task":"copy"}', encoding="utf-8")
            run(2, *names)
