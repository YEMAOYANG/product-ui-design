"""Offline evidence checks across navigation, search and static design tasks."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "skills/product-ui-design"
SCRIPT = CORE / "scripts/check_design_evidence.py"
sys.path.insert(0, str(SCRIPT.parent))
from check_design_evidence import check
from source_identity import source_key


def example():
    # Exercise structural checks offline with non-reserved fixture hosts.
    guide = (CORE / "references/design-evidence.md").read_text(encoding="utf-8").replace(".example/", "-fixture.dev/")
    return json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1])


def strict_example():
    # Exercise structural checks offline with non-reserved fixture hosts.
    guide = (CORE / "references/design-evidence.md").read_text(encoding="utf-8").replace(".example/", "-fixture.dev/")
    return json.loads(re.findall(r"```json\n(.*?)\n```", guide, re.S)[1])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = example()

    def classify(self, stage="design"):
        return check(self.data, stage, ROOT)["status"]

    def cli(self, expected, *args, data=None):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], cwd=ROOT, input=data,
                                capture_output=True, timeout=15)
        self.assertEqual(result.returncode, expected, result.stderr + result.stdout)
        self.assertNotIn(b"Traceback", result.stderr)
        if result.stdout:
            return json.loads(result.stdout)

    def test_example_and_stdin(self):
        self.assertEqual(self.classify("review"), "complete")
        self.data.pop("review")
        data = json.dumps(self.data, ensure_ascii=False).encode()
        self.assertEqual(self.cli(0, "-", data=data)["status"], "complete")
        self.assertEqual(self.cli(1, "--stage", "review", data=data)["status"], "incomplete")
        self.cli(2, data=b"broken")

    def test_local_files_resolve_from_manifest_and_are_read_only(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp) / "测试 目录"
            directory.mkdir()
            image = directory / "mobile.png"
            image.write_bytes(b"fixture")
            self.data["visual"][0]["source"] = image.name
            for item in self.data["skills"]:
                item["path"] = str(ROOT / item["path"])
            file = directory / "review.json"
            raw = json.dumps(self.data).encode("utf-8-sig")
            file.write_bytes(raw)
            self.cli(0, "--stage", "review", str(file))
            self.assertEqual(file.read_bytes(), raw)
            self.assertEqual(image.read_bytes(), b"fixture")
            self.assertEqual(set(directory.iterdir()), {file, image})

    def test_copy_does_not_replace_visual_research(self):
        for change in ({"kind": "text"}, {"layout": ""}, {"take": "TODO"}, {"region": "cn"},
                       {"product": "甲"}, {"source": "https://cn-fixture.dev/a#navigation"},
                       {"source": "https://global.example/headings.txt"}):
            with self.subTest(change=change):
                self.data = example()
                self.data["visual"][1].update(change)
                self.assertEqual(self.classify(), "incomplete")
        for missing in ("business", "direction", "task"):
            self.data = example()
            self.data.pop(missing)
            self.assertEqual(self.classify(), "incomplete")

    def test_three_candidates_and_real_motion_format_required(self):
        self.data["motion"][2] = self.data["motion"][0].copy()
        self.assertEqual(self.classify(), "incomplete")
        for suffix in ("swift", "jpg", "tsv"):
            self.data = example()
            self.data["motion"][0]["source"] = "https://effects.example/collapse." + suffix
            self.assertEqual(self.classify(), "incomplete")
        for change in ({"kind": "image"}, {"kind": "code"}, {"middle": ""}, {"layers": None}):
            self.data = example()
            self.data["motion"][0]["seen"].update(change)
            self.assertEqual(self.classify(), "incomplete")
        self.data["motion"][0].pop("seen")
        self.assertEqual(self.classify(), "incomplete")

    def test_role_matching_and_application_decisions(self):
        for change in ({"path": "no-such/SKILL.md"}, {"path": "companions/interface-design/SKILL.md"},
                       {"path": "skills/product-ui-design/SKILL.md"}, {"use": ""}, {"role": "design"}):
            with self.subTest(change=change):
                self.data = example()
                self.data["skills"][1].update(change)
                self.assertEqual(self.classify(), "incomplete")

    def test_offline_still_needs_a_task_and_a_proposed_direction(self):
        for field in ("task", "business", "direction"):
            with self.subTest(field=field):
                brief = dict(self.data, limitations=["Offline. Cannot inspect public demos."])
                brief.pop(field)
                self.assertEqual(check(brief, base=ROOT)["status"], "incomplete")

    def test_limitations_cannot_hide_gaps_or_failed_motion(self):
        self.data["review"].update(end="当前标记丢失", comparison="收折后无法定位", matches=False)
        self.data["limitations"] = ["离线，无法再次读取海外页面"]
        self.assertEqual(self.classify("review"), "mismatch")
        self.data.pop("motion")
        report = self.cli(3, data=json.dumps(self.data).encode())
        self.assertEqual(report["status"], "limited")
        self.assertTrue(report["gaps"])

    def test_offline_static_brief_keeps_real_visual_checks(self):
        for i, item in enumerate(self.data["visual"]):
            item.update(source=f"attachment:screen-{i}.png", kind="screenshot")
        self.data.pop("motion")
        self.data.pop("review")
        self.data["skills"] = self.data["skills"][:1]
        self.data["limitations"] = ["仅静态，离线查看用户提供的截图"]
        report = check(self.data, "design", ROOT)
        self.assertEqual(report["status"], "limited")
        self.assertTrue(report["gaps"])
        self.assertTrue(all("motion" in gap for gap in report["gaps"]))
        self.data["visual"][0].pop("layout")
        self.assertTrue(any("layout" in gap for gap in check(self.data, "design", ROOT)["gaps"]))

    def test_search_expansion_and_remote_paths_do_not_fetch(self):
        self.data.update(task="展开搜索框", business="保留已输入的关键词", direction="就地展开，聚焦输入框")
        self.data["visual"][0].update(layout="放大镜紧邻输入框", take="固定触发位置")
        self.data["visual"][1].update(layout="悬浮显示匹配内容", take="限制结果区域高度")
        self.data["skills"][0].update(use="输入框与结果列表对齐")
        self.data["skills"][1].update(path="companions/animate/SKILL.md", use="宽度变化后出现结果")
        self.data["motion"] = [{"source": f"https://example{i}.org/search", "fit": detail,
                                "decision": "skip" if i else "use"}
                               for i, detail in enumerate(["保留原入口", "全屏模式遮挡正文", "弹窗中断输入"])]
        self.data["innovation"] = "让输入框从触发图标就地展开，防止键盘焦点丢失"
        self.data["motion"][0]["seen"] = dict(kind="interactive", start="图标", middle="输入框拉伸",
                                               end="结果展开", layers="列表浮于正文前",
                                               timing="宽度先变", interrupt="Esc 收起")
        self.data.pop("review")
        with patch("socket.getaddrinfo", side_effect=AssertionError("Unexpected network lookup")):
            self.assertEqual(self.classify(), "complete")
        for path in ("https://example.org/SKILL.md", r"\\example.org\share\SKILL.md", "//host/SKILL.md"):
            self.data["skills"][0]["path"] = path
            self.assertEqual(self.classify(), "incomplete")

    def test_reference_comparison_includes_interrupt_replay_and_reduced_motion(self):
        for field in ("middle", "end", "timing", "interrupt", "layers", "comparison",
                      "matches", "replay", "reduced"):
            self.data = example()
            self.data["review"].pop(field)
            self.assertEqual(self.classify("review"), "incomplete")
        self.data = example()
        self.data["motion"][1]["seen"] = self.data["motion"][0]["seen"]
        self.assertEqual(self.classify("review"), "incomplete")
        self.data["review"]["reference"] = self.data["motion"][1]["source"]
        self.assertEqual(self.classify("review"), "complete")

    def test_strict_observation_is_bound_to_a_version_and_source(self):
        self.data = strict_example()
        self.assertEqual(self.classify("review"), "complete")
        self.cli(0, "--mode", "strict", "--stage", "review", data=json.dumps(self.data).encode())
        self.cli(2, "--mode", "original", data=json.dumps(self.data).encode())
        for field in ("source", "sha256", "version", "alignment", "parameters", "mechanism",
                      "platform", "target", "deviations", "acceptance", "reference"):
            with self.subTest(missing=field):
                self.data = strict_example()
                self.data["fidelity"].pop(field)
                self.assertEqual(self.classify(), "incomplete")
        self.data = strict_example()
        self.data["fidelity"]["sha256"] = "1" * 64
        self.assertEqual(self.classify(), "incomplete")
        self.data["fidelity"]["aligned"] = False
        self.assertEqual(self.classify("review"), "mismatch")

    def test_adapting_an_effect_still_requires_research(self):
        self.data = strict_example()
        self.data["mode"] = "adapt"
        self.assertEqual(self.classify(), "incomplete")
        original = example()
        self.data["visual"] = original["visual"]
        self.data["motion"].extend(original["motion"][1:])
        self.data["motion"][0]["decision"] = "use"
        self.assertEqual(self.classify("review"), "complete")
        self.data["motion"][0]["decision"] = "skip"
        self.assertEqual(self.classify("review"), "incomplete")
        self.data["motion"][0]["decision"] = "use"
        self.data["fidelity"]["reference"] = self.data["motion"][1]["source"]
        self.assertEqual(self.classify("design"), "incomplete")

    def test_source_hash_and_copy_prompt_do_not_prove_implementation(self):
        self.data = strict_example()
        spec = self.data["fidelity"]
        with tempfile.TemporaryDirectory() as tmp, patch("socket.getaddrinfo", side_effect=AssertionError):
            for name in ("Usage.tsx", "entry.tsx", "demo.vue", "hints.md", "prompt.txt", "index.html", "image.png"):
                with self.subTest(name=name):
                    path = Path(tmp) / name
                    raw = b"import Panel from './Panel'\nexport default () => <Panel duration={.2}/>"
                    if name == "index.html":
                        raw = b'<iframe src="https://example.org/preview"></iframe>'
                    elif name == "image.png":
                        raw = b'\x89PNG\r\n'
                    path.write_bytes(raw)
                    spec.update(source=str(path), sha256=hashlib.sha256(raw).hexdigest())
                    self.assertEqual(self.classify(), "incomplete")
            for address in ("https://21st.dev/@author/components/gallery",
                            "https://example.org/Usage.tsx", "https://example.org/prompt.md"):
                spec["source"] = address
                self.assertEqual(self.classify(), "incomplete")
            spec.update(basis="estimated", unavailable="Only the demo and a caller are accessible")
            self.assertEqual(self.classify("review"), "limited")

    def test_implementation_trace_checks_effective_overrides_and_preserves_inline_sample(self):
        self.data = strict_example()
        spec = self.data["fidelity"]
        trace = spec.pop("trace")
        self.assertEqual(self.classify(), "complete")  # Legacy single-file HTML demo.
        spec["source"] = "https://fixture.dev/Panel.tsx"
        self.assertEqual(self.classify(), "incomplete")
        spec["trace"] = trace
        self.assertEqual(self.classify(), "complete")
        for field in ("effective", "implementation"):
            spec["trace"] = dict(trace, **{field: "TODO"})
            self.assertEqual(self.classify(), "incomplete")
        spec.update(trace=trace, parameters_verified=False)
        self.assertEqual(self.classify(), "incomplete")
        spec.update(parameters_verified=True, source_role="usage")
        self.assertEqual(self.classify(), "incomplete")

    def test_estimated_motion_is_limited_and_conflicts_still_fail(self):
        self.data = strict_example()
        spec = self.data["fidelity"]
        spec.update(basis="estimated", unavailable="Only user-supplied frames exist")
        spec.pop("sha256")
        spec.pop("source")
        self.assertEqual(self.classify("review"), "limited")
        self.assertNotIn("limitations", self.data)
        self.data["review"]["checkpoints"][1]["matches"] = False
        self.assertEqual(self.classify("review"), "mismatch")

    def test_recording_version_can_be_aligned_without_claiming_source_verification(self):
        self.data = strict_example()
        clip = "attachment:详情浮层 v1.mp4"
        self.data["motion"][0]["source"] = clip
        self.data["motion"][0]["seen"]["kind"] = "video"
        self.data["review"]["reference"] = clip
        spec = self.data["fidelity"]
        spec.pop("sha256")
        spec.pop("source")
        spec.update(reference=clip, basis="estimated", unavailable="只有录屏，未提供源码",
                    version="详情浮层 v1", alignment="附件详情浮层 v1.mp4 点击打开后的 0–300 ms", aligned=True)
        result = check(self.data, "review", ROOT)
        self.assertEqual(result["status"], "limited")
        self.assertFalse(result["gaps"])
        spec.pop("aligned")
        self.assertTrue(any("aligned" in gap for gap in check(self.data, "review", ROOT)["gaps"]))
        spec["aligned"] = False
        self.assertEqual(self.classify("review"), "mismatch")

    def test_manual_replay_cannot_skip_midpoint_or_parameter_comparison(self):
        for key in ("checkpoints", "parameter_check", "performance", "reference"):
            self.data = strict_example()
            self.data["review"].pop(key)
            self.assertEqual(self.classify("review"), "incomplete")
        self.data = strict_example()
        self.data["review"]["checkpoints"][1]["at"] = "0ms"
        self.assertEqual(self.classify("review"), "incomplete")

    def test_recomputes_raw_samples_instead_of_trusting_a_pass_label(self):
        self.data = strict_example()
        guide = (CORE / "references/motion-comparison.md").read_text(encoding="utf-8")
        measurements = json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pairs.json"
            review = self.data["review"]
            review["measurements"] = str(path)
            review.pop("checkpoints")
            self.assertEqual(self.classify("review"), "incomplete")
            path.write_text(json.dumps(measurements), encoding="utf-8")
            self.assertEqual(self.classify("review"), "complete")
            measurements["actual"]["samples"][2]["y"] += 10
            path.write_text(json.dumps(measurements), encoding="utf-8")
            self.assertTrue(review["matches"])
            self.assertEqual(self.classify("review"), "mismatch")

    def test_strict_rejects_a_still_or_unseen_reference(self):
        for media in ("attachment:still.png", "attachment:still.jpg", "https://example.org/icon.svg",
                      "attachment:", "attachment:preview\n.mp4"):
            self.data = strict_example()
            self.data["motion"][0]["source"] = self.data["fidelity"]["reference"] = media
            self.assertEqual(self.classify(), "incomplete")
        self.data = strict_example()
        self.data["motion"][0].pop("seen")
        self.assertEqual(self.classify(), "incomplete")

    def test_native_source_files_cannot_stand_in_for_screens_or_playback(self):
        for ext in ("dart", "KT", "kts", "java", "m", "mm", "py"):
            with self.subTest(ext=ext):
                self.data = strict_example()
                ref = "attachment:Sidebar." + ext
                self.data["motion"][0]["source"] = self.data["fidelity"]["reference"] = ref
                self.assertEqual(self.classify(), "incomplete")
                self.data = example()
                self.data["visual"][0]["source"] = "https://example.org/Sidebar." + ext + "?v=1"
                self.assertEqual(self.classify(), "incomplete")

    def test_multiple_demos_from_one_site_do_not_pass_for_three_sources(self):
        candidates = self.data["motion"]
        for i, subdomain in enumerate(("", "video.", "www.")):
            candidates[i]["source"] = f"https://{subdomain}Stringers.io./demo/{i}?utm_source={i}"
        report = check(self.data, base=ROOT)
        self.assertEqual(report["motion_sources"], 1)
        self.assertEqual(report["status"], "incomplete")
        for i, candidate in enumerate(candidates):
            candidate["origin"] = f"https://arbitrary{i}.example/elsewhere"
        self.assertEqual(check(self.data, base=ROOT)["motion_sources"], 1)
        self.data["limitations"] = ["用户要求只在指定的同一站点选择候选"]
        self.assertEqual(self.cli(3, data=json.dumps(self.data).encode())["motion_sources"], 1)

    def test_repositories_and_official_sites_use_upstream_identities(self):
        for group in [
            ["vue-bits.dev/gallery", "reactbits.dev/text", "github.com/DavidHDev/react-bits",
             "github.com/DavidHDev/vue-bits/tree/main", "raw.githubusercontent.com/DavidHDev/vue-bits/main/demo.mp4"],
            ["magicui.design/one", "www.magicui.design/other", "github.com/magicuidesign/magicui.git"],
            ["cdn.jsdelivr.net/gh/owner/lib@v1/clip.mp4", "api.github.com/repos/OWNER/lib", "github.com/owner/lib"],
            ["ui.zcool.com.cn/nav", "www.zcool.com.cn/image/hero", "zcool.com.cn:443/spring"],
        ]:
            with self.subTest(group=group):
                self.assertEqual(len({source_key("https://" + url) for url in group}), 1)
        for row, name in zip(self.data["motion"], ["one", "two", "three"]):
            row["source"] = f"https://github.com/owner/{name}/blob/main/demo.mp4"
        self.assertEqual(self.classify(), "complete")
        self.data["motion"][1]["origin"] = "https://github.com/owner/one"
        self.assertEqual(check(self.data, base=ROOT)["motion_sources"], 2)
        self.assertEqual(self.classify(), "incomplete")

    def test_local_copies_and_remote_mirrors_are_not_new_sources(self):
        items = self.data["motion"]
        for i, row in enumerate(items):
            row["source"] = f"attachment:clip-{i}.mp4"
        self.assertEqual(check(self.data, base=ROOT)["motion_sources"], 1)
        for i, row in enumerate(items):
            row["origin"] = f"https://library{i}-fixture.dev/demos"
        self.assertEqual(self.classify(), "complete")
        items[0]["source"] = items[1]["source"]
        self.assertEqual(self.classify(), "incomplete")
        items[0]["source"] = "tests/fixtures/reveal.html"
        self.assertEqual(self.classify(), "complete")
        items[2]["origin"] = "local name"
        self.assertEqual(self.classify(), "incomplete")
        items[2]["origin"] = items[0]["origin"]
        self.assertEqual(self.classify(), "incomplete")

    def test_discovery_does_not_prove_use_or_originality(self):
        for change in ({"decision": "use"}, {"decision": ""}, {"fit": "TODO"},
                       {"source": "https://demo.example/thing.vue"}, {"source": "https://demo.example/still.jpg"}):
            with self.subTest(change=change):
                self.data = example()
                self.data["motion"][1].update(change)
                self.assertEqual(self.classify(), "incomplete")
        self.data = example()
        self.data["motion"][0].update(decision="skip", fit="会阻碍键盘，保留静态入口")
        self.assertEqual(self.classify(), "complete")
        self.data.pop("innovation")
        self.assertEqual(self.classify(), "incomplete")

    def test_original_measurement_or_checkpoint_failures_override_manual_claims(self):
        self.data["review"]["checkpoints"] = strict_example()["review"]["checkpoints"]
        self.data["review"]["checkpoints"][1]["matches"] = False
        self.assertEqual(self.classify("review"), "mismatch")
        self.data["review"]["checkpoints"][1]["matches"] = True
        guide = (CORE / "references/motion-comparison.md").read_text(encoding="utf-8")
        values = json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1])
        values["actual"]["samples"][2]["y"] += 10
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "positions.json"
            path.write_text(json.dumps(values), encoding="utf-8")
            self.data["review"]["measurements"] = str(path)
            self.data["limitations"] = ["真机帧率未验证"]
            self.assertEqual(self.classify("review"), "mismatch")
