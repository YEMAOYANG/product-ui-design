"""Exercise the offline CLI in disposable homes, including conflicts and recovery."""
import json
import hashlib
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
RECEIPT = Path(".product-ui-design.json")
CATALOG = json.loads((ROOT / "tools/catalog.json").read_text(encoding="utf-8"))
BUNDLED = [name for name, item in CATALOG.items() if "guide" in item]

# Keep even negative tests offline. Optionally fail one destination rename to
# exercise rollback after preceding copies have already been placed.
RUN_CLI = """
import os, runpy, sys
def guard(event, args):
    if event == "builtins.input":
        raise RuntimeError("A non-interactive installer cannot ask via stdin")
    if (event == "open" and os.environ.get("RULE_FILE_ONLY") and isinstance(args[0], str)
            and os.path.dirname(args[0]) == os.environ["CODEX_HOME"] and args[2] & os.O_CREAT):
        raise PermissionError("Only the existing rule file is writable")
    if event in ("socket.connect", "socket.getaddrinfo", "urllib.Request"):
        raise RuntimeError("Unexpected network operation in manager test")
    if event == "os.rename" and args[1] == os.environ.get("FAIL_ON_RENAME"):
        del os.environ["FAIL_ON_RENAME"]
        raise OSError("Test destination unavailable")
sys.addaudithook(guard)
sys.argv.pop(0)
sys.path.insert(0, os.path.dirname(sys.argv[0]))
runpy.run_path(sys.argv[0], run_name="__main__")
"""


def files(directory):
    return {p.relative_to(directory): p.read_bytes()
            for p in directory.rglob("*") if p.is_file()}


def file_hashes(directory):
    return {p.as_posix(): hashlib.sha256(data).hexdigest()
            for p, data in files(directory).items() if p != RECEIPT}


def snapshot(directory):
    """Check all contents and detect rewrites, new directories and archived copies."""
    return {p.relative_to(directory): (p.stat().st_mtime_ns, hashlib.sha256(p.read_bytes()).digest())
            if p.is_file() else None for p in directory.rglob("*")}


