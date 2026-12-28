"""Exercise release selection and optional downloads entirely in memory."""
import io
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sources


def snapshot(entries):
    sink = io.BytesIO()
    with zipfile.ZipFile(sink, "w") as z:
        for name, data in entries.items():
            info = zipfile.ZipInfo("example-revision/" + name)
            # Preserve raw separators in this fixture even when ZIP creation runs on Windows.
            info.filename = "example-revision/" + name
            info.create_system = 3
            if data is None:
                info.external_attr = (stat.S_IFLNK | 0o777) << 16
            z.writestr(info, data or b"linked")
    return sink.getvalue()


class SourceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)

    def test_optional_selects_one_skill_with_its_license(self):
        data = snapshot({"LICENSE": "MIT", "skills/sample/SKILL.md": "example",
                         "skills/other/run.sh": "ignored", "tools/manage.py": "ignored"})
        item = dict(repo="example/skills", commit="f" * 40, path="skills/sample")
        with patch.object(sources, "fetch", return_value=data) as get:
            target = sources.optional(item, self.path)
            get.assert_called_once_with("https://codeload.github.com/example/skills/zip/" + "f" * 40)
        self.assertEqual({p.name for p in target.iterdir()}, {"SKILL.md", "LICENSE"})
        self.assertFalse((self.path / "tools").exists())
        self.assertFalse((self.path / "skills/other").exists())

    def test_invalid_archive_members_are_rejected(self):
        for path in ("id/../outside", "id/symlink", "id/a\\b", "id/C:/other"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                sources.unpack(snapshot({path: None if "symlink" in path else "x"}), self.path, ["id"])
        self.assertFalse((self.path / "outside").exists())

    def test_release_redirect_uses_public_page_without_rest_quota(self):
        url = f"https://github.com/{sources.ORIGIN}/releases"
        with patch.object(sources.urllib.request, "urlopen") as get:
            get.return_value.__enter__.return_value.geturl.return_value = url + "/tag/v2.0.1"
            self.assertEqual(sources.latest_tag(), "v2.0.1")
            self.assertEqual(get.call_args.args[0].full_url, url + "/latest")

    def test_unexpected_release_redirect_is_rejected_before_download(self):
        base = f"https://github.com/{sources.ORIGIN}/releases/tag/"
        for target in (base + "v2.0.1/../main", base + "v2.0.1-rc1", base + "main",
                       base.replace("github.com/", "example.org/") + "v2.0.1",
                       base.replace(sources.ORIGIN, "other/project") + "v2.0.1"):
            with self.subTest(target=target), patch.object(sources.urllib.request, "urlopen") as get, \
                    patch.object(sources, "fetch") as fetch:
                get.return_value.__enter__.return_value.geturl.return_value = target
                with self.assertRaises(ValueError):
                    sources.release(self.path)
                fetch.assert_not_called()

    def test_release_ignores_executable_wrappers(self):
        files = {"VERSION": "1.2.3", "tools/manage.py": "ignored", "install.command": "ignored",
                 "skills/product-ui-design/SKILL.md": "skill", "examples/AGENTS.ui.md": "instructions"}
        with patch.object(sources, "latest_tag", return_value="v1.2.3"), \
                patch.object(sources, "fetch", return_value=snapshot(files)):
            sources.release(self.path)
        self.assertEqual({p.name for p in self.path.iterdir()}, {"VERSION", "skills", "examples"})

    def test_release_version_must_match_tag(self):
        with patch.object(sources, "latest_tag", return_value="v1.2.3"), \
                patch.object(sources, "fetch", return_value=snapshot({"VERSION": "1.2.2"})):
            with self.assertRaises(ValueError):
                sources.release(self.path)


if __name__ == "__main__":
    unittest.main()
