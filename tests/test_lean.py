"""v3 checks on the actual public CLI, internal documents and output artifacts."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from test_design_evidence import example, strict_example, check, ROOT, CORE
import route_skills as routes


class LeanTests(unittest.TestCase):
    def test_static_can_pass_without_motion_and_needs_a_real_render(self):
        record = dict(profile="static", task="Read a contract", business="Compare deadlines",
                      direction="Align old and new dates")
        self.assertEqual(check(record, base=ROOT)["status"], "complete")
        record["review"] = dict(target="Wide desktop", comparison="The baselines match", matches=True)
        for path in (None, "https://somewhere.org/a.png", "../screenshot.jpg", "README.md"):
            record["review"]["image"] = path
            self.assertEqual(check(record, "review", ROOT)["status"], "incomplete")
        record["review"]["image"] = "demos/fidelity/approved.png"
        self.assertEqual(check(record, "review", ROOT)["status"], "complete")
        record["review"]["matches"] = False
        self.assertEqual(check(record, "review", ROOT)["status"], "mismatch")
        record["motion"] = example()["motion"]
        with self.assertRaises(ValueError):
            check(record, base=ROOT)

    def test_focused_saves_routing_work_but_preserves_motion_checks(self):
        for record in (strict_example(), example()):
            record.update(profile="focused", skills=[], visual=[], motion=record["motion"][:1])
            self.assertEqual(check(record, "review", ROOT)["status"], "complete")
            record["review"].pop("middle")
            self.assertEqual(check(record, "review", ROOT)["status"], "incomplete")
            record["motion"][0].pop("seen")
            self.assertEqual(check(record, base=ROOT)["status"], "incomplete")

    def test_example_addresses_fail_both_stages(self):
        doc = (CORE / "references/design-evidence.md").read_text(encoding="utf8")
        record = json.loads(re.search(r"```json\n(.*?)\n```", doc, re.S)[1])
        for stage in ("design", "review"):
            result = check(record, stage, ROOT)
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(result["motion_sources"], 0)

    def test_router_finds_internal_guide_and_reads_only_one_section(self):
        self.assertEqual(routes.choose("component", "preview", []), ["interface-design"])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            guide = root / "specialists/interface-design/GUIDE.md"
            guide.parent.mkdir(parents=True)
            guide.write_text("---\nname: interface-design\n---\n# Topic\n## 第一节\ncontent\n"
                             "```text\n# skipped\n```\n## Next\nPrivate fixture\n", encoding="utf8")
            cmd = [sys.executable, "-B", str(CORE / "scripts/route_skills.py"), "component", "preview",
                   "--root", str(guide.parent.parent), "--only", "interface-design"]
            def run(*flags):
                output = subprocess.check_output(cmd + list(flags), timeout=20)
                return json.loads(output)["interface-design"]
            self.assertEqual(len(run("--outline")["headings"]), 3)
            excerpt = run("--section", "第一节")["text"]
            self.assertIn("content", excerpt)
            self.assertNotIn("Private", excerpt)
            self.assertIn("Private", run("--read")["text"])
            external = root / "host/interface-design/SKILL.md"
            external.parent.mkdir(parents=True)
            external.write_bytes(guide.read_bytes())
            roots = [root / "host", root / "specialists"]
            self.assertEqual(routes.resolve(["interface-design"], roots)["interface-design"], str(external))
            record = example()
            record["skills"][0]["path"] = str(guide)
            self.assertEqual(check(record, base=ROOT)["status"], "complete")

    def test_small_entry_and_reference_links(self):
        main = (CORE / "SKILL.md").read_text(encoding="utf8")
        self.assertLessEqual(len(main), 2500)
        rules = (ROOT / "examples/AGENTS.ui.md").read_text(encoding="utf8")
        self.assertLessEqual(len("\n".join(rules.splitlines()[3:-1])), 350)
        for doc in [CORE / "SKILL.md", *(CORE / "references").glob("*.md")]:
            for link in re.findall(r"\]\(([^():#]+\.md)(?:#[^)]*)?\)", doc.read_text(encoding="utf8")):
                self.assertTrue((doc.parent / link).is_file(), (doc.name, link))
