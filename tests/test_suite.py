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
    def test_install_entry_points_and_commands(self):
        for filename in ("README.md", "README.zh-CN.md"):
            intro = (ROOT / filename).read_text(encoding="utf-8").split("![", 1)[0]
            self.assertIn("](INSTALL.md)", intro)
            self.assertIn("https://github.com/YEMAOYANG/product-ui-design\n", intro)
        guide = (ROOT / "INSTALL.md").read_text(encoding="utf-8")
        commands = re.findall(r"^python3 -B tools/manage.py install (.+)$", guide, re.M)
        self.assertCountEqual(commands, [
            "--agent codex --with-rules --verify",
            "--agent claude --verify",
            "--agent antigravity --verify",
        ])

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
        shipped = {n for n, info in catalog.items() if "bundle" in info}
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
        for filename in ("README.md", "README.zh-CN.md"):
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
