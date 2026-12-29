"""Exercise the same preference commands on an isolated home, offline."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts/taste.py"


class TasteTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "Test Home"
        self.path = self.home / ".product-ui-design/TASTE.md"

    def call(self, *args, ok=True):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home), PYTHONUTF8="1")
        cp = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], env=env,
                            capture_output=True, encoding="utf-8")
        if ok:
            self.assertEqual(cp.returncode, 0, cp.stderr)
            return json.loads(cp.stdout)
        self.assertNotEqual(cp.returncode, 0)

    def test_reads_and_dry_runs_do_not_create_files(self):
        self.assertEqual(self.call("show")["preferences"], [])
        self.assertFalse(self.call("prefer", "art", "真实素材", "--why", "减少误解",
                                   "--scope", "general")["written"])
        self.assertFalse(self.call("forget", "art", "--scope", "general", "--apply")["written"])
        self.assertFalse(self.path.parent.exists())

    def test_context_edit_and_forget(self):
        for scope in ("general", "mobile", "desktop", "flutter"):
            args = ("prefer", "focus", "保留阅读位置", "--scope", scope, "--why", "便于继续", "--apply")
            self.assertTrue(self.call(*args)["written"])
            self.assertFalse(self.call(*args)["written"])
        rows = self.call("show", "--scope", "mobile", "--scope", "flutter")["preferences"]
        self.assertEqual({r["scope"] for r in rows}, {"general", "mobile", "flutter"})
        args = ("avoid", "focus", "返回顶部", "--why", "会丢失对照位置", "--scope", "mobile")
        original = self.path.read_bytes()
        self.assertEqual(self.call(*args)["before"]["choice"], "prefer")
        self.assertEqual(original, self.path.read_bytes())
        self.assertEqual(self.call(*args, "--apply")["after"]["choice"], "avoid")
        self.assertEqual(len(self.call("show")["preferences"]), 4)
        self.assertTrue(self.call("forget", "focus", "--scope", "mobile", "--apply")["written"])
        self.assertEqual([r["scope"] for r in self.call("show", "--scope", "mobile")["preferences"]],
                         ["general"])
        self.assertNotIn("返回顶部", self.path.read_text(encoding="utf-8"))

    def test_reject_injection_and_protect_personal_files(self):
        for value in ("", "missing\n\n## other", "bad\rheader"):
            self.call("prefer", "sync", value, "--why", "x", "--scope", "desktop", "--apply", ok=False)
        self.call("prefer", "sync", "名", "--why", "   ", "--scope", "desktop", "--apply", ok=False)
        self.assertFalse(self.path.exists())
        self.path.parent.mkdir(parents=True)
        self.path.write_bytes(b"# My own notes\n")
        self.call("prefer", "sync", "test", "--why", "x", "--scope", "desktop", "--apply", ok=False)
        self.assertEqual(self.path.read_bytes(), b"# My own notes\n")
