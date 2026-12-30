"""Exercise a copy-only install from the actual release builder in disposable homes."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
import zipfile

import test_manager as manager


class PortableTests(unittest.TestCase):
    def setUp(self):
        # Share the offline subprocess guard and isolated host paths with the CLI tests.
        self.host = manager.ManagerTests()
        self.addCleanup(self.host.doCleanups)
        self.host.setUp()
        self.archive = self.host.sandbox / "product-ui-design-skill.zip"
        result = subprocess.run(
            [sys.executable, "-B", str(manager.ROOT / "tools/build_skill.py"), str(self.archive)],
            env=self.host.env, cwd=self.host.sandbox, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout)
        self.folder = self.host.sandbox / manager.SKILL
        with zipfile.ZipFile(self.archive) as package:
            names = package.namelist()
            self.assertEqual(len(names), len(set(names)))
            self.assertTrue(all(p.startswith(manager.SKILL + "/") and ".." not in Path(p).parts for p in names))
            package.extractall(self.host.sandbox)

    def test_single_entry_and_licensed_guides(self):
        self.host.assert_installed(self.folder)
        self.assertEqual((self.folder / "LICENSE").read_text(encoding="utf-8"),
                         (manager.ROOT / "LICENSE").read_text(encoding="utf-8"))
        receipt = json.loads((self.folder / manager.RECEIPT).read_bytes())
        self.assertEqual(set(receipt), {"name", "agent", "version", "files", "guides"})
        self.assertEqual(receipt["agent"], "portable")
        self.assertEqual(receipt["files"], manager.file_hashes(self.folder))
        self.assertEqual(len(receipt["guides"]), 30)
        for specialist in receipt["guides"]:
            guide = self.folder / "specialists" / specialist
            for filename in ("GUIDE.md", "LICENSE"):
                self.assertTrue((guide / filename).read_bytes(), guide)

    def test_copy_verify_reinstall_update_and_remove(self):
        host = self.host
        host.rules.write_bytes(b"Personal global instructions\r\n")
        for path in host.targets.values():
            shutil.copytree(self.folder, path)
        before = manager.snapshot(host.home)
        host.cli("verify", "--agent", "all")
        host.cli("install", "--agent", "all", "--verify")
        self.assertEqual(manager.snapshot(host.home), before)
        host.cli("update", "--agent", "all", "--local", "--verify")
        for agent, path in host.targets.items():
            self.assertEqual(json.loads((path / manager.RECEIPT).read_bytes())["agent"], agent)
        host.cli("uninstall", "--agent", "all")
        self.assertFalse(any(path.exists() for path in host.targets.values()))
        self.assertEqual(host.rules.read_bytes(), b"Personal global instructions\r\n")


if __name__ == "__main__":
    unittest.main()
