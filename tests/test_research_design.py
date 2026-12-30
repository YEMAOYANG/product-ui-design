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

    def test_quick_prioritizes_without_crawling_or_overriding_explicit_sites(self):
        with patch.object(research, "indexes", return_value=([], {})) as fetch:
            report = run_cli("React 搜索结果与详情", "--quick", "--online")
        tasks = {row["site"] for row in report["browser_tasks"]}
        self.assertLess(len(tasks), len(run_cli("React 搜索结果与详情")["browser_tasks"]))
        self.assertIn("21st", tasks)
        self.assertEqual(set(fetch.call_args[0][0]), tasks.intersection(research.DIRECT))
        self.assertEqual({research.SITES[k]["region"] for k in report["first_pass"]["screens"]}, {"cn", "global"})
        custom = run_cli("菜单", "--quick", "--site", "mastergo", "--site", "mobbin")
        self.assertEqual([row["site"] for row in custom["browser_tasks"]], ["mastergo", "mobbin"])

    def test_curated_leads_match_actual_needs_without_claiming_observation(self):
        for query, key, purpose in [
            ("调整页面布局", "devault", "screens"),
            ("作品集展示短片", "reelfolio", "presentation"),
            ("品牌标志风格", "inspora", "inspiration"),
            ("Flutter 拖动微交互", "60fps", "motion"),
            ("download CTA", "cta-gallery", "component"),
            ("社交帖子封面", "posts-design", "graphic"),
            ("响应式导航菜单", "navbar-gallery", "component"),
            ("app icon", "icon-museum", "graphic"),
            ("ASCII art", "devault-ascii", "technique"),
            ("device mockup", "ultramock", "presentation"),
        ]:
            with self.subTest(query=query):
                data = run_cli(query, "--quick")
                self.assertIn(key, data["first_pass"]["specialists"])
                hit = next(row for row in data["browser_tasks"] if row["site"] == key)
                self.assertEqual((hit["access"], hit["purpose"]), ("browser", purpose))
                self.assertFalse(hit["observed"])
                self.assertNotIn("flutter", hit["query"].lower())
                self.assertNotIn(key, research.DIRECT)

    def test_keep_the_first_pass_small_and_independent(self):
        plan = run_cli("Flutter 导航栏和主按钮，微交互，页面布局", "--quick")
        self.assertEqual(plan["first_pass"]["specialists"], ["navbar-gallery", "cta-gallery"])
        self.assertIn("flutter-samples", plan["first_pass"]["platform"])
        self.assertEqual(len(plan["first_pass"]["motion"]), 3)
        self.assertNotIn("specialists", run_cli("Electron 原生窗口 菜单", "--quick")["first_pass"])
        self.assertNotIn("specialists", run_cli("Vue 粒子", "--quick")["first_pass"])
        self.assertIn("60fps", run_cli("Flutter 滑动", "--quick")["first_pass"]["specialists"])
        self.assertEqual(research.source_key(research.SITES["devault"]["url"]),
                         research.source_key(research.SITES["devault-ascii"]["url"]))

    def test_browser_only_leads_honor_explicit_selection(self):
        with patch.object(research, "indexes", return_value=([], {})) as fetch:
            plan = run_cli("导航", "--quick", "--online", "--site", "devault-ascii")
        self.assertEqual(fetch.call_args[0][0], [])
        self.assertEqual([t["site"] for t in plan["browser_tasks"]], ["devault-ascii"])
        self.assertNotIn("browser_tasks", run_cli("app icon", "--mode", "strict"))

    def test_strict_mode_skips_discovery_even_when_online_is_requested(self):
        with patch.object(research, "indexes", side_effect=AssertionError("unrelated search")):
            report = run_cli("exact menu", "--mode", "strict", "--online",
                             "--focus", "move", "--analogy", "pendulum")
        self.assertEqual(report["mode"], "strict")
        self.assertFalse(report.get("candidates"))
        self.assertFalse(report.get("browser_tasks"))
        self.assertNotIn("follow_up", report)
        self.assertFalse(report["observed"])

    def test_analogy_accepts_a_literal_tag_in_another_language(self):
        row = candidate("custom", "Rail joint", "https://example.org/rail")
        row["tags"] = ["铁路道岔"]
        hits = research.rank([row], "铁路道岔 railway switch", "web", [], 3, literal=True)
        self.assertEqual([item["title"] for item in hits], ["Rail joint"])

    def test_follow_up_ranks_new_direction_without_inflating_the_original_search(self):
        rows = [candidate("motion", "Slider", "https://motion.dev/examples/slider"),
                candidate("three", "Switch", "https://threejs.org/examples/#switch"),
                candidate("stringers", "转动旋钮", "https://stringers.io/motion/?m=knob"),
                candidate("custom", "Railway switch", "https://example.org/signals")]
        with tempfile.TemporaryDirectory() as tmp:
            index = Path(tmp) / "cases.json"
            index.write_text(json.dumps(rows), encoding="utf-8")
            query = ("slider", "--file", index, "--quick", "--focus", "component")
            base = run_cli(*query)
            report = run_cli(*query, "--focus", "转动旋钮 dial rotation",
                             "--analogy", "铁路道岔 railway switch")
        self.assertNotIn("follow_up", base)
        for k in ("focus", "first_pass", "candidates", "candidate_sources", "browser_tasks"):
            self.assertEqual(report[k], base[k])
        self.assertEqual(report["candidate_sources"], 1)
        motion, analogy = report["follow_up"]
        self.assertEqual([r["title"] for r in motion["candidates"]], ["转动旋钮"])
        self.assertEqual([r["title"] for r in analogy["candidates"]], ["Railway switch"])
        for part, kind, cn, en in [(motion, "focus", "转动旋钮", "dial rotation"),
                                  (analogy, "analogy", "铁路道岔", "railway switch")]:
            self.assertEqual(part["kind"], kind)
            self.assertFalse(part["observed"])
            self.assertTrue(all(not c["observed"] for c in part["candidates"]))
            prompts = {p["region"]: p["query"] for p in part["proposals"]}
            self.assertIn(cn, prompts["cn"])
            self.assertIn(en, prompts["global"])
            self.assertNotIn("slider", prompts["global"])

    def test_separate_search_proposals_never_trigger_extra_fetches_or_escape_site_scope(self):
        with patch.object(research, "indexes", return_value=([], {})) as fetch:
            report = run_cli("desktop", "--focus", "path reveal", "--analogy", "印刷展签",
                             "--analogy", "印刷展签", "--quick", "--online",
                             "--site", "21st", "--site", "mastergo")
        fetch.assert_called_once_with(["mastergo"])
        motion, analogy = report["follow_up"]
        for part in (motion, analogy):
            self.assertFalse(part["candidates"])
            self.assertEqual({p["site"] for p in part["proposals"]}, {"21st", "mastergo"})
            self.assertEqual(part["proposals"][0]["access"], "authorized-or-manual")
        self.assertIn("path reveal", motion["proposals"][0]["query"])
        self.assertIn("印刷展签", analogy["proposals"][1]["query"])

    def test_reject_address_and_path_clues_before_accessing_catalogs(self):
        for term in ["", "  ", "https://private.invalid/path", r"C:\work\customer", "a@example.org"]:
            with self.subTest(term=term), patch.object(sys, "stderr"), self.assertRaises(SystemExit):
                run_cli("chart", "--analogy", term, "--online")

    def test_21st_is_only_an_authorized_handoff_even_when_online(self):
        listing = run_cli("--list")["21st"]
        self.assertEqual(listing["access"], "authorized-or-manual")
        self.assertNotIn("21st", research.DIRECT)
        with patch.object(research.search_catalogs, "fetch", return_value=[]) as fetch, \
                patch.object(site_indexes, "fetch", side_effect=AssertionError("unexpected index")):
            report = run_cli("按钮", "--target", "react", "--online", "--site", "21st", "--site", "react-bits")
            fetch.assert_called_once_with("react-bits")
        self.assertEqual(list(report["catalogs"]), ["react-bits"])
        task, other = report["browser_tasks"]
        self.assertEqual(task["url"], "https://21st.dev/community/components")
        self.assertEqual(task["access"], listing["access"])
        self.assertFalse(task["observed"])
        self.assertIn("button", task["query"])
        self.assertEqual(task["fallback"], [other["site"]])
        self.assertFalse(report["candidate_sources"])
        only = run_cli("brand", "--site", "21st", "--online")
        task, = only["browser_tasks"]
        self.assertEqual(task["url"], "https://21st.dev/")
        self.assertEqual(only["first_pass"]["screens"], ["21st"])
        self.assertEqual(task["fallback"], [])
        self.assertEqual(only["catalogs"], {})

    def test_platform_handoff_and_first_pass_respect_target_and_user_task(self):
        for prompt, target, platform, fallback, context in [
            ("Flutter 预订 详情", "flutter", "flutter-samples", "uinotes", "mobile app"),
            ("RN 底部导航", "mobile", "android", "page-flows", "React Native"),
            ("Expo 搜索", "expo", "stringers", "apple-hig", "Expo"),
            ("Vue 按钮", "vue", "vue-bits", "vue-bits", "web"),
            ("Electron React 侧栏", "electron", "react-bits", "view-transitions", "desktop renderer")
        ]:
            with self.subTest(prompt=prompt):
                report = run_cli(prompt)
                self.assertEqual(report["target"], target)
                tasks = {task["site"]: task for task in report["browser_tasks"]}
                task = tasks["21st"]
                self.assertIn(context, task["query"])
                self.assertIn(fallback, task["fallback"])
                plan = report["first_pass"]
                self.assertIn(platform, plan["platform"])
                self.assertTrue(all(set(sites).issubset(tasks) for sites in plan.values()))
                self.assertEqual({tasks[k]["region"] for k in plan["screens"]}, {"cn", "global"})
                self.assertEqual(len(set(plan["motion"])), 3)
                if target in {"flutter", "mobile"}:
                    self.assertEqual(task["url"], "https://21st.dev/community/apps")

    def test_prioritize_specialists_without_irrelevant_community_tasks(self):
        for query, preferred in [("Vue 粒子", "three"), ("视差 滚动", "gsap"),
                                 ("Electron 原生窗口 最小化", "electron")]:
            with self.subTest(query=query):
                plan = run_cli(query)
                self.assertNotIn("21st", {task["site"] for task in plan["browser_tasks"]})
                self.assertIn(preferred, plan["first_pass"]["motion"] + plan["first_pass"]["platform"])
        task, = run_cli("粒子", "--site", "21st")["browser_tasks"]
        self.assertEqual(task["site"], "21st")

    def test_electron_renderer_dependency_overrides_hint_without_faking_detection(self):
        self.assertEqual(run_cli("Electron Vue 侧栏")["detected"], [])
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "package.json").write_text(json.dumps({
                "dependencies": {"vue": "3", "electron": "*"}
            }), encoding="utf-8")
            report = run_cli("compare with React sidebar", "--project", tmp)
            self.assertIn("vue-bits", report["first_pass"]["platform"])
            self.assertNotIn("react-bits", report["first_pass"]["platform"])

    def test_offline_21st_links_cannot_claim_automatic_or_observed_status(self):
        links = [candidate("custom", "test", "https://cdn.21st.dev/example", observed=True, access="index"),
                 candidate("21st", "test", "https://21st.dev/example", observed=True)]
        hits = research.rank(links, "test", "react", [], 2)
        self.assertEqual(len(hits), 2)
        self.assertEqual(len({r["upstream"] for r in hits}), 1)
        self.assertTrue(all(not r["observed"] and r["access"] == "authorized-or-manual" for r in hits))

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
