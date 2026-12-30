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


def state(role, **changes):
    data = {"role": role, "layout": "Centered dialog over a dimmed canvas",
            "focus": "结果图标与下一步按钮", "motion": "Expand the panel from its center"}
    data.update(changes)
    return data


def flow_record(task, *states, **changes):
    return {**record(task, **changes), "review": {"flow": list(states)}}


class CompareDirectionsTests(unittest.TestCase):
    def test_single_flow_finds_nonadjacent_error_and_completion_reuse(self):
        flow = flow_record(
            "审校", state("entry", layout="双语两列", focus="原文听写", motion="字词逐个点亮"),
            state("exception"), state("recovery", layout="行内定位", focus="错误区间", motion="选区回弹"),
            state("complete", focus="结果图标与下一步按钮提示", motion="Focus the note"))
        report = compare([flow])
        self.assertEqual(report["overlaps"], [])
        self.assertEqual(report["state_overlaps"], [
            {"records": [1, 1], "states": [2, 4], "roles": ["exception", "complete"],
             "exact": ["layout"], "similar": ["focus"], "same_task": True,
             "shared_system": False, "reason": "within_record"}
        ])

    def test_distinct_entry_does_not_mask_later_repeats_or_shared_system(self):
        a = flow_record("字幕", state("entry", layout="母带", focus="当前词", motion="音节跟读"),
                        state("complete"), design_system="Studio")
        b = flow_record("导出", state("next", focus="文件名"), state("complete", layout="横向通知条"),
                        layout="并排大图", signature="双图切换", feedback="展示预览", design_system="STUDIO")
        report = compare([a, record("原型"), b])
        cross = [x for x in report["state_overlaps"] if x["records"] == [1, 3]]
        self.assertEqual([x["roles"] for x in cross], [["complete", "next"], ["complete", "complete"]])
        self.assertTrue(all(x["shared_system"] and not x["same_task"] for x in cross))
        self.assertEqual([x["exact"] for x in cross], [["layout", "motion"], ["focus", "motion"]])
        self.assertTrue(all(x["reason"] == "across_records" for x in cross))

    def test_common_layout_alone_and_legacy_records(self):
        a = flow_record("标题", state("entry"), state("next", focus="标题", motion="文字逐字浮现"))
        self.assertEqual(compare([a])["state_overlaps"], [])
        self.assertNotIn("state_overlaps", compare([record("标题"), record("日志")]))

    def test_malformed_flow_is_not_a_clean_comparison(self):
        for bad in (None, [], {}, "private", [None], [{"role": "next"}], [state(["entry"])],
                    [state("private")], [state("entry", motion=None)], [state("entry", layout="——")],
                    [state("next", focus="ＴＯＤＯ")], [state("entry", motion={})]):
            item = record("private edit")
            item["review"] = {"flow": bad}
            with self.subTest(bad=bad), self.assertRaises(ValueError) as caught:
                compare([item, record("test")])
            self.assertNotIn("private", str(caught.exception))
        with self.assertRaises(ValueError):
            compare([flow_record("edit", state("entry"))])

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
            first = state("exception", layout="private text")
            second = state("complete", layout="PRIVATE  text")
            data = flow_record("private title", first, second)
            Path(tmp, names[0]).write_text(json.dumps(data), encoding="utf-8")
            report = run(0, "--strict", names[0])
            self.assertEqual(report["state_overlaps"][0]["exact"], ["layout", "focus", "motion"])
            other = flow_record("different", second, layout="A separate product")
            Path(tmp, names[1]).write_text(json.dumps(other), encoding="utf-8")
            self.assertEqual(len(run(0, "--strict", *names)["state_overlaps"]), 3)
            second["role"] = "private value"
            Path(tmp, names[1]).write_text(json.dumps(other), encoding="utf-8")
            run(2, *names)
