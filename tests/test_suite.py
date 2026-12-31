"""Exercise the route selector, offline catalog and installation directory selection."""
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "skills/product-ui-design/scripts")]
import manage
import route_skills as routes


class SuiteTests(unittest.TestCase):
    def test_first_install_guidance_visible_in_short_previews(self):
        for name, text in (("README.md", "建议开启增强自动触发"), ("README.en.md", "recommend enhanced")):
            intro = (ROOT / name).read_text(encoding="utf-8")[:800]
            for phrase in (text, "POST_INSTALL.md", "AGENTS.md"):
                self.assertIn(phrase, intro)

    @unittest.skipUnless(sys.platform == "win32", "Windows staging inherits the skills directory ACL")
    def test_windows_staging_uses_an_exclusive_path_and_cleans_up_after_failure(self):
        with tempfile.TemporaryDirectory() as parent, patch.object(manage.secrets, "token_hex", return_value="abc"):
            root = Path(parent)
            with self.assertRaisesRegex(RuntimeError, "interrupted"):
                with manage.staging_directory(root) as stage:
                    (stage / "s").write_bytes(b"partial")
                    raise RuntimeError("interrupted")
            self.assertFalse(stage.exists())
            stage.mkdir()
            (stage / "personal").write_bytes(b"keep")
            with self.assertRaises(FileExistsError):
                with manage.staging_directory(root):
                    self.fail("Reused an existing directory")
            self.assertEqual((stage / "personal").read_bytes(), b"keep")

    def test_default_readme_and_language_links(self):
        zh = (ROOT / "README.md").read_text(encoding="utf-8")
        en = (ROOT / "README.en.md").read_text(encoding="utf-8")
        self.assertIn("[English](README.en.md)", zh.split("\n", 4)[2])
        self.assertIn("[简体中文](README.md)", en.split("\n", 4)[2])
        self.assertIn("安装 https://github.com/YEMAOYANG/product-ui-design", zh)
        self.assertIn("Install https://github.com/YEMAOYANG/product-ui-design", en)
        self.assertEqual(zh, (ROOT / "README.zh-CN.md").read_text(encoding="utf-8"))

    def test_install_entry_points_and_commands(self):
        for filename in ("README.md", "README.en.md"):
            intro = (ROOT / filename).read_text(encoding="utf-8").split("![", 1)[0]
            self.assertIn("](INSTALL.md)", intro)
            self.assertIn("https://github.com/YEMAOYANG/product-ui-design\n", intro)
        guide = (ROOT / "INSTALL.md").read_text(encoding="utf-8")
        commands = re.findall(r"^python3 -B tools/manage.py install (.+)$", guide, re.M)
        tag = "v" + manage.version(ROOT)
        self.assertCountEqual(commands, [
            f"--agent {agent} --release-tag {tag} --verify"
            for agent in ("codex", "claude", "antigravity")
        ])
        for path in ("VERSION", "INSTALL.md"):
            self.assertIn(f"/blob/{tag}/{path}", guide)

    def test_portable_headers_across_suite(self):
        allowed = {"name", "description", "license", "metadata", "allowed-tools"}
        for folder in (ROOT / "skills", ROOT / "companions"):
            for file in folder.glob("*/SKILL.md"):
                with self.subTest(skill=file.parent.name):
                    header = file.read_text(encoding="utf-8-sig").split("---", 2)[1]
                    keys = set(re.findall(r"^([\w-]+):", header, re.M))
                    self.assertTrue({"name", "description"} <= keys)
                    self.assertFalse(keys - allowed)

    def test_every_bundled_guide_has_a_role_and_is_discoverable(self):
        catalog = manage.bundle(ROOT)
        shipped = {n for n, info in catalog.items() if "guide" in info}
        possible = set()
        for surface in routes.SURFACES:
            for stage in routes.TRANSITIONS:
                possible.update(routes.choose(surface, stage, list(routes.NEEDS)))
        self.assertEqual(possible, set(catalog))
        self.assertEqual(shipped, {p.name for p in (ROOT / "companions").iterdir() if p.is_dir()})
        self.assertEqual(len(shipped), 30)
        paths = routes.resolve(shipped, [ROOT / "companions"])
        self.assertTrue(all(paths.values()))
        self.assertEqual(set(paths), shipped)
        for filename in ("README.md", "README.en.md"):
            guide = (ROOT / filename).read_text(encoding="utf-8")
            for name in shipped:
                self.assertIn("companions/" + name + "/SKILL.md", guide)

    def test_scoped_routes(self):
        product = routes.choose("product", "preview", ["data", "motion", "sequence"])
        self.assertIn("interface-design", product)
        self.assertIn("choreograph", product)
        self.assertNotIn("gsap-core", product)
        self.assertEqual(len(product), len(set(product)))
        review = routes.choose("site", "review", ["motion-review", "a11y"])
        self.assertIn("fixing-motion-performance", review)
        self.assertIn("fixing-accessibility", review)
        self.assertNotIn("site-md", review)

    def test_component_requires_design_motion_and_reads_selected_guides(self):
        names = routes.choose("component", "preview", ["sequence"])
        self.assertEqual(names, ["interface-design", "motion-design", "choreograph"])
        guides = routes.read_guides(routes.resolve(names, [ROOT / "companions"]))
        for name in names:
            self.assertEqual(guides[name]["text"],
                             (ROOT / "companions" / name / "SKILL.md").read_text(encoding="utf-8-sig"))
        review = routes.choose("component", "review", ["motion-review"])
        self.assertIn("improve-animations", review)
        self.assertIn("fixing-motion-performance", review)

    def test_specialists_follow_the_surface_and_interaction(self):
        examples = [
            ("component", ["motion", "a11y"], {"interface-design", "animate", "fixing-accessibility"}),
            ("product", ["data", "sequence"], {"ui-ux-pro-max", "choreograph"}),
            ("site", ["brand", "scroll"], {"design-taste-frontend", "gsap-scrolltrigger"}),
            ("mobile", ["ios"], {"apple-design", "mobile-native"}),
            ("desktop", ["edge"], {"harden", "interface-design"}),
        ]
        for surface, needs, expected in examples:
            with self.subTest(surface=surface, needs=needs):
                names = routes.choose(surface, "preview", needs)
                self.assertTrue(expected.issubset(names))
                self.assertEqual("motion-design" in names, bool({"motion", "sequence"}.intersection(needs)))
                self.assertEqual("gsap-scrolltrigger" in names, "scroll" in needs)
                guides = routes.read_guides(routes.resolve(names, [ROOT / "companions"]))
                external = {"awesome-design-md"} if surface == "site" else set()
                self.assertEqual({k for k, g in guides.items() if g is None}, external)
                for name in set(names) - external:
                    self.assertEqual(guides[name]["text"],
                                     (ROOT / "companions" / name / "SKILL.md").read_text(encoding="utf-8-sig"))
                if external:
                    with tempfile.TemporaryDirectory() as tmp:
                        file = Path(tmp) / "awesome-design-md" / "SKILL.md"
                        file.parent.mkdir()
                        file.write_text("---\nname: awesome-design-md\n---\nBrand reference", encoding="utf-8")
                        both = routes.resolve(names, [ROOT / "companions", Path(tmp)])
                        loaded = routes.read_guides(both)
                        self.assertTrue(all(g and g["text"].strip() for g in loaded.values()))
                        self.assertEqual(loaded["awesome-design-md"]["text"], file.read_text(encoding="utf-8"))

    def test_route_respects_disabled_guides(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp)
            file = ROOT / "companions/animate/SKILL.md"
            (config / "config.toml").write_text("[[skills.config]]\npath = " + json.dumps(str(file)) +
                                                 "\nenabled = false\n", encoding="utf-8")
            paths = routes.resolve(["animate"], [ROOT / "companions"], routes.disabled_paths(config))
            self.assertEqual(routes.read_guides(paths), {"animate": None})

    def test_duplicate_prefers_active_copy_and_keeps_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = Path(tmp).resolve()
            root = host / "skills"
            disabled, active = root / "animate", root / "animate-0.1.0"
            for directory in (disabled, active):
                directory.mkdir(parents=True)
                (directory / "SKILL.md").write_bytes(b"---\nname: animate\n---\nlocal\n")
            settings = host / "config.toml"
            content = ("[[skills.config]]\npath = " + json.dumps(str(disabled / "SKILL.md")) +
                       "\nenabled = false\n").encode()
            settings.write_bytes(content)
            with patch.object(manage, "CONFIG", host), patch.dict(manage.TARGETS, codex=root), \
                    patch.dict(manage.LEGACY, codex=root):
                self.assertEqual(manage.locations("codex", "animate"), [active, disabled])
            self.assertEqual(settings.read_bytes(), content)

    def test_modified_companion_blocks_entire_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            name = "animate"
            fake = folder / "companions" / name
            fake.mkdir(parents=True)
            (fake / "SKILL.md").write_bytes(b"---\nname: animate\n---\nedited\n")
            (fake / "LICENSE").write_text("license", encoding="utf-8")
            (folder / "tools").mkdir()
            (folder / "tools/catalog.json").write_text(json.dumps({name: manage.bundle(ROOT)[name]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                manage.bundle(folder)