def personal_copy(directory, name):
    directory.mkdir(parents=True)
    (directory / "SKILL.md").write_bytes(
        f'---\r\nname: "{name}"\r\ndescription: My version\r\n---\r\n保留原件'.encode())
    (directory / "notes.txt").write_bytes(b"Personal notes\x00\n")
    return files(directory)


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

    def cli(self, *args, success=True, fail_on_rename=None):
        if args[0] == "update":
            self.assertIn("--local", args, "Network updates are forbidden in these tests")
        env = self.env.copy()
        if fail_on_rename:
            env["FAIL_ON_RENAME"] = str(fail_on_rename)
        result = subprocess.run(
            [sys.executable, "-B", "-c", RUN_CLI, str(ROOT / "tools" / "manage.py"), *args],
            cwd=self.sandbox, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", timeout=30,
        )
        detail = f"{args} exited with {result.returncode}\n{result.stdout}"
        self.assertNotIn("Traceback (most recent call last)", result.stdout, detail)
        self.assertEqual(result.returncode == 0, success, detail)
        return result.stdout

    def assert_installed(self, target, name=SKILL):
        actual = files(target)
        self.assertIn(RECEIPT, actual.keys(), target)
        receipt = json.loads(actual.pop(RECEIPT))
        self.assertEqual(receipt["name"], name)
        expected = files(SOURCE if name == SKILL else ROOT / "companions" / name)
        if name == SKILL:
            self.assertEqual(set(receipt["guides"]), set(BUNDLED))
            for specialist in BUNDLED:
                for relative, content in files(ROOT / "companions" / specialist).items():
                    if relative.name == "SKILL.md":
                        relative = relative.with_name("GUIDE.md")
                    expected[Path("specialists") / specialist / relative] = content
            self.assertEqual(list(target.rglob("SKILL.md")), [target / "SKILL.md"])
        else:
            self.assertTrue(receipt["standalone"])
        self.assertIn(Path("SKILL.md"), expected.keys(), target)
        self.assertEqual(actual.keys(), expected.keys(), target)
        for path, content in expected.items():
            self.assertEqual(actual[path], content, target / path)

    def assert_suite(self, target):
        self.assertTrue(BUNDLED, "The full edition needs bundled skills")
        self.assertEqual({d.name for d in target.parent.iterdir()}, {SKILL})
        self.assert_installed(target)

    def assert_blocked(self, *commands):
        before = snapshot(self.home)
        for command in commands:
            with self.subTest(command=command):
                self.cli(*command, success=False)
                self.assertEqual(snapshot(self.home), before)

    def change_receipt(self, folder, **attrs):
        path = folder / RECEIPT
        receipt = json.loads(path.read_bytes())
        receipt.update(attrs)
        path.write_text(json.dumps(receipt), encoding="utf-8")

    def test_runtime_files_do_not_block_uninstall_or_hide_edits(self):
        self.cli("add", "ui-ux-pro-max")
        target = self.targets["codex"].parent / "ui-ux-pro-max"
        cache = target / "scripts" / "__pycache__"
        cache.mkdir(exist_ok=True)
        (cache / "core.cpython-312.pyc").write_bytes(b"compiled")
        (target / ".DS_Store").write_bytes(b"Finder")
        (target / "Thumbs.db").write_bytes(b"Explorer")
        note = cache / "notes.md"
        note.write_bytes(b"keep")
        self.cli("remove", "ui-ux-pro-max", success=False)
        self.assertEqual(note.read_bytes(), b"keep")
        note.rename(self.home / "notes.md")
        self.cli("remove", "ui-ux-pro-max")
        self.assertFalse(target.exists())

    def test_all_hosts_install_reinstall_update_and_uninstall(self):
        taste = self.home / ".product-ui-design/TASTE.md"
        taste.parent.mkdir()
        taste.write_bytes(b"Personal notes\r\n")
        for command in (("install",), ("install",), ("update", "--local")):
            result = self.cli(*command, "--agent", "all", "--verify")
            self.assertEqual(taste.read_bytes(), b"Personal notes\r\n")
            self.assertEqual(result.count("Verified 1/1 skill and 30/30 internal guides on disk."), 3)
            for host, target in self.targets.items():
                with self.subTest(command=command, host=host):
                    self.assert_suite(target)
            self.assertFalse(self.rules.exists())
            self.assertFalse((self.home / ".claude" / "CLAUDE.md").exists())
            self.assertFalse((self.home / ".gemini" / "GEMINI.md").exists())

        self.cli("uninstall", "--agent", "all")
        self.assertEqual(taste.read_bytes(), b"Personal notes\r\n")
        for target in self.targets.values():
            for name in [SKILL, *BUNDLED]:
                self.assertFalse((target.parent / name).exists(), name)
        before = files(self.home)
        self.cli("uninstall", "--agent", "all")
        self.assertEqual(files(self.home), before)

    def test_agent_install_and_read_only_verification(self):
        before = files(self.home)
        self.assertIn("0/1 skill and 0/30", self.cli("verify", success=False))
        self.cli("install", "--dry-run", "--verify", success=False)
        self.assertEqual(files(self.home), before)
        output = self.cli("install", "--agent", "codex", "--with-rules", "--verify")
        self.assertIn("[codex] Verified 1/1 skill and 30/30", output)
        installed = files(self.home)
        self.cli("verify", "--agent", "codex", "--with-rules")
        self.assertEqual(files(self.home), installed)
        self.rules.write_bytes(b"Edited")
        self.assertIn("rule block", self.cli("verify", "--with-rules", success=False))
        self.assertEqual(self.rules.read_bytes(), b"Edited")

    def test_verify_finds_partial_install_edits_duplicates_and_bad_receipts(self):
        self.cli("install")
        core = self.targets["codex"]
        root = core / "specialists"
        (root / "animate" / "GUIDE.md").rename(self.home / "saved.md")
        (root / "adapt" / "LICENSE").write_bytes(b"changed")
        (root / "clarify" / "SKILL.md").write_bytes(b"unexpected")
        before = files(self.home)
        output = self.cli("verify", success=False)
        for issue in ("animate/GUIDE.md", "adapt/LICENSE", "clarify/SKILL.md", "27/30 internal"):
            self.assertIn(issue, output)
        self.assertEqual(files(self.home), before)
        (core / RECEIPT).write_bytes(b"[]")
        self.assertIn("Receipt", self.cli("verify", success=False))
        personal_copy(self.codex / "skills" / SKILL, SKILL)
        self.assertIn("duplicate", self.cli("verify", success=False))

    def test_verify_respects_disabled_skills(self):
        target = self.targets["codex"] / "SKILL.md"
        settings = self.codex / "config.toml"
        original = f"[[skills.config]]\npath = '{target}'\nenabled = false\n".encode()
        settings.write_bytes(original)
        self.assertIn("disabled in Codex", self.cli("install", "--verify", success=False))
        self.assertTrue(target.exists())
        self.assertEqual(settings.read_bytes(), original)
        self.assertIn("disabled in Codex", self.cli("verify", success=False))

    def test_default_agent_and_read_only_doctor(self):
        self.cli("install")
        self.assert_suite(self.targets["codex"])
        self.assertFalse(self.targets["claude"].exists())
        self.assertFalse(self.targets["antigravity"].exists())
        before = files(self.home)
        output = self.cli("doctor")
        self.assertIn(str(self.targets["codex"]), output)
        self.assertIn("animate: internal guide", output)
        self.assertEqual(files(self.home), before)

    def test_default_install_preserves_all_existing_client_settings_and_is_idempotent(self):
        instructions = [self.rules, self.codex / "AGENTS.override.md", self.codex / "config.toml",
                        self.home / ".claude/CLAUDE.md", self.home / ".gemini/GEMINI.md"]
        for path in instructions:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(b"\xef\xbb\xbf# Personal settings\r\n")
        personal = self.targets["codex"].parent / "animate"
        personal_copy(personal, "animate")
        before = snapshot(self.home)
        self.cli("install", "--agent", "all", "--verify")
        after = snapshot(self.home)
        self.assertEqual({path: after[path] for path in before}, before)
        self.assertFalse((self.home / ".product-ui-design").exists())
        self.cli("install", "--agent", "all", "--verify")
        self.assertEqual(snapshot(self.home), after)

    def test_existing_install_can_opt_in_and_back_out_without_losing_surrounding_rules(self):
        override = self.codex / "AGENTS.override.md"
        original = "# Keep my rules\r\n个人偏好".encode()
        override.write_bytes(original)
        self.cli("install", "--verify")
        before = snapshot(self.home)
        inode = override.stat().st_ino
        skill_inode = (self.targets["codex"] / "SKILL.md").stat().st_ino
        preview = self.cli("install", "--with-rules", "--dry-run")
        self.assertIn(str(override), preview)
        self.assertIn("append only", preview)
        self.assertIn(RULE_BLOCK.read_text(encoding="utf-8").strip(), preview)
        self.assertEqual(snapshot(self.home), before)
        self.cli("install", "--with-rules", "--verify")
        self.assertEqual(override.stat().st_ino, inode)
        self.assertEqual((self.targets["codex"] / "SKILL.md").stat().st_ino, skill_inode)
        block = RULE_BLOCK.read_text(encoding="utf-8").strip().replace("\n", "\r\n").encode()
        self.assertEqual(override.read_bytes(), original + b"\r\n\r\n" + block + b"\r\n")
        self.assertEqual(override.read_bytes().count(b"product-ui-design:begin"), 1)
        with override.open("ab") as out:
            out.write(b"\r\n# Keep later changes too\r\n")
        before = snapshot(self.home)
        self.cli("install", "--with-rules", "--verify")
        self.cli("install", "--verify")
        self.assertIn(str(override), self.cli("disable-rules", "--dry-run"))
        self.assertEqual(snapshot(self.home), before)
        self.cli("disable-rules", "--verify")
        self.assert_installed(self.targets["codex"])
        self.assertNotIn("rules", json.loads((self.targets["codex"] / RECEIPT).read_bytes()))
        self.assertEqual(override.read_bytes(), original + b"\r\n# Keep later changes too\r\n")
        self.assertFalse(self.rules.exists())
        self.cli("uninstall")
        self.assertEqual(override.read_bytes(), original + b"\r\n# Keep later changes too\r\n")

    def test_same_name_personal_rule_stays_personal(self):
        original = b"Please use product-ui-design when appropriate.\r\n"
        self.rules.write_bytes(original)
        self.cli("install", "--with-rules")
        self.assertNotIn("rules", json.loads((self.targets["codex"] / RECEIPT).read_bytes()))
        self.assertEqual(self.rules.read_bytes(), original)
        self.cli("uninstall")
        self.assertEqual(self.rules.read_bytes(), original)

    def test_manual_v3_update_preserves_previous_rule_bytes_and_receipt(self):
        core = self.targets["codex"]
        self.cli("install")
        old_block = "\r\n\r\n<!-- product-ui-design:begin -->\r\nEarlier routing policy\r\n<!-- product-ui-design:end -->\r\n"
        rules = dict(created=False, prefix="\r\n\r\n", block=old_block, file=str(self.rules))
        self.rules.write_bytes(("Local settings" + old_block + "Keep").encode())
        old_rules = (self.rules.read_bytes(), self.rules.stat().st_mtime_ns)
        (core / "SKILL.md").write_bytes(b"---\nname: product-ui-design\n---\nolder release\n")
        self.change_receipt(core, version="3.2.0", files=file_hashes(core), rules=rules)
        self.assert_blocked(("install",), ("install", "--with-rules"))
        self.cli("update", "--local", "--verify")
        self.assert_suite(core)
        self.cli("install", "--with-rules", "--verify")
        self.cli("verify", "--with-rules")
        self.assertEqual(json.loads((core / RECEIPT).read_bytes())["rules"], rules)
        self.assertEqual((self.rules.read_bytes(), self.rules.stat().st_mtime_ns), old_rules)
        self.cli("disable-rules", "--verify")
        self.assertEqual(self.rules.read_bytes(), b"Local settingsKeep")

    def test_never_downgrade_or_reinstall_same_version_with_different_contents(self):
        core = self.targets["codex"]
        self.cli("install")
        (core / "notes.txt").write_bytes(b"Recorded but different build")
        self.change_receipt(core, files=file_hashes(core))
        self.assert_blocked(("install",), ("install", "--with-rules"), ("update", "--local"))
        self.change_receipt(core, version="999.0.0")
        self.assert_blocked(("install",), ("update", "--local"))

    def test_managed_plus_personal_copy_never_archived(self):
        self.cli("install")
        personal_copy(self.codex / "skills" / (SKILL + "-1.0.0"), SKILL)
        self.assert_blocked(("install",), ("update", "--local"), ("install", "--with-rules"))

    def test_another_folder_with_the_same_declared_name_is_a_conflict(self):
        personal_copy(self.targets["codex"].parent / "my-ui-kit", SKILL)
        self.assert_blocked(("install",), ("install", "--agent", "all", "--with-rules"))

    def test_linked_global_file_blocks_only_the_optional_enhancement(self):
        original = self.home / "personal.md"
        original.write_bytes(b"Keep this linked file")
        os.link(original, self.rules)
        self.cli("install", "--verify")
        self.assert_blocked(("install", "--with-rules"))
        self.assertEqual(original.read_bytes(), b"Keep this linked file")
        self.assertTrue(self.rules.samefile(original))

    def test_file_only_permission_can_undo_an_exact_append(self):
        original = "保留我的规则\r\n第二行".encode()
        self.rules.write_bytes(original)
        self.env["RULE_FILE_ONLY"] = "1"
        self.cli("install", "--with-rules", "--verify")
        self.assertTrue(self.rules.read_bytes().startswith(original))
        inode = self.rules.stat().st_ino
        self.cli("disable-rules", "--verify")
        self.assertEqual(self.rules.read_bytes(), original)
        self.assertEqual(self.rules.stat().st_ino, inode)
        self.assert_installed(self.targets["codex"])

    def test_file_only_permission_preserves_edits_after_managed_section(self):
        self.rules.write_bytes(b"Personal")
        self.cli("install", "--with-rules", "--verify")
        with self.rules.open("ab") as stream:
            stream.write(b"Later text")
        before = self.rules.read_bytes()
        target = self.targets["codex"]
        installed = files(target)
        self.env["RULE_FILE_ONLY"] = "1"
        self.assertIn("requires write access", self.cli("disable-rules", "--verify", success=False))
        self.assertEqual(self.rules.read_bytes(), before)
        self.assertEqual(files(target), installed)
        self.cli("verify", "--with-rules")

    def test_disabling_never_leaves_a_partial_update_on_failure(self):
        self.rules.write_bytes(b"Original preferences")
        self.cli("install", "--with-rules")
        target = self.targets["codex"]
        before, original = files(target), self.rules.read_bytes()
        failed = self.cli("disable-rules", "--verify", success=False, fail_on_rename=self.rules)
        self.assertIn("Test destination unavailable", failed)
        self.assertEqual(files(target), before)
        self.assertEqual(self.rules.read_bytes(), original)
        self.cli("verify", "--with-rules")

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

    def test_invalid_unmanaged_skill_cannot_be_replaced_or_deleted(self):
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

    def test_local_edits_block_update_install_and_uninstall(self):
        self.cli("install", "--with-rules")
        target = self.targets["codex"]
        with (target / "SKILL.md").open("ab") as out:
            out.write(b"\nLocal changes\n")
        before = files(target)
        merged = self.rules.read_bytes()
        for cmd in (("uninstall",), ("update", "--local"), ("install",)):
            self.assertIn("Local edits", self.cli(*cmd, success=False))
        self.assertEqual(files(target), before)
        self.assertEqual(self.rules.read_bytes(), merged)
        (target / "SKILL.md").write_bytes((SOURCE / "SKILL.md").read_bytes())
        self.cli("update", "--local")
        self.assert_installed(target)
        self.assertEqual(self.rules.read_bytes(), merged)
        self.cli("uninstall")
        self.assertFalse(target.exists())
        self.assertFalse(self.rules.exists())

    def test_modified_rule_block_is_protected(self):
        self.cli("install", "--with-rules")
        marker = b"<!-- product-ui-design:begin -->"
        merged = self.rules.read_bytes()
        self.assertIn(marker, merged)
        self.rules.write_bytes(merged.replace(marker, marker + b"\nEdited by user"))
        before = files(self.home)
        for command in (("install",), ("update", "--local"), ("uninstall",), ("disable-rules",)):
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

    def test_existing_skill_is_never_taken_over_and_its_scripts_never_run(self):
        target = self.targets["codex"]
        personal_copy(target, SKILL)
        sentinel = self.sandbox / "unexpected-script-execution"
        script = f"from pathlib import Path\nPath({str(sentinel)!r}).touch()\n"
        (target / "scripts").mkdir()
        for path in (target / "install.py", target / "scripts" / "setup.py"):
            path.write_text(script, encoding="utf-8")
        self.assert_blocked(("install",), ("install", "--with-rules"), ("update", "--local"),
                            ("migrate",), ("install", "--agent", "all", "--verify"))
        self.assertFalse(sentinel.exists())

    def test_previous_replacements_can_still_restore_the_originals(self):
        core = self.targets["codex"]
        self.cli("install")
        self.cli("add", "animate")
        originals = {}
        for index, target in enumerate([core, core.parent / "animate"]):
            key = f"20250102T030405Z-012345abcdef/{index}"
            saved = self.home / ".product-ui-design/backups" / key
            originals[target] = personal_copy(saved, target.name)
            digest = hashlib.sha256(json.dumps(file_hashes(saved), sort_keys=True).encode()).hexdigest()
            self.change_receipt(target, original=dict(key=key, dest=str(target), digest=digest))
        self.cli("update", "--local", "--verify")
        self.cli("uninstall")
        self.assert_installed(core.parent / "animate", "animate")
        self.cli("remove", "animate")
        for path, original in originals.items():
            self.assertEqual(files(path), original)

    def test_personal_copies_in_legacy_and_versioned_folders_are_preserved(self):
        core = self.codex / "skills" / SKILL
        target = self.targets["codex"]
        name = BUNDLED[0]
        versioned = target.parent / (name + "-0.1.0")
        originals = {core: personal_copy(core, SKILL), versioned: personal_copy(versioned, name)}
        self.assert_blocked(("install",), ("update", "--local"), ("add", name))
        self.assertFalse(target.exists())
        self.assertFalse((target.parent / name).exists())
        for path, content in originals.items():
            self.assertEqual(files(path), content)

    def test_unrelated_duplicates_untouched_even_when_explicitly_adding(self):
        name = BUNDLED[0]
        canonical = self.targets["codex"].parent / name
        duplicate = canonical.with_name(name + "-0.1.0")
        original = personal_copy(canonical, name)
        personal_copy(duplicate, name)
        (duplicate / "notes.txt").write_bytes(b"Unique old version")
        previous = files(duplicate)
        self.cli("install")
        self.assertEqual(files(canonical), original)
        self.assertEqual(files(duplicate), previous)
        self.assert_blocked(("add", name))
        self.assertFalse((self.home / ".product-ui-design/backups").exists())
        self.cli("update", "--local")
        self.cli("uninstall")
        self.assertEqual(files(canonical), original)
        self.assertEqual(files(duplicate), previous)

    def test_reject_different_names_and_ambiguous_metadata_before_writing(self):
        target = self.targets["antigravity"].parent / BUNDLED[-1]
        target.mkdir(parents=True)
        name = BUNDLED[-1]
        for text in (None, "---\nname: unrelated-skill\n---\n",
                     f"Body text\n---\nname: {name}\n---\n",
                     f"---\nname: {name}\nname: unrelated-skill\n---\n"):
            with self.subTest(text=text):
                if text is not None:
                    (target / "SKILL.md").write_text(text, encoding="utf-8")
                before = files(self.home)
                self.cli("add", name, "--agent", "all", success=False)
                self.assertEqual(files(self.home), before)
                self.assertFalse(self.targets["codex"].exists())
                self.assertFalse(self.targets["claude"].exists())

    def test_late_batch_failure_rolls_back_preceding_replacements(self):
        core = self.targets["codex"]
        self.cli("install")
        original = files(core)
        self.rules.write_bytes(b"Keep my rules\n")
        last = self.targets["antigravity"]
        output = self.cli("install", "--agent", "all", "--with-rules", success=False, fail_on_rename=last)
        self.assertIn("Test destination unavailable", output)
        self.assertEqual(files(core), original)
        self.assertEqual(list(core.parent.iterdir()), [core])
        self.assertFalse(self.targets["claude"].exists())
        self.assertEqual(self.rules.read_bytes(), b"Keep my rules\n")

    def test_dry_run_does_not_write_rules_skills_or_backups(self):
        personal_copy(self.targets["codex"].parent / "animate", "animate")
        self.rules.write_bytes(b"# Stay unchanged\n")
        before = files(self.home)
        paths = set(self.home.rglob("*"))
        basic = self.cli("install", "--agent", "all", "--dry-run")
        enhanced = self.cli("install", "--agent", "all", "--with-rules", "--dry-run")
        self.assertNotEqual(basic, enhanced)
        self.assertIn(str(self.rules), enhanced)
        for target in self.targets.values():
            self.assertIn(str(target), basic)
            self.assertIn(str(target), enhanced)
        self.assertEqual(files(self.home), before)
        self.assertEqual(set(self.home.rglob("*")), paths)

    def test_missing_files_are_detected_as_edits(self):
        core = self.targets["codex"]
        first, second = BUNDLED[:2]
        self.cli("install")
        (core / "SKILL.md").rename(self.home / "main.md")
        license_path = core / "specialists" / first / "LICENSE"
        license_path.rename(self.home / "license")
        self.cli("remove", second)
        self.assertFalse((core.parent / second).exists())
        before = files(self.home)
        self.assertIn("Local edits", self.cli("update", "--local", success=False))
        self.assertEqual(files(self.home), before)
        (self.home / "main.md").rename(core / "SKILL.md")
        (self.home / "license").rename(license_path)
        self.cli("update", "--local")
        self.assert_suite(core)

    def test_add_and_remove_only_affect_requested_companion(self):
        name = BUNDLED[0]
        core = self.targets["codex"]
        target = core.parent / name
        self.cli("add", name)
        self.assert_installed(target, name)
        self.assertEqual(list(core.parent.iterdir()), [target])
        self.cli("remove", name)
        self.assertFalse(target.exists())
        personal_copy(target, name)
        self.assert_blocked(("add", name))

    def legacy_suite(self):
        """Simulate v2's exact receipts, with and without a pre-bundle original."""
        core = self.targets["codex"]
        directories = [core, core.parent / "adapt", self.codex / "skills/animate-1.0"]
        key = "20250102T030405Z-012345abcdef/2"
        saved = self.home / ".product-ui-design/backups" / key
        personal_copy(saved, "animate")
        block = "\n\n<!-- product-ui-design:begin -->\nold UI rules\n<!-- product-ui-design:end -->\n"
        self.rules.write_bytes(("personal" + block + "keep").encode())
        for name, folder in zip((SKILL, "adapt", "animate"), directories):
            personal_copy(folder, name)
            receipt = dict(name=name, agent="codex", files=file_hashes(folder),
                           version="2.8.0" if name == SKILL else CATALOG[name]["commit"])
            if name == SKILL:
                receipt["companions"] = BUNDLED
                receipt["rules"] = dict(created=False, prefix="\n\n", block=block, file=str(self.rules))
            if name == "animate":
                digest = hashlib.sha256(json.dumps(file_hashes(saved), sort_keys=True).encode()).hexdigest()
                receipt["original"] = dict(key=key, dest=str(folder), digest=digest)
            (folder / RECEIPT).write_text(json.dumps(receipt), encoding="utf-8")
        return *directories, saved

    def test_v2_migration_preserves_personal_standalone_and_rules(self):
        core, owned, replaced, saved = self.legacy_suite()
        self.cli("add", "clarify")
        personal = core.parent / "harden"
        original = personal_copy(personal, "harden")
        before = files(self.home)
        self.assert_blocked(("install",), ("update", "--local"), ("install", "--with-rules"))
        preview = self.cli("migrate", "--dry-run")
        self.assertIn("restore", preview)
        for target in (core, owned, replaced):
            self.assertIn(str(target), preview)
        self.assertEqual(files(self.home), before)
        self.cli("migrate", "--verify")
        self.assert_installed(core)
        self.assertFalse(owned.exists())
        self.assertEqual(files(replaced), files(saved))
        self.assertEqual(files(personal), original)
        self.assertIn("clarify: internal guide; standalone", self.cli("doctor"))
        self.assertEqual(before[self.rules.relative_to(self.home)], self.rules.read_bytes())
        self.cli("install", "--verify")
        self.assertEqual(before[self.rules.relative_to(self.home)], self.rules.read_bytes())
        self.cli("uninstall")
        self.assertEqual(files(replaced), files(saved))
        self.assertEqual(files(personal), original)
        self.assert_installed(core.parent / "clarify", "clarify")
        self.assertEqual(self.rules.read_bytes(), b"personalkeep")

    def test_v2_migration_stops_before_writing_on_edits_or_lost_backup(self):
        core, owned, replaced, saved = self.legacy_suite()
        note = owned / "personal.txt"
        note.write_bytes(b"keep")
        before = files(self.home)
        self.assertIn("Local edits", self.cli("migrate", success=False))
        self.assertEqual(files(self.home), before)
        note.unlink()
        saved.rename(self.home / "moved")
        before = files(self.home)
        self.assertIn("Original backup missing", self.cli("migrate", success=False))
        self.assertEqual(files(self.home), before)

    def test_v2_migration_rolls_back_every_registered_copy(self):
        core, owned, replaced, saved = self.legacy_suite()
        originals = {p: files(p) for p in (core, owned, replaced, saved)}
        rules = self.rules.read_bytes()
        self.assertIn("Test destination unavailable", self.cli("migrate", success=False, fail_on_rename=replaced))
        for path, original in originals.items():
            self.assertEqual(files(path), original)
        self.assertEqual(self.rules.read_bytes(), rules)
        self.cli("migrate", "--verify")
        self.assert_installed(core)
        self.assertEqual(files(replaced), files(saved))

    def test_no_v2_global_install_keys_in_v3_catalog(self):
        # A downloaded release is processed by the user's existing updater.
        # A v2 updater must reject the v3 layout before it touches any destination.
        self.assertEqual(len(BUNDLED), 30)
        self.assertFalse(any("bundle" in entry for entry in CATALOG.values()))


if __name__ == "__main__":
    unittest.main()
