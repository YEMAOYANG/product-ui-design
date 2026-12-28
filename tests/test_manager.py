"""Exercise the public CLI in disposable homes. No releases or add-ons are fetched."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = "product-ui-design"
SOURCE = ROOT / "skills" / SKILL
RULE_BLOCK = ROOT / "examples" / "AGENTS.ui.md"


def files(directory):
    return {p.relative_to(directory): p.read_bytes()
            for p in directory.rglob("*") if p.is_file()}


class ManagerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.sandbox = Path(temp.name).resolve()
        self.home = self.sandbox / "test home"
        self.codex = self.home / "custom codex"
        self.codex.mkdir(parents=True)
        self.rules = self.codex / "AGENTS.md"
        self.targets = {
            "codex": self.home / ".agents" / "skills" / SKILL,
            "claude": self.home / ".claude" / "skills" / SKILL,
            "antigravity": self.home / ".gemini" / "config" / "skills" / SKILL,
        }
        # Inherit no provider credentials, alternate config roots or Python hooks.
        self.env = {k: os.environ[k] for k in
                    ("PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "LANG")
                    if k in os.environ}
        self.env.update(HOME=str(self.home), USERPROFILE=str(self.home),
                        CODEX_HOME=str(self.codex), PYTHONUTF8="1", PYTHONNOUSERSITE="1",
                        APPDATA=str(self.home / "Roaming"), LOCALAPPDATA=str(self.home / "Local"),
                        TMPDIR=str(self.sandbox), TEMP=str(self.sandbox), TMP=str(self.sandbox))

    def cli(self, *args, success=True):
        if args[0] == "update":
            self.assertIn("--local", args, "Network updates are forbidden in these tests")
        if args[0] == "add":
            catalog = json.loads((ROOT / "tools/catalog.json").read_text(encoding="utf-8"))
            self.assertNotIn("repo", catalog.get(args[1], {}), "Never download an add-on")
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "tools" / "manage.py"), *args],
            cwd=self.sandbox, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", timeout=30,
        )
        detail = f"{args} exited with {result.returncode}\n{result.stdout}"
        self.assertNotIn("Traceback (most recent call last)", result.stdout, detail)
        self.assertEqual(result.returncode == 0, success, detail)
        return result.stdout

    def assert_installed(self, target):
        self.assertTrue((target / "SKILL.md").is_file(), target)
        for name, content in files(SOURCE).items():
            self.assertEqual((target / name).read_bytes(), content, name)

    def test_all_hosts_install_reinstall_update_and_uninstall(self):
        for command in (("install",), ("install",), ("update", "--local")):
            self.cli(*command, "--agent", "all")
            for host, target in self.targets.items():
                with self.subTest(command=command, host=host):
                    self.assert_installed(target)
            self.assertFalse(self.rules.exists())
            self.assertFalse((self.home / ".claude" / "CLAUDE.md").exists())
            self.assertFalse((self.home / ".gemini" / "GEMINI.md").exists())

        self.cli("uninstall", "--agent", "all")
        for target in self.targets.values():
            self.assertFalse(target.exists(), target)
        before = files(self.home)
        self.cli("uninstall", "--agent", "all")
        self.assertEqual(files(self.home), before)

    def test_default_agent_and_read_only_doctor(self):
        self.cli("install")
        self.assert_installed(self.targets["codex"])
        self.assertFalse(self.targets["claude"].exists())
        self.assertFalse(self.targets["antigravity"].exists())
        before = files(self.home)
        self.assertIn(str(self.targets["codex"]), self.cli("doctor"))
        self.assertEqual(files(self.home), before)

    def test_backup_and_exact_rule_round_trip(self):
        original = "# Existing rules\r\n保留原文".encode("utf-8")
        self.rules.write_bytes(original)
        self.cli("install", "--with-rules")
        merged = self.rules.read_bytes()
        self.assertTrue(merged.startswith(original))
        expected = RULE_BLOCK.read_bytes().strip().replace(b"\r\n", b"\n")
        self.assertIn(expected, merged.replace(b"\r\n", b"\n"))
        self.assertIn(original, files(self.home).values(), "Missing backup of original rules")
        self.cli("install", "--with-rules")
        self.assertEqual(self.rules.read_bytes(), merged)
        self.cli("uninstall")
        self.assertEqual(self.rules.read_bytes(), original)

    def test_user_edits_after_managed_block_survive(self):
        original = b"# My preferences\n"
        extra = b"\n# Added after install\nKeep this too.\n"
        self.rules.write_bytes(original)
        self.cli("install", "--with-rules")
        self.assertIn(b"product-ui-design:begin", self.rules.read_bytes())
        with self.rules.open("ab") as out:
            out.write(extra)
        self.cli("uninstall")
        self.assertEqual(self.rules.read_bytes(), original + extra)

    def test_nonempty_override_is_the_active_file(self):
        override = self.codex / "AGENTS.override.md"
        self.rules.write_bytes(b"Ordinary rules\n")
        override.write_bytes(b"Override rules\n")
        self.cli("install", "--with-rules")
        self.assertEqual(self.rules.read_bytes(), b"Ordinary rules\n")
        self.assertIn(b"product-ui-design:begin", override.read_bytes())
        self.cli("uninstall")
        self.assertEqual(override.read_bytes(), b"Override rules\n")
        self.assertEqual(self.rules.read_bytes(), b"Ordinary rules\n")

    def test_unmanaged_skill_cannot_be_replaced_or_deleted(self):
        target = self.targets["claude"]
        target.mkdir(parents=True)
        (target / "SKILL.md").write_bytes(b"Personal copy\n")
        before = files(self.home)
        self.cli("install", "--agent", "all", "--with-rules", success=False)
        self.assertEqual(files(self.home), before)
        self.cli("uninstall", "--agent", "claude", success=False)
        self.assertEqual(files(self.home), before)

    def test_legacy_codex_install_blocks_new_copy(self):
        legacy = self.codex / "skills" / SKILL
        legacy.mkdir(parents=True)
        (legacy / "SKILL.md").write_bytes(b"Legacy copy\n")
        self.cli("install", "--with-rules", success=False)
        self.assertEqual((legacy / "SKILL.md").read_bytes(), b"Legacy copy\n")
        self.assertFalse(self.targets["codex"].exists())
        self.assertFalse(self.rules.exists())

    def test_local_edits_block_update_and_uninstall(self):
        self.cli("install", "--with-rules")
        target = self.targets["codex"]
        with (target / "SKILL.md").open("ab") as out:
            out.write(b"\nLocal changes\n")
        before = files(target)
        merged = self.rules.read_bytes()
        for command in (("update", "--local"), ("uninstall",)):
            with self.subTest(command=command):
                self.cli(*command, success=False)
                self.assertEqual(files(target), before)
                self.assertEqual(self.rules.read_bytes(), merged)

    def test_modified_rule_block_is_protected(self):
        self.cli("install", "--with-rules")
        marker = b"<!-- product-ui-design:begin -->"
        merged = self.rules.read_bytes()
        self.assertIn(marker, merged)
        self.rules.write_bytes(merged.replace(marker, marker + b"\nEdited by user"))
        before = files(self.home)
        for command in (("update", "--local"), ("uninstall",)):
            with self.subTest(command=command):
                self.cli(*command, success=False)
                self.assertEqual(files(self.home), before)

    def test_rules_are_opt_in_and_codex_only(self):
        self.cli("install", "--agent", "claude", "--with-rules", success=False)
        self.assertEqual(files(self.home), {})
        self.cli("install", "--agent", "all", "--with-rules")
        self.assertIn(b"product-ui-design:begin", self.rules.read_bytes())
        self.assertFalse((self.home / ".claude" / "CLAUDE.md").exists())
        self.assertFalse((self.home / ".gemini" / "GEMINI.md").exists())
        self.cli("uninstall", "--agent", "all")
        self.assertFalse(self.rules.exists())

    def test_unknown_and_detection_only_add_ons_are_rejected(self):
        for name in ("no-such-product-ui-addon", "imagegen"):
            with self.subTest(name=name):
                self.cli("add", name, success=False)
                self.assertEqual(files(self.home), {})


if __name__ == "__main__":
    unittest.main()
