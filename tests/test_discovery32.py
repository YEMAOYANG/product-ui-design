"""Exercise public product discovery without sending user text to a search service."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from test_research_design import research, run_cli


class ProductDiscovery(unittest.TestCase):
    def test_peer_queries_precede_catalog_tasks_and_stay_unexecuted(self):
        with patch.object(research, "indexes", return_value=([], {})) as fetch:
            plan = run_cli("校对 编辑 proof editing", "--quick", "--target", "electron", "--online")
        cn, en = plan["product_searches"]
        self.assertEqual([cn["region"], en["region"]], ["cn", "global"])
        for item, topic, device in ((cn, "校对", "桌面端"), (en, "proof", "desktop app")):
            self.assertIn(topic, item["query"])
            self.assertIn(device, item["query"])
            self.assertNotIn("site:", item["query"])
            self.assertFalse(item["translate_subject"] or item["executed"] or item["observed"])
        self.assertTrue(set(fetch.call_args[0][0]) <= set(research.DIRECT))

    def test_partial_translation_does_not_erase_an_unknown_industry(self):
        for task, index, word in (("Flutter 录音 剪辑 拖动", 1, "录音"), ("shift approval dashboard", 0, "shift")):
            lead = run_cli(task, "--quick")["product_searches"][index]
            self.assertTrue(lead["translate_subject"])
            self.assertIn(word, lead["query"])
            self.assertNotIn("flutter", lead["query"].lower())
        self.assertIn("mobile app", run_cli("Flutter 录音 剪辑 拖动")["product_searches"][1]["query"])

    def test_no_open_search_outside_scope(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(research, "indexes") as fetch:
            saved = Path(tmp) / "local.json"
            saved.write_text("[]", encoding="utf8")
            for args in [("--mode", "strict", "--online"), ("--site", "animejs"), ("--file", saved)]:
                self.assertNotIn("product_searches", run_cli("animation", *args))
            fetch.assert_not_called()

    def test_catalog_outage_preserves_real_product_and_browser_leads(self):
        for status in ("OSError", "empty"):
            with patch.object(research, "indexes", return_value=([], {"animejs": {"status": status}})):
                result = run_cli("SVG animation", "--quick", "--online")
            self.assertIn("animejs", {item["site"] for item in result["browser_tasks"]})
            self.assertEqual(len(result["product_searches"]), 2)
            self.assertTrue(any("Missing catalog" in note for note in result["notes"]))
            self.assertFalse(result["observed"])

    def test_chinese_ripple_survives_a_background_only_distractor(self):
        rows = [{"provider": "inspira-ui", "title": name,
                 "url": "https://inspira-ui.com/docs/en/components/backgrounds/" + name.lower()}
                for name in ("Ripple", "Background")]
        hits = research.rank(rows, "涟漪背景", "vue", [], 2)
        self.assertEqual([hit["title"] for hit in hits], ["Ripple"])

    def test_task_specific_routes_keep_the_first_pass_compact(self):
        for query, key in [("动态网站", "motionsites"), ("UI 提示词", "jiro"),
                           ("Vue 涟漪", "inspira-ui"), ("CSS toggle", "uiverse"),
                           ("动画时间线", "animejs"), ("这个控件叫什么", "namethatui")]:
            with self.subTest(query=query):
                plan = run_cli(query, "--quick")
                self.assertIn(key, plan["first_pass"]["specialists"])
                self.assertLessEqual(len(plan["first_pass"]["specialists"]), 2)
                task, = [t for t in plan["browser_tasks"] if t["site"] == key]
                self.assertFalse(task["observed"])
                self.assertEqual(task["access"], "index")
        native = run_cli("Flutter 复选框 涟漪 错峰", "--quick")
        self.assertFalse({"animejs", "uiverse", "inspira-ui"} &
                         {t["site"] for t in native["browser_tasks"]})
