"""Offline compatibility checks for both public Stringers index formats."""
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/product-ui-design/scripts"))
import find_stringers_skills as finder


def example(**fields):
    return dict({"slug": "example", "name": "Drawer example", "cat": "动效", "badge": "值得装",
                 "repo": "example/drawers", "best_for": ["抽屉展开"], "avoid_when": ["超长列表"],
                 "delivery_mode": "inline_prompt", "install_cmd": "DO_NOT_RUN",
                 "report_url": "https://untrusted.invalid/script"}, **fields)


class StringersTests(unittest.TestCase):
    def test_selects_by_interaction_or_form_across_domains(self):
        for phrase, expected in [
            ("图表 数据", "ui-ux-pro-max"),
            ("导航 层级", "interface-design"),
            ("品牌 叙事", "design-taste-frontend"),
            ("表单 反馈", "motion-design"),
            ("原生 手势", "mobile-native"),
            ("scroll parallax", "gsap-scrolltrigger"),
            ("响应式 错误", "harden"),
            ("keyboard focus", "web-design-guidelines"),
        ]:
            with self.subTest(phrase=phrase):
                match = finder.choose(finder.bundled(), [phrase], local=True)[0]
                self.assertIn(expected, match["related_bundle_skills"])

    def test_non_matching_searches_do_not_fill_the_limit(self):
        for phrase in ["unrelated-topic", "天体轨道测算", "art", "x"]:
            with self.subTest(phrase=phrase):
                self.assertEqual(finder.choose(finder.bundled(), [phrase], local=True), [])
        self.assertEqual([], finder.choose([example(cat="视频", best_for=["分镜"])], ["图表"]))
        for category, cat, keyword in [("graphic", "平面", "海报"), ("video", "视频", "分镜")]:
            items = [example(cat=cat, best_for=[keyword])]
            self.assertEqual(1, len(finder.choose(items, [keyword], category)))

    def test_bundled_repositories_match_catalog(self):
        catalog = json.loads((ROOT / "tools/catalog.json").read_bytes())
        expected = {name: info["repo"].lower() for name, info in catalog.items() if "bundle" in info}
        actual = {name: repo for repo, names in finder.BUNDLED.items() for name in names}
        self.assertEqual(expected, actual)

    def test_json_and_jsonl_report_use_limits_and_no_remote_commands(self):
        sample = example()
        payloads = [json.dumps({"skills": [sample]}), json.dumps(sample),
                    json.dumps(sample) + "\n" + json.dumps(example(slug="second"))]
        for payload in payloads:
            result = finder.choose(finder.decode(payload.encode()), ["抽屉"], "motion", limit=1)
            self.assertEqual(1, len(result))
            self.assertEqual(result[0]["license_hint"], "Unknown")
            self.assertEqual(result[0]["avoid_when"], "超长列表")
            self.assertEqual(result[0]["report"], "https://stringers.io/skills/reports/example/")
            self.assertNotIn("DO_NOT_RUN", str(result))
            self.assertNotIn("untrusted.invalid", str(result))

    def test_exclusions_and_malformed_records(self):
        items = [example(badge="暂不推荐"), example(badge="未知"), example(excluded=True),
                 example(repo="example/../repo"), example(slug="../../evil"), example(cat="UI")]
        self.assertEqual([], finder.choose(items, ["抽屉"], "motion"))
        for data in (b"[]", b"{}", b"not JSON"):
            with self.assertRaises(ValueError):
                finder.decode(data)
        with patch.object(finder, "MAX_BYTES", 2), self.assertRaises(ValueError):
            finder.decode(b"123")

    def test_relevant_same_source_and_no_match_from_limitations(self):
        other = example()
        peer = example(slug="example-2", repo="GREENsock/GSAP-skills", badge="看场景备选")
        choices = finder.choose([other, peer], ["抽屉"])
        self.assertIn("gsap-core", choices[0]["related_bundle_skills"])
        self.assertEqual([], finder.choose([other], ["超长列表"]))

    def test_default_offline_and_online_request_does_not_transmit_query(self):
        with patch.object(finder.urllib.request, "build_opener") as make:
            with patch.object(sys, "argv", ["find", "抽屉"]), patch("sys.stdout", new=io.StringIO()) as output:
                finder.main()
                result = json.loads(output.getvalue())
                self.assertEqual(result["index"], "bundle-only")
                self.assertTrue(result["candidates"])
                make.assert_not_called()
            make.return_value.open.return_value = io.BytesIO(json.dumps(example()).encode())
            with patch.object(sys, "argv", ["find", "--online", "private-term"]), patch("sys.stdout", new=io.StringIO()):
                finder.main()
            request = make.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, finder.INDEX)
            self.assertIsNone(request.data)
            self.assertNotIn("private-term", str(request.headers))
