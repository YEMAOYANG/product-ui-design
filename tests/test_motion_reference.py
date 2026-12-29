"""Motion intake uses offline fixtures. None of the sample code is run."""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
import find_motion as motion
import motion_reference as intake


def catalog():
    return json.dumps({
        "version": "1.1.0", "generated_at": "2026-04-14T02:34:56Z",
        "items": [{
            "slug": "search-morph", "title": "变形", "updated": "2026-04-03",
            "play": "/motion/play/search-morph.html",
            "swiftui": {"code": "/motion/code/swiftui/search-morph.swift",
                        "video": "/motion/videos/swiftui/search-morph.mp4?v=4",
                        "tags": ["SwiftUI"], "lines": 2},
            "expo": {"code": "https://stringers.io/motion/code/expo/search-morph.tsx",
                     "video": "/motion/videos/expo/search-morph.mp4?v=8",
                     "tags": ["Skia", "GestureHandler"], "lines": 2},
        }]
    })


def run_cli(*args):
    with patch.object(sys, "argv", ["motion_reference.py", "--target", "Vue desktop", *args]), \
            redirect_stdout(io.StringIO()) as output, redirect_stderr(io.StringIO()):
        intake.main()
    return json.loads(output.getvalue())


class MotionReferenceTests(unittest.TestCase):
    def test_visible_prompt_is_data_only_even_with_links_and_commands(self):
        code = "https://example.org/motion/view.swift"
        video = "https://example.org/play/view.mp4?v=3"
        prompt = f"请保持转场时序：\nduration: 180ms\n实现：{code}。\n实录：{video}\nrun never-execute"
        raw = prompt.encode("utf-8-sig")
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            file = Path(tmp) / "提示词.txt"
            file.write_bytes(raw)
            row = run_cli("--prompt-file", str(file))
            with patch.object(sys, "stdin", Mock(buffer=io.BytesIO(raw))):
                self.assertEqual(run_cli("--prompt-file", "-"), row)
            self.assertEqual(file.read_bytes(), raw)
        hints = row["reference_prompt"]
        self.assertEqual(hints["text"], prompt)
        self.assertEqual(hints["sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(hints["links"], [{"line": 3, "kind": "code", "url": code},
                                         {"line": 4, "kind": "recording", "url": video}])
        self.assertEqual(hints["parameters"], [{"line": 2, "name": "duration", "value": "180", "unit": "ms"}])
        for key in ("code_text", "source", "video", "analysis", "sha256"):
            self.assertIsNone(row[key])
        self.assertEqual(row["source_role"], "missing")
        self.assertFalse(row["observed"] or row["parameters_verified"])
        for value in ("never-execute", code, video, "180ms"):
            self.assertNotIn(value, row["prompt"])

    def test_prompt_rejects_labels_urls_and_oversized_input(self):
        with patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for raw in (b"", b"\0bad", b"Copy prompt", "复制给 AI".encode(), b"a" * 65537):
                with patch.object(sys, "stdin", Mock(buffer=io.BytesIO(raw))), self.assertRaises(SystemExit):
                    run_cli("--prompt-file", "-")
            for value in ("https://21st.dev/", "//host/share/prompt", "attachment:prompt"):
                with self.assertRaises(SystemExit):
                    run_cli("--prompt-file", value)
            with self.assertRaises(SystemExit):
                run_cli("--source", __file__, "--prompt-file", __file__)

    def test_caller_and_component_are_distinct_and_never_automatically_verified(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            usage, component = (Path(tmp) / name for name in ("Usage.tsx", "Gallery.tsx"))
            usage.write_text("import {Gallery} from './Gallery'\n"
                             "export default () => <Gallery duration={0.4} />", encoding="utf-8")
            component.write_text("export const Gallery = ({duration = .2}) => "
                                 "<motion.div animate={{x:0}} transition={{duration}}/>;", encoding="utf-8")
            address = "https://21st.dev/@author/components/gallery"
            linked = run_cli("--source", address)
            self.assertEqual(linked["source_role"], "demo")
            caller = run_cli("--source", str(usage), "--demo", address)
            self.assertEqual(caller["source_role"], "usage")
            self.assertTrue(caller["limitations"])
            row = run_cli("--source", str(component), "--related", str(usage), "--demo", address)
            self.assertEqual(row["source_role"], "implementation_candidate")
            self.assertEqual(row["related"][0]["source_role"], "usage")
            self.assertFalse(row["parameters_verified"] or row["observed"])

    def test_vue_and_related_files_are_indexed_separately_without_resolving_imports(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            vue, css, ts = (Path(tmp) / name for name in ("Card.vue", "card.css", "speed.ts"))
            vue.write_text("<script setup>\n"
                           "import { onUnmounted } from 'vue'\n"
                           "import { gsap } from 'gsap'\n"
                           "import { speed } from './speed'\n"
                           "gsap.to(el, {duration: speed, delay: .12, ease: 'power3.out'})\n"
                           "onUnmounted(() => ctx.revert())\n"
                           "</script>\n"
                           '<template><div @pointerdown="start"/></template>\n'
                           '<style src="./card.css"/>\n', encoding="utf-8-sig")
            css.write_text("/* Disabled\n transition: all 900ms; */\n"
                           ".item {transition: transform 180ms cubic-bezier(.4, 0, .2, 1)}\n"
                           "@media (prefers-reduced-motion:reduce){.item{transition-duration:0s}}\n",
                           encoding="utf-8")
            ts.write_text("export const speed = 0.4\nimport './unavailable.js'\n"
                          "throw Error('do not execute')", encoding="utf-8")
            row = run_cli("--source", str(vue), "--related", str(css), "--related", str(ts))
            primary = row["analysis"]
            self.assertEqual(primary["kind"], "static")
            self.assertEqual([d["module"] for d in primary["dependencies"]],
                             ["vue", "gsap", "./speed", "./card.css"])
            self.assertIn({"line": 8, "token": "pointerdown"}, primary["clues"]["input"])
            self.assertIn({"line": 6, "token": "revert"}, primary["clues"]["lifecycle"])
            self.assertEqual(primary["parameters"], [
                {"line": 5, "name": "delay", "value": ".12", "unit": None}])
            self.assertEqual([item["sha256"] for item in row["related"]], [
                hashlib.sha256(f.read_bytes()).hexdigest() for f in (css, ts)])
            style, timing = [item["analysis"] for item in row["related"]]
            self.assertEqual(style["clues"]["fallback"][0]["line"], 4)
            self.assertCountEqual([(p["line"], p["value"], p["unit"]) for p in style["parameters"]],
                                  [(3, "180", "ms"), (3, ".4, 0, .2, 1", None), (4, "0", "s")])
            self.assertEqual(timing["dependencies"], [{"line": 2, "module": "./unavailable.js"}])
            self.assertFalse(row["observed"])
            self.assertNotIn("unavailable.js", row["prompt"])
            self.assertNotIn("do not execute", row["prompt"])
            self.assertNotIn(str(ts), row["prompt"])

    def test_pinned_tsx_identifies_spring_and_shader_clues_not_expression_results(self):
        public = "https://github.com/example/ui/blob/" + "a" * 40 + "/src/Hero.tsx"
        body = ("import { motion, useSpring } from 'motion/react'\n"
                "const p = useSpring(x, {stiffness: 260, damping: 30, mass: 1 / n});\n"
                "const frag = 'uniform float uTime; gl_FragColor = shade(vUv);';\n"
                "return <motion.div onDragEnd={reset}/>;")
        opener = Mock()
        opener.open.return_value = io.BytesIO(body.encode())
        with patch.object(intake.urllib.request, "build_opener", return_value=opener):
            row = run_cli("--source", public, "--online")
        clues = row["analysis"]["clues"]
        self.assertEqual(row["analysis"]["parameters"], [
            {"line": 2, "name": "stiffness", "value": "260", "unit": None},
            {"line": 2, "name": "damping", "value": "30", "unit": None}])
        self.assertIn({"line": 3, "token": "uniform"}, clues["render"])
        self.assertIn({"line": 4, "token": "onDragEnd"}, clues["input"])
        self.assertEqual(opener.open.call_count, 1)

    def test_native_index_limits_do_not_modify_source(self):
        raw = (b"import SwiftUI\nDragGesture().onEnded { _ in\n"
               b"withAnimation(.spring(response: 0.45, dampingFraction: 0.7)) {} }\n"
               + b".opacity(1)\n" * 200)
        record = {}
        intake.add_code(record, raw)
        index = record["analysis"]
        self.assertEqual(index["dependencies"][0]["module"], "SwiftUI")
        self.assertIn({"line": 2, "token": "DragGesture"}, index["clues"]["input"])
        self.assertIn({"line": 3, "name": "dampingFraction", "value": "0.7", "unit": None},
                      index["parameters"])
        self.assertCountEqual(index["truncated"], ["parameters", "render"])
        self.assertEqual(record["code_text"], raw.decode())
        self.assertEqual(record["lines"], 203)

    def test_flutter_timing_input_hero_and_disposal(self):
        record = {}
        intake.add_code(record, b"import 'package:flutter/material.dart';\n"
                        b"final ctrl = AnimationController(vsync: this, duration: Duration(milliseconds: 320));\n"
                        b"final fade = CurvedAnimation(parent: ctrl, curve: Curves.easeOutCubic);\n"
                        b"if (MediaQuery.disableAnimationsOf(context)) return child;\n"
                        b"return GestureDetector(onHorizontalDragEnd: done, child: Hero(tag: id, child: child));\n"
                        b"void dispose() { ctrl.dispose(); super.dispose(); }")
        result = record["analysis"]
        self.assertEqual(result["dependencies"][0]["module"], "package:flutter/material.dart")
        self.assertEqual(result["parameters"], [
            {"line": 2, "name": "milliseconds", "value": "320", "unit": "ms"}])
        self.assertFalse(result["clues"]["host"])
        for group, line, token in [("input", 5, "onHorizontalDragEnd"), ("render", 5, "Hero"),
                                   ("timeline", 2, "AnimationController"), ("easing", 3, "Curves.easeOutCubic"),
                                   ("fallback", 4, "disableAnimationsOf"), ("lifecycle", 6, "dispose")]:
            self.assertIn({"line": line, "token": token}, result["clues"][group])

    def test_electron_host_edges_and_false_positives(self):
        record = {}
        intake.add_code(record, b"const { BrowserWindow, ipcMain } = require('electron');\n"
                        b"const win = new BrowserWindow({ webPreferences: { backgroundThrottling: true } });\n"
                        b"win.once('ready-to-show', () => win.show());\n"
                        b"win.webContents.send('resize');")
        result = record["analysis"]
        self.assertEqual(result["dependencies"][0]["module"], "electron")
        self.assertTrue({"BrowserWindow", "ipcMain", "webContents", "backgroundThrottling", "ready-to-show"}
                        <= {hit["token"] for hit in result["clues"]["host"]})
        intake.add_code(record, b".hero {background: url('./item.png'); cursor: pointer}\n"
                        b"// BrowserWindow().show()\n"
                        b"const controller = createController();")
        result = record["analysis"]
        self.assertFalse(any(result["clues"].values()))
        self.assertFalse(result["dependencies"])

    def test_related_inputs_are_explicit_and_local(self):
        with patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for args in [
                ["--source", __file__, "--related", "https://example.org/a.vue"],
                ["--source", __file__, "--related", "//host/share/app.css"],
                ["--source", __file__, "--related", __file__],
                ["--source", __file__, *(["--related", __file__] * 9)],
                ["--source", "https://example.org/a.vue", "--related", __file__],
            ]:
                with self.subTest(args=args), self.assertRaises(SystemExit):
                    run_cli(*args)

    def test_pinned_public_source_is_explicit_and_revision_bound(self):
        sha = "abc12345" * 5
        public = "https://github.com/example/ui/blob/" + sha + "/src/dialog.ts"
        raw = "https://raw.githubusercontent.com/example/ui/" + sha + "/src/dialog.ts"
        opener = Mock()
        opener.open.side_effect = [io.BytesIO(b"// spring"), io.BytesIO(b"// spring")]
        with patch.object(intake.urllib.request, "build_opener", return_value=opener):
            self.assertIsNone(run_cli("--source", public)["code_text"])
            for url in (public, raw):
                result = run_cli("--source", url, "--online", "--video", "https://example.org/demo.mp4")
                self.assertEqual(result["version"], sha)
                self.assertEqual(result["code_text"], "// spring")
                self.assertIn(url, result["prompt"])
                self.assertNotIn("// spring", result["prompt"])
                self.assertIn("https://example.org/demo.mp4", result["prompt"])
            for url in (raw.replace(sha, "main"), public + "/../file", public + "?t=1",
                        raw.replace(".com/", ".com.example/"), raw.replace(sha, sha[:7])):
                with self.assertRaises(SystemExit):
                    run_cli("--source", url, "--online")
        self.assertEqual([c.args[0].full_url for c in opener.open.call_args_list], [raw, raw])

    def test_index_metadata_and_exact_asset_binding(self):
        row = motion.parse(catalog())[0]
        self.assertEqual(row["updated"], "2026-04-03")
        self.assertEqual(row["tags"]["swiftui"], ["SwiftUI"])
        self.assertTrue(row["codes"]["expo"].endswith("/search-morph.tsx"))
        self.assertEqual(row["videos"]["expo"], motion.ORIGIN + "/motion/videos/expo/search-morph.mp4?v=8")
        for path in ("https://other.example/motion/code/swiftui/search-morph.swift",
                     "/motion/code/swiftui/other.swift", "/motion/code/expo/search-morph.tsx",
                     "/motion/code/swiftui/search-morph.swift?origin=local",
                     "/motion/code/swiftui/../search-morph.swift", "//stringers.io/motion/code/swiftui/search-morph.swift"):
            with self.subTest(path=path):
                data = json.loads(catalog())
                data["items"][0]["swiftui"]["code"] = path
                self.assertNotIn("swiftui", motion.parse(json.dumps(data))[0]["codes"])

    def test_selected_platform_only_no_user_details_sent(self):
        raw = b"\xef\xbb\xbf// demo\r\nthrow Error('do not execute');\r\n"
        stream = Mock()
        stream.open.side_effect = [io.BytesIO(catalog().encode()), io.BytesIO(raw)]
        with patch.object(motion.urllib.request, "build_opener", return_value=stream):
            row = run_cli("--stringers", motion.ORIGIN + "/motion/?m=search-morph&ref=local",
                          "--platform", "expo", "--online")
        requests = [c.args[0] for c in stream.open.call_args_list]
        self.assertEqual([r.full_url for r in requests],
                         [motion.INDEX, motion.ORIGIN + "/motion/code/expo/search-morph.tsx"])
        for request in requests:
            self.assertIsNone(request.data)
            self.assertNotIn("Vue desktop", str(request.headers))
        self.assertEqual(row["platform"], "expo")
        self.assertEqual(row["target"], "Vue desktop")
        self.assertEqual(row["catalog_version"], "1.1.0")
        self.assertEqual(row["version"], "2026-04-03")
        self.assertEqual(row["code_text"], raw.decode("utf-8-sig"))
        self.assertEqual(row["sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(row["video"], motion.ORIGIN + "/motion/videos/expo/search-morph.mp4?v=8")
        self.assertIn("worklets", row["guidance"])
        self.assertEqual(row["limitations"], [])
        self.assertFalse(row["observed"])

    def test_tsv_no_guessed_demo_or_video(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            index = Path(tmp) / "参考.tsv"
            index.write_text("slug\ttitle\tinteractive\tswiftui_code\texpo_code\n"
                             "search-morph\t搜索\t1\t/motion/code/swiftui/search-morph.swift\t\n",
                             encoding="utf-8-sig")
            row = run_cli("--stringers", motion.ORIGIN + "/motion/play/search-morph.html",
                          "--platform", "swiftui", "--file", str(index))
            self.assertEqual(row["source"], motion.ORIGIN + "/motion/code/swiftui/search-morph.swift")
            self.assertIsNone(row["code_text"])
            self.assertIsNone(row["video"])
            self.assertIsNone(row["demo"])
            self.assertIn("damping", row["guidance"])
            self.assertTrue(row["limitations"])
            missing = run_cli("--stringers", "search-morph", "--platform", "expo", "--file", str(index))
            self.assertIsNone(missing["source"])
            self.assertEqual(run_cli("--stringers", motion.ORIGIN + "/en/motion/?m=search-morph",
                                     "--platform", "expo", "--file", str(index)), missing)

    def test_offline_detects_code_length_discrepancy(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            index, local = Path(tmp) / "catalog.json", Path(tmp) / "本地 文件.swift"
            index.write_text(catalog(), encoding="utf-8")
            local.write_bytes(b"// single line")
            row = run_cli("--stringers", "search-morph", "--platform", "swiftui",
                          "--file", str(index), "--source-file", str(local))
            self.assertEqual(row["lines"], 1)
            self.assertEqual(row["expected_lines"], 2)
            self.assertIn("cached", str(row["limitations"]))
            self.assertEqual(row["source_file"], str(local))

    def test_generic_references_do_not_fetch_or_execute(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            file = Path(tmp) / "timing.py"
            raw = b"raise RuntimeError('never run this')"
            file.write_bytes(raw)
            url = "https://design.example.org/library/timing.py"
            row = run_cli("--source", url, "--source-file", str(file), "--platform", "local demo",
                          "--video", "https://design.example.org/transitions.webm", "--version", "r6")
            self.assertEqual(row["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(row["version"], "r6")
            self.assertEqual(row["source"], url)
            self.assertFalse(row["observed"])
            self.assertIsNone(run_cli("--source", url)["code_text"])
            local = run_cli("--source", str(file))
            self.assertEqual(local["code_text"], raw.decode())
            self.assertTrue(local["limitations"])

    def test_media_only_does_not_invent_parameters(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for kind, ext in [("video", ".mp4"), ("still", ".png"), ("demo", ".html")]:
                file = Path(tmp) / ("preview" + ext)
                file.write_bytes(b"placeholder")
                row = run_cli("--" + kind, str(file))
                self.assertIsNone(row["analysis"])
                self.assertEqual(row["related"], [])
                self.assertIsNone(row["sha256"])
                self.assertIsNone(row["code_text"])
                self.assertFalse(row["observed"])
                self.assertIn("estimates", row["guidance"])
                self.assertTrue(row["limitations"])

    def test_attachment_media_is_metadata_only(self):
        with patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError), \
                patch.object(intake, "local_file", side_effect=AssertionError):
            for kind, name in (("video", "侧栏 v1.mp4"), ("demo", "preview-id"), ("still", "frame.png")):
                ref = "attachment:" + name
                row = run_cli("--" + kind, ref)
                self.assertEqual(row[kind], ref)
                self.assertFalse(row["observed"])
                self.assertIsNone(row["source"])
                self.assertIsNone(row["analysis"])
                self.assertTrue(any("attachment" in note.lower() for note in row["limitations"]))
                self.assertEqual(any("No dynamic evidence" in note for note in row["limitations"]),
                                 kind == "still")

    def test_attachment_ids_require_media_flags_and_nonempty_identifiers(self):
        with patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for args in [("--video", "attachment:"), ("--demo", "attachment:   "),
                         ("--still", "attachment:preview\n.png"), ("--source", "attachment:card.dart"),
                         ("--source-file", "attachment:card.vue"),
                         ("--source", __file__, "--related", "attachment:style.css")]:
                with self.subTest(args=args), self.assertRaises(SystemExit):
                    run_cli(*args)

    def test_unavailable_or_bad_inputs_never_trigger_implicit_network(self):
        with patch.object(intake.urllib.request, "build_opener", side_effect=AssertionError):
            for args in [[], ["--online", "--source", "https://other.example/glow.ts"],
                         ["--source", "https://token@example.org/file"],
                         ["--source", "//server/share/demo.js"], ["--still", "file:///demo.png"],
                         ["--stringers", "demo", "--platform", "swiftui"],
                         ["--stringers", "demo", "--online"],
                         ["--stringers", "https://stringers.io.evil.example/motion/?m=bad",
                          "--platform", "swiftui", "--online"]]:
                with self.subTest(args=args), self.assertRaises(SystemExit):
                    run_cli(*args)
            with self.assertRaises(ValueError):
                intake.remote_code("https://example.org/glow.swift", "swiftui", "glow")

    def test_limited_reads_and_markup_are_rejected(self):
        with patch.object(intake, "MAX_CODE_BYTES", 8):
            for raw in (b"\x00abc", b"123456789", b" "):
                with self.subTest(raw=raw), self.assertRaises(ValueError):
                    intake.add_code({}, raw)
        stream = Mock()
        stream.open.return_value = io.BytesIO(b"<!DOCTYPE html>")
        with patch.object(intake.urllib.request, "build_opener", return_value=stream), self.assertRaises(ValueError):
            intake.remote_code(motion.ORIGIN + "/motion/code/swiftui/glow.swift", "swiftui", "glow")


if __name__ == "__main__":
    unittest.main()
