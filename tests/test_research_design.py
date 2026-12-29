"""Research routing and ranking with synthetic manifests and offline public-index fixtures."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
import research_design as research
import site_indexes


def run_cli(*args):
    with patch.object(sys, "argv", ["research_design.py", *map(str, args)]):
        return research.main()


def candidate(provider, title, url, **extras):
    return {"provider": provider, "title": title, "url": url, **extras}


class ResearchTests(unittest.TestCase):
    def setUp(self):
        network = patch("urllib.request.build_opener", side_effect=AssertionError("unexpected network access"))
        network.start()
        self.addCleanup(network.stop)

    def test_electron_uses_vue_renderer_without_disclosing_private_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            before = {"name": "internal-only", "dependencies": {"vue": "3", "secret-package": "1"},
                      "devDependencies": {"electron-vite": "2"}}
            file = folder / "package.json"
            file.write_text(json.dumps(before), encoding="utf-8-sig")
            result = run_cli("页面切换", "--project", folder)
            self.assertEqual(result["target"], "electron")
            self.assertTrue({"vue", "electron"}.issubset(result["detected"]))
            self.assertTrue({"vue-bits", "electron"}.issubset(t["site"] for t in result["browser_tasks"]))
            self.assertNotIn("internal-only", json.dumps(result))
            self.assertNotIn("secret-package", json.dumps(result))
            self.assertEqual(json.loads(file.read_text(encoding="utf-8-sig")), before)
            self.assertEqual(set(folder.iterdir()), {file})
            self.assertEqual(run_cli("弹窗", "--project", tmp, "--target", "ios")["target"], "ios")

    def test_mobile_manifests_take_precedence_over_web_dependencies(self):
        for deps, target in [({"react": "*", "react-native": "*"}, "mobile"),
                             ({"react": "*", "react-native": "*", "expo": "*"}, "expo")]:
            with self.subTest(target=target), tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "package.json").write_text(json.dumps({"dependencies": deps}), encoding="utf-8")
                result = run_cli("shared transition", "--project", tmp)
                self.assertEqual(result["target"], target)
                self.assertTrue({"apple-hig", "android"}.issubset(t["site"] for t in result["browser_tasks"]))

    def test_react_native_prompt_uses_mobile_without_a_manifest(self):
        for prompt in ("React Native page transitions", "RN 页面转场"):
            with self.subTest(prompt=prompt):
                self.assertEqual(run_cli(prompt)["target"], "mobile")

    def test_phone_flow_research_and_flutter_hero_are_task_specific(self):
        result = run_cli("列表 搜索 详情", "--target", "mobile")
        tasks = {t["site"]: t for t in result["browser_tasks"]}
        self.assertIn("页面流程", tasks["uinotes"]["query"])
        self.assertIn("mobile app flow", tasks["mobbin"]["query"])
        self.assertIn("detail", tasks["mobbin"]["query"])
        self.assertEqual(tasks["meiye"]["access"], "browser")
        refs = [candidate("flutter-samples", "fade transition", "https://github.com/flutter/samples/a"),
                candidate("flutter-samples", "hero animation", "https://github.com/flutter/samples/b")]
        hits = research.rank(refs, "列表 详情 共享元素 转场", "flutter", [], 4)
        self.assertEqual(hits[0]["title"], "hero animation")

    def test_matches_by_tag_survive_reranking_a_saved_report(self):
        rows = [candidate("stringers", "Halo", "https://stringers.io/motion/?m=halo", tags=["particle"])]
        hits = research.rank(rows, "粒子", "vue", [], 4)
        self.assertTrue(hits)
        self.assertEqual(research.rank(hits, "粒子", "vue", [], 4), hits)

    def test_flutter_with_unreadable_secondary_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "pubspec.yaml").write_text("dependencies:\n  flutter:\n    sdk: flutter\n",
                                                 encoding="utf-8")
            (folder / "package.json").write_text("{bad json", encoding="utf-8")
            result = run_cli("hero transition", "--project", tmp)
            self.assertEqual(result["target"], "flutter")
            self.assertTrue({"flutter", "flutter-samples"}.issubset(t["site"] for t in result["browser_tasks"]))
            self.assertTrue(any("package.json" in n for n in result["notes"]))

    def test_plan_generates_bilingual_searches_without_network(self):
        result = run_cli("粒子背景", "--target", "vue", "--mode", "adapt")
        tasks = result["browser_tasks"]
        self.assertIn("shader", result["focus"])
        self.assertTrue({"three", "vue-bits"}.issubset(task["site"] for task in tasks))
        self.assertTrue(any("粒子" in t["query"] for t in tasks if t["region"] == "cn"))
        self.assertTrue(any("particle" in t["query"] for t in tasks if t["region"] == "global"))
        self.assertFalse(result["observed"])
        self.assertFalse(result["catalogs"])
        self.assertFalse(result["candidates"])

    def test_strict_mode_skips_discovery_even_when_online_is_requested(self):
        with patch.object(research, "indexes", side_effect=AssertionError("unrelated search")):
            report = run_cli("exact menu", "--mode", "strict", "--online")
        self.assertEqual(report["mode"], "strict")
        self.assertFalse(report.get("candidates"))
        self.assertFalse(report.get("browser_tasks"))
        self.assertFalse(report["observed"])

    def test_online_failure_does_not_discard_valid_sources_or_send_the_query(self):
        def fetch(key):
            if key == "vue-bits":
                raise OSError("private diagnostic")
            if key == "react-bits":
                raise ValueError("invalid metadata")
            return [candidate(key, "Particle Field", "https://magicui.design/docs/components/particles")]
        with patch.object(research.search_catalogs, "fetch", side_effect=fetch) as provider, \
                patch.object(site_indexes, "fetch", return_value=[]) as public:
            report = run_cli("particles", "--online", "--site", "vue-bits", "--site", "react-bits",
                             "--site", "magic-ui", "--site", "three", "--site", "magic-ui")
        self.assertCountEqual([call.args for call in provider.call_args_list],
                              [("vue-bits",), ("react-bits",), ("magic-ui",)])
        public.assert_called_once_with("three")
        self.assertNotIn("private diagnostic", json.dumps(report))
        self.assertEqual(report["candidate_sources"], 1)
        self.assertEqual(report["candidates"][0]["provider"], "magic-ui")
        self.assertFalse(report["candidates"][0]["observed"])
        self.assertEqual(report["catalogs"]["three"]["entries"], 0)
        for source in ("vue-bits", "react-bits"):
            self.assertNotEqual(report["catalogs"][source]["status"], "ok")

    def test_offline_report_and_list_can_be_combined_and_filtered_by_site(self):
        row = candidate("vue-bits", "Aurora", "https://vue-bits.dev/backgrounds/aurora",
                        observed=True, upstream="invented")
        other = candidate("three", "Aurora", "https://threejs.org/examples/#aurora")
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a.json", Path(tmp) / "b.json"
            a.write_text(json.dumps({"candidates": [row]}), encoding="utf-8-sig")
            b.write_text(json.dumps([other]), encoding="utf-8")
            report = run_cli("极光", "--file", a, "--file", b, "--site", "vue-bits")
            hit, = report["candidates"]
            self.assertEqual(hit["url"], row["url"])
            self.assertNotEqual(hit["upstream"], row["upstream"])
            self.assertFalse(hit["observed"])
            self.assertEqual(run_cli("aurora", "--file", a, "--file", b)["candidate_sources"], 2)
            b.write_text('{"candidates":[1]}', encoding="utf-8")
            with self.assertRaises(ValueError):
                run_cli("aurora", "--file", b)

    def test_independent_matches_are_not_crowded_out_by_ports_and_mirrors(self):
        rows = [candidate("vue-bits", "Particle Grid", "https://vue-bits.dev/backgrounds/grid"),
                candidate("react-bits", "Particle Grid", "https://reactbits.dev/backgrounds/grid"),
                candidate("github", "Particle Grid", "https://github.com/DavidHDev/vue-bits/blob/main/grid.vue"),
                candidate("three", "Particles", "https://threejs.org/examples/#particles"),
                candidate("stringers", "发光粒子", "https://stringers.io/motion/?m=glow"),
                candidate("vue-bits", "Calendar", "https://vue-bits.dev/components/calendar")]
        hits = research.rank(rows + rows, "粒子", "vue", [], 3)
        self.assertEqual(len({r["upstream"] for r in hits}), 3)
        self.assertTrue({"three", "stringers"}.issubset(r["provider"] for r in hits))
        all_hits = research.rank(rows + rows, "粒子", "vue", [], 20)
        self.assertEqual(len({r["url"] for r in all_hits}), len(all_hits))
        self.assertNotIn("Calendar", [r["title"] for r in all_hits])
        self.assertFalse(research.rank(rows, "nonexistent", "vue", [], 20))

    def test_local_entries_must_have_a_valid_public_url(self):
        invalid = ["file:///private", "http://example.org", "https://user@example.org",
                   "https://[invalid", "//example.org", ""]
        rows = [candidate("three", "Orb", url) for url in invalid]
        self.assertFalse(research.rank(rows + [{}], "orb", "web", [], 5))


class IndexParsingTests(unittest.TestCase):
    def test_sitemaps_keep_only_the_expected_host_and_paths(self):
        body = "".join(f"<url><loc>{u}</loc></url>" for u in (
            "https://motion.dev/examples/drag-card", "https://motion.dev/examples/drag-card?tracking=1",
            "https://motion.dev/docs/installation", "https://other.invalid/examples/drag-card",
            "https://motion.dev@other.invalid/examples/button"))
        with patch.object(site_indexes, "_read", return_value=body) as read:
            row, = site_indexes.fetch("motion")
        self.assertEqual(row["url"], "https://motion.dev/examples/drag-card")
        self.assertFalse(row["observed"])
        self.assertEqual(read.call_count, 1)

    def test_domestic_index_keeps_visible_card_text_not_offsite_links(self):
        data = ('<a href="/community/resource/721"><span>手势</span>转场</a>'
                '<a href="/community/resource/47"></a>'
                '<a href="https://external.invalid/community/resource/9">广告</a>')
        row, = site_indexes.parse("mastergo", data)
        self.assertIn("手势", row["title"])
        self.assertTrue(row["url"].endswith("/721"))

    def test_three_uses_valid_example_fragments(self):
        raw = json.dumps({"webgl": ["webgl_particles_waves", "https://other.invalid", "../bad", 1]})
        row, = site_indexes.parse("three", raw)
        self.assertTrue(row["url"].endswith("#webgl_particles_waves"))
        self.assertIn("particles", row["title"])
        with self.assertRaises(ValueError):
            list(site_indexes.parse("three", "[]"))

    def test_flutter_uses_commit_pinned_animation_sources_only(self):
        data = {"tree": [{"type": "blob", "path": "animations/lib/src/hero.dart"},
                         {"type": "blob", "path": "other/lib/app.dart"},
                         {"type": "tree", "path": "animations/lib/bad.dart"}]}
        commit = "d" * 40
        with patch.object(site_indexes, "_revision", return_value=commit), \
                patch.object(site_indexes, "_read", return_value=json.dumps(data)):
            row, = site_indexes.fetch("flutter-samples")
        self.assertIn("/blob/" + commit + "/animations/lib/src/hero.dart", row["source"])
        with patch.object(site_indexes, "_revision", return_value=None), \
                patch.object(site_indexes, "_read", side_effect=AssertionError("unverified source")), \
                self.assertRaises(ValueError):
            site_indexes.fetch("flutter-samples")


if __name__ == "__main__":
    unittest.main()
