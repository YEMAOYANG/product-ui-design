"""Offline fixtures only. No third-party code or motion media is used."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
import find_motion as motion


def fixture():
    return json.dumps({"items": [
        {"slug": "wallet-stacked-cards-fan", "title": "叠卡展开",
         "play": "/motion/play/wallet-stacked-cards-fan.html",
         "swiftui": {"video": "/motion/videos/swiftui/wallet-stacked-cards-fan.mp4?v=5"}},
        {"slug": "card-carousel", "title": "卡片轮播"},
        {"slug": "deck-picker", "title": "抽牌"},
        {"slug": "search-filter", "title": "条件筛选"},
        {"slug": "bar-chart-morph", "title": "柱状图变化"},
        {"slug": "modal-zoom", "title": "缩放对话框"},
        {"slug": "press-button", "title": "按钮按压"},
        {"slug": "solar-telescope", "title": "太阳望远镜"},
    ]})


class MotionDiscovery(unittest.TestCase):
    def test_chinese_scenario_and_english_terms(self):
        rows = motion.parse(fixture())
        candidates = motion.search(rows, "卡片堆叠扇形展开", 3)
        self.assertEqual(len(candidates), 3)
        self.assertEqual("wallet-stacked-cards-fan", candidates[0]["slug"])
        self.assertEqual(motion.search(rows, "WALLET stacked cards", 1)[0], rows[0])
        self.assertEqual(motion.search(rows, "no-relevant-matches", 10), [])
        self.assertEqual(rows[0]["play"], motion.ORIGIN + "/motion/play/wallet-stacked-cards-fan.html")
        self.assertTrue(rows[0]["videos"]["swiftui"].endswith("fan.mp4?v=5"))

    def test_control_and_state_match_across_unrelated_tasks(self):
        rows = motion.parse(fixture())
        for query, slug in (("观测数据图表形变", "bar-chart-morph"),
                            ("zoom dialog", "modal-zoom"),
                            ("课程搜索条件过滤", "search-filter"),
                            ("提交按钮按下", "press-button"),
                            ("太阳望远镜", "solar-telescope")):
            with self.subTest(query=query):
                self.assertEqual(motion.search(rows, query, 1)[0]["slug"], slug)

    def test_no_industry_or_generic_selection_default(self):
        rows = motion.parse(fixture())
        for query in ("会员套餐价格支付", "pricing plans", "选择", "select", "未收录题材"):
            with self.subTest(query=query):
                self.assertEqual(motion.search(rows, query, 5), [])
        with patch.object(motion, "read_catalog", return_value=rows), \
                patch.object(sys, "argv", ["find_motion.py", "unknown-topic", "--file", "sample.tsv"]), \
                redirect_stdout(io.StringIO()) as output:
            motion.main()
        self.assertIn("hint", json.loads(output.getvalue()))

    def test_tsv_file_does_not_guess_video_paths(self):
        tsv = "slug\tinteractive\tgesture\ttitle\ten\ncard-swipe\t1\tdrag\t滑动\tSwipe\n"
        path = Mock()
        path.open.return_value = io.BytesIO(tsv.encode("utf-8-sig"))
        with patch.object(motion.urllib.request, "build_opener", side_effect=AssertionError):
            rows = motion.read_catalog(path)
        self.assertTrue(rows[0]["interactive"])
        self.assertNotIn("play", rows[0])
        self.assertFalse(rows[0]["videos"])
        self.assertEqual(motion.search(rows, "drag", 1), rows)

    def test_reject_untrusted_paths_and_malformed_records(self):
        rows = motion.parse(json.dumps({"items": [
            {"slug": "../escape", "title": "Bad path"},
            {"slug": "demo", "title": "Example", "play": "https://other.example/motion/play/demo.html",
             "expo": {"video": "/motion/videos/expo/demo.mp4?v=5&other=1"},
             "swiftui": {"video": "//other.example/motion/videos/swiftui/demo.mp4"}},
        ]}))
        self.assertEqual(len(rows), 1)
        self.assertNotIn("play", rows[0])
        self.assertFalse(rows[0]["videos"])
        for invalid in ("<html>offline</html>", '{"items":[]}', '{"items":[null]}'):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                motion.parse(invalid)

    def test_online_sends_no_query_and_fetches_only_fixed_index(self):
        opener = Mock()
        opener.open.return_value = io.BytesIO(fixture().encode())
        with patch.object(motion.urllib.request, "build_opener", return_value=opener), \
                patch.object(sys, "argv", ["find_motion.py", "internal-name", "wallet", "--online"]), \
                redirect_stdout(io.StringIO()) as capture:
            motion.main()
        request = opener.open.call_args.args[0]
        self.assertEqual(opener.open.call_count, 1)
        self.assertEqual(request.full_url, motion.INDEX)
        self.assertIsNone(request.data)
        self.assertNotIn("internal-name", str(request.headers))
        self.assertNotIn("internal-name", capture.getvalue())
        self.assertFalse(json.loads(capture.getvalue())["observed"])

    def test_no_default_network_and_bounded_read(self):
        with patch.object(motion.urllib.request, "build_opener", side_effect=AssertionError), \
                patch.object(sys, "argv", ["find_motion.py", "wallet"]), \
                redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            motion.main()
        path = Mock()
        path.open.return_value = io.BytesIO(b"123456")
        with patch.object(motion, "MAX_BYTES", 5), self.assertRaises(ValueError):
            motion.read_catalog(path)
