"""Targeted art-direction routes, public metadata only and canonical sources."""
import unittest
from unittest.mock import patch

from test_research_design import research, run_cli, site_indexes


class CreativeSources(unittest.TestCase):
    def test_specialties_have_a_relevant_trigger(self):
        cases = {
            "工作台 管理后台": "saasframe", "web UI concept": "dribbble",
            "字体精修": "layers", "工业产品 实物": "pinterest",
            "摄影色彩": "savee", "跨领域形态": "cosmos", "网站版式": "site-of-sites",
            "沉浸式音乐节": "active-theory", "WebGL 3D": "lusion", "滚动叙事": "immersive-garden",
            "实验交互": "unseen", "鼠标跟随": "hoverstates", "创意编程": "p5js",
            "动态设计": "motionographer", "片头 动态字体": "art-of-the-title",
            "玻璃着色器": "paper-shaders", "距离场噪声": "book-of-shaders",
        }
        for task, key in cases.items():
            with self.subTest(task=task):
                report = run_cli(task, "--quick")
                extras = report["first_pass"]["specialists"]
                self.assertIn(key, extras)
                self.assertLessEqual(len(extras), 2)
                row, = [item for item in report["browser_tasks"] if item["site"] == key]
                self.assertFalse(row["observed"])
                self.assertTrue(row["purpose"])
                self.assertFalse(report["catalogs"])
        self.assertNotIn("browser_tasks", run_cli("电影片头", "--mode", "strict"))

    def test_plain_language_and_mixed_script_prompts(self):
        for query, expected in (("重新设计整个项目的UI，高级一点，特效独特", "unseen"),
                                ("新建一个精美的SaaS后台", "saasframe"),
                                ("要一个柔和的Shader效果", "paper-shaders"),
                                ("手机App动效高级一点", "60fps")):
            report = run_cli(query, "--quick")
            self.assertIn(expected, report["first_pass"]["specialists"])
        specific = run_cli("官网沉浸式滚动，特效独特", "--quick")
        self.assertEqual(specific["first_pass"]["specialists"], ["immersive-garden", "active-theory"])

    def test_alias_and_origin_do_not_inflate_diversity(self):
        self.assertIn("screenlane", run_cli("--list")["page-flows"]["aliases"])
        report = run_cli("App", "--site", "screenlane", "--site", "page-flows", "--quick")
        self.assertEqual([row["site"] for row in report["browser_tasks"]], ["page-flows"])
        for a, b in (("screenlane.com/design", "pageflows.com/other"), ("savee.it/", "savee.com/"),
                     ("shaders.paper.design/water", "github.com/paper-design/shaders/tree/main")):
            self.assertEqual(research.source_key("https://" + a), research.source_key("https://" + b))

    def test_explicit_browser_destinations_cannot_expand_network_access(self):
        with patch.object(research, "indexes", return_value=([], {})) as fetch:
            plan = run_cli("WebGL", "--site", "pinterest", "--site", "lusion", "--online")
        fetch.assert_called_once_with(["lusion"])
        self.assertEqual([row["site"] for row in plan["browser_tasks"]], ["pinterest", "lusion"])

    def test_indexes_select_only_their_public_work_links(self):
        for provider, path in (
            ("site-of-sites", "/websites/studio.co"), ("lusion", "/projects/choo_choo_world/"),
            ("immersive-garden", "/projects/museum"), ("hoverstates", "/features/cursor/"),
            ("motionographer", "/2025/12/08/test/"), ("art-of-the-title", "/title/movie/"),
            ("paper-shaders", "/liquid-metal"), ("p5js", "/examples/3D-Orbit-Control/"),
        ):
            with self.subTest(provider=provider):
                raw = "".join(f'<a href="{p}">x</a>' for p in (
                    path, path + "?utm_source=feed", "/login", "//others.test" + path, "/features/../form"))
                row, = site_indexes.parse(provider, raw)
                self.assertTrue(row["url"].endswith(path))
                self.assertFalse(row["observed"])
                self.assertNotIn("others.test", row["url"])

    def test_astro_and_chinese_material_terms(self):
        sample = ('<astro-island props="[&quot;/examples/Shaders-Noise/&quot;,'
                  '&quot;https://other.invalid/examples/File/&quot;]"></astro-island>')
        item, = site_indexes.parse("p5js", sample)
        self.assertEqual(item["url"], "https://p5js.org/examples/Shaders-Noise/")
        linker = '<a href="/liquid-metal"></a><a href="/fluted-glass"></a>'
        with patch.object(site_indexes, "_read", return_value=linker):
            result = run_cli("液态金属", "--site", "paper-shaders", "--online")
        row, = result["candidates"]
        self.assertEqual(row["purpose"], "technique")
        self.assertFalse(row["observed"])
        self.assertIn("metal", row["matched_terms"])
