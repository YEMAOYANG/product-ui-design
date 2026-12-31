"""Check the real installer's post-verification decision in offline, disposable profiles."""
import json
import unittest

import test_manager as manager


TAG = "v" + (manager.ROOT / "VERSION").read_text(encoding="utf-8").strip()
STATUS = "[codex] enhanced-trigger="
QUESTION = "是否开启增强自动触发？"
QUESTION_EN = "Enable enhanced automatic selection for UI tasks?"
VERIFIED = "[codex] Verified 1/1 skill and 30/30 internal guides on disk."
BLOCK = manager.RULE_BLOCK.read_text(encoding="utf-8").strip()


class InstallPromptTests(unittest.TestCase):
    def setUp(self):
        self.host = manager.ManagerTests()
        self.addCleanup(self.host.doCleanups)
        self.host.setUp()
        self.cli = self.host.cli
        self.core = self.host.targets["codex"]

    def assert_quiet(self, output):
        self.assertNotIn(STATUS + "ask", output)
        self.assertNotIn(QUESTION, output)
        self.assertNotIn(QUESTION_EN, output)
        self.assertNotIn("推荐开启增强自动触发", output)

    def assert_offer(self, output, path):
        self.assertIn(VERIFIED, output)
        self.assertEqual(output.count(STATUS + "ask"), 1, output)
        self.assertEqual(output.count(QUESTION), 1, output)
        self.assertEqual(output.count(QUESTION_EN), 1, output)
        self.assertLess(output.index(VERIFIED), output.index(STATUS + "ask"))
        offer = output.split(STATUS + "ask", 1)[1]
        operation = "末尾追加 / Append only to" if path.exists() else "新建 / Create"
        self.assertIn(f"{operation} → {path}\n{BLOCK}\n", offer)
        self.assertEqual(offer.count(BLOCK), 1)
        for phrase in (
            "推荐开启增强自动触发", "多个设计或动效技能", "跨项目", "自然语言", f"优先选用 {manager.SKILL}",
            "先备份已有文件", "仅在末尾追加", "完整保留原文和顺序", "文件不存在时才新建",
            "只移除本工具添加且未改动的托管段", "明确同意", "路径、操作和原文与预览一致", "拒绝或未答复就保持现状",
            "recommend enabling", "several design or motion skills", "across projects", f"prioritize {manager.SKILL}",
            "backs up", "appends only", "original text in order", "only if missing", "unchanged section",
            "explicit consent", "matching preview", "no reply means no change",
        ):
            self.assertIn(phrase, offer)
        self.assertTrue(offer.rstrip().endswith(
            QUESTION_EN + " Choose Enable (recommended) or Not now.\n"
            + QUESTION + "可选「开启（推荐）」或「暂不开启」。"
        ), output)
        self.assertNotIn("rules", json.loads((self.core / manager.RECEIPT).read_bytes()))

    def test_new_codex_asks_once_only_after_verifying_and_does_not_create_rules(self):
        personal = self.core.parent / "animate"
        manager.personal_copy(personal, "animate")
        before = manager.snapshot(self.host.home)
        args = ("install", "--agent", "codex", "--release-tag", TAG)
        preview = self.cli(*args, "--dry-run")
        self.assert_quiet(preview)
        self.assertIn(f"/blob/{TAG}/INSTALL.md", preview)
        self.assertIn("31 skills", preview)
        self.assertEqual(manager.snapshot(self.host.home), before)
        self.assert_offer(self.cli(*args, "--verify"), self.host.rules)
        installed = manager.snapshot(self.host.home)
        prefix = self.core.relative_to(self.host.home)
        self.assertEqual({p: v for p, v in installed.items() if p != prefix and prefix not in p.parents}, before)
        for cmd in (("install", "--verify"), ("verify",), ("update", "--local", "--verify")):
            with self.subTest(cmd=cmd):
                self.assert_quiet(self.cli(*cmd))
                self.assertEqual(manager.snapshot(self.host.home), installed)

    def test_offer_uses_active_override_and_never_prints_private_preferences(self):
        override = self.host.codex / "AGENTS.override.md"
        self.host.rules.write_bytes(b"Existing inactive product-ui-design rule")
        override.write_bytes(b"PRIVATE_USER_TEXT\r\n")
        before = manager.snapshot(self.host.codex)
        output = self.cli("install", "--verify")
        self.assert_offer(output, override)
        self.assertNotIn("PRIVATE_USER_TEXT", output)
        self.assertEqual(manager.snapshot(self.host.codex), before)

    def test_empty_file_is_an_append_target_not_a_new_file(self):
        self.host.rules.touch()
        before = manager.snapshot(self.host.codex)
        self.assert_offer(self.cli("install", "--verify"), self.host.rules)
        self.assertEqual(manager.snapshot(self.host.codex), before)

    def test_adding_other_clients_after_codex_does_not_repeat_the_question(self):
        self.assert_offer(self.cli("install"), self.host.rules)
        self.assert_quiet(self.cli("install", "--agent", "all", "--verify"))
        self.assertFalse(self.host.rules.exists())

    def test_batch_waits_for_all_the_checks_and_explicit_consent(self):
        self.host.rules.write_bytes(b"Personal instructions\n")
        before = manager.snapshot(self.host.codex)
        output = self.cli("install", "--agent", "all", "--verify")
        self.assert_offer(output, self.host.rules)
        self.assertGreater(output.index(STATUS + "ask"), output.rindex("Verified 1/1"))
        self.assertEqual(manager.snapshot(self.host.codex), before)
        preview = self.cli("install", "--with-rules", "--dry-run")
        self.assert_quiet(preview)
        self.assertIn(f"append only to {self.host.rules}", preview)
        self.assertIn(BLOCK, preview)
        self.assertEqual(manager.snapshot(self.host.codex), before)
        self.assert_quiet(self.cli("install", "--with-rules", "--verify"))
        contents = self.host.rules.read_bytes()
        self.assertTrue(contents.startswith(b"Personal instructions\n"))
        self.assertEqual(contents.count(b"product-ui-design:begin"), 1)
        backups = self.host.home / ".product-ui-design/backups"
        self.assertEqual([f.read_bytes() for f in backups.glob("*/AGENTS.md")], [b"Personal instructions\n"])

    def test_uppercase_personal_opt_out_does_not_count_as_enabled(self):
        self.host.rules.write_bytes(b"Please do not use Product-UI-Design.")
        output = self.cli("install", "--verify")
        self.assert_quiet(output)
        self.assertIn(STATUS + "personal", output)
        self.assertNotIn(STATUS + "enabled", output)

    def test_personal_guidance_is_preserved_without_taking_ownership(self):
        self.host.rules.write_bytes(b"Prefer product-ui-design for UI work.")
        before = manager.snapshot(self.host.codex)
        output = self.cli("install", "--verify")
        self.assert_quiet(output)
        self.assertIn(STATUS + "personal", output)
        self.assertNotIn("rules", json.loads((self.core / manager.RECEIPT).read_bytes()))
        self.assertEqual(manager.snapshot(self.host.codex), before)

    def test_undecodable_global_file_does_not_block_a_normal_install(self):
        self.host.rules.write_bytes(b"\xff\xfeP\x00")
        before = manager.snapshot(self.host.codex)
        output = self.cli("install", "--verify")
        self.assertIn(VERIFIED, output)
        self.assertIn(STATUS + "unknown", output)
        self.assert_quiet(output)
        self.assertEqual(manager.snapshot(self.host.codex), before)

    def test_explicit_opt_out_is_silent_and_cannot_be_combined_with_enabling(self):
        self.host.rules.write_bytes(b"Keep personal instructions.")
        before = manager.snapshot(self.host.codex)
        self.host.assert_blocked(("install", "--no-trigger-prompt", "--with-rules", "--verify"))
        output = self.cli("install", "--no-trigger-prompt", "--verify")
        self.assertIn(VERIFIED, output)
        self.assert_quiet(output)
        self.assertEqual(manager.snapshot(self.host.codex), before)
        self.assertNotIn("rules", json.loads((self.core / manager.RECEIPT).read_bytes()))

    def test_managed_guidance_and_disabling_never_prompt_again(self):
        self.host.rules.write_bytes(b"User preferences")
        output = self.cli("install", "--with-rules", "--verify")
        self.assertIn(STATUS + "enabled", output)
        self.assert_quiet(output)
        before = manager.snapshot(self.host.home)
        repeated = self.cli("install", "--verify")
        self.assertIn(STATUS + "enabled", repeated)
        self.assert_quiet(repeated)
        self.assertEqual(manager.snapshot(self.host.home), before)
        self.assert_quiet(self.cli("disable-rules", "--verify"))
        self.assert_quiet(self.cli("install", "--verify"))
        self.assertEqual(self.host.rules.read_bytes(), b"User preferences")

    def test_other_clients_and_existing_portable_copy_do_not_offer_a_codex_change(self):
        for agent in ("claude", "antigravity"):
            output = self.cli("install", "--agent", agent, "--verify")
            self.assert_quiet(output)
            self.assertNotIn(STATUS, output)
        self.cli("install", "--no-trigger-prompt", "--verify")
        self.host.change_receipt(self.core, agent="portable")
        before = manager.snapshot(self.host.home)
        self.assert_quiet(self.cli("verify"))
        self.assert_quiet(self.cli("install", "--verify"))
        self.assertEqual(manager.snapshot(self.host.home), before)

    def test_disabled_or_failed_verification_never_offers_a_global_change(self):
        path = json.dumps(str(self.core / "SKILL.md"))
        settings = self.host.codex / "config.toml"
        settings.write_text(f"[[skills.config]]\npath = {path}\nenabled = false\n", encoding="utf-8")
        before = manager.snapshot(self.host.codex)
        output = self.cli("install", "--verify", success=False)
        self.assertIn("disabled in Codex", output)
        self.assert_quiet(output)
        self.assertEqual(manager.snapshot(self.host.codex), before)

    def test_release_mismatch_stops_before_preview_or_write(self):
        self.host.rules.write_bytes(b"Existing preferences")
        before = manager.snapshot(self.host.home)
        for tag in ("v3.3.0", "v999.0.0", "latest"):
            for mode in ("--dry-run", "--verify"):
                with self.subTest(tag=tag, mode=mode):
                    output = self.cli("install", "--release-tag", tag, mode, success=False)
                    self.assert_quiet(output)
                    self.assertEqual(manager.snapshot(self.host.home), before)


if __name__ == "__main__":
    unittest.main()
