"""Synthetic public indexes only. These tests require no network or browser."""
from http.client import IncompleteRead
from io import BytesIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
import search_catalogs as catalogs

SHA = "f" * 40


def metadata(host="vue-bits.dev", hidden=False):
    return """
  'Animations/LightSweep': {
    videoUrl: '/assets/videos/lightsweep.webm',
    description:
      'Swipe to change intensity.',
    docsUrl: 'https://%s/animations/light-sweep',
    hidden: %s,
  }""" % (host, str(hidden).lower())


class CatalogTests(unittest.TestCase):
    def test_bits_only_link_to_real_files_at_the_same_commit(self):
        for provider, host, ext in [("vue-bits", "vue-bits.dev", "vue"),
                                    ("react-bits", "reactbits.dev", "jsx")]:
            stem = "src/content/Animations/LIGHTSWEEP/LIGHTSweep."
            tree = json.dumps({"tree": [{"type": "blob", "path": stem + ext},
                                        {"type": "blob", "path": stem + "css"}]})
            text = metadata(host) + metadata(host, True) + metadata(host + ".invalid")
            with self.subTest(provider=provider), patch.object(catalogs, "_read",
                                                               side_effect=[SHA, text, tree]) as read:
                row, = catalogs.fetch(provider)
                self.assertEqual(row["title"], "Light Sweep")
                self.assertEqual(row["url"], f"https://{host}/animations/light-sweep")
                self.assertEqual(row["description"], "Swipe to change intensity.")
                self.assertEqual(row["video"], f"https://{host}/assets/videos/lightsweep.webm")
                self.assertTrue(row["source"].endswith(f"/blob/{SHA}/{stem}{ext}"))
                self.assertTrue(row["stylesheet"].endswith(f"/blob/{SHA}/{stem}css"))
                self.assertFalse(row["observed"])
                self.assertEqual(read.call_count, 3)
                for call in read.call_args_list[1:]:
                    self.assertIn(SHA, call.args[0])

    def test_missing_commit_or_file_does_not_invent_a_source(self):
        for responses in ([OSError("rate limit"), metadata()], ["../../etc", metadata()],
                          [SHA, metadata(), '{"tree":[]}'], [SHA, metadata(), OSError()]):
            with patch.object(catalogs, "_read", side_effect=responses) as read:
                row, = catalogs.fetch("vue-bits")
                self.assertNotIn("source", row)
                self.assertEqual(row["source_status"], "unverified")
                self.assertNotIn("..", read.call_args_list[1].args[0])

    def test_registry_entries_use_the_provider_not_an_embedded_homepage(self):
        for provider, folder, host in [
            ("magic-ui", "registry/magicui/", "magicui.design/docs/components"),
            ("motion-primitives", "components/core/", "motion-primitives.com/docs"),
        ]:
            def item(name, path, kind="registry:ui"):
                return {"name": name, "type": kind, "files": [{"path": path}]}
            path = folder + "spin-button.tsx"
            raw = json.dumps({"homepage": "https://other.invalid/", "items": [
                item("spin-button", path), item("../private", "../private.tsx"),
                item("unexpected", "https://other.invalid/jump"),
                item("extra", folder + "extra.tsx", "registry:example"), None]})
            with self.subTest(provider=provider), patch.object(catalogs, "_read",
                                                               side_effect=[SHA, raw]):
                row, = catalogs.fetch(provider)
                self.assertEqual(row["url"], f"https://{host}/spin-button")
                self.assertIn(f"/blob/{SHA}/", row["source"])
                self.assertTrue(row["source"].endswith(path))

    def test_stringers_preserves_platform_pairing(self):
        data = {"items": [{"slug": "flow", "en": "Flow",
                           "play": "/motion/play/flow.html",
                           "expo": {"video": "/motion/videos/expo/flow.mp4?v=1",
                                    "code": "/motion/code/expo/flow.tsx"}}]}
        with patch.object(catalogs.urllib.request, "build_opener") as build:
            build.return_value.open.return_value = BytesIO(json.dumps(data).encode())
            row, = catalogs.fetch("stringers")
        self.assertIn("expo", row["codes"])
        self.assertIn("expo", row["videos"])
        self.assertEqual(row["demo"], "https://stringers.io/motion/play/flow.html")
        self.assertFalse(row["observed"])

    def test_unknown_provider_never_connects_and_bad_sources_fail_independently(self):
        with patch.object(catalogs.urllib.request, "build_opener") as build:
            with self.assertRaises(ValueError):
                catalogs.fetch("https://other.invalid/")
            build.assert_not_called()
            build.return_value.open.side_effect = [BytesIO(b"a" * 6), IncompleteRead(b"")]
            for _ in range(2):
                with self.assertRaises(ValueError):
                    catalogs._read("https://example.org/test", limit=5)
            self.assertIs(build.call_args.args[0], catalogs.NoRedirect)
            self.assertIsNone(catalogs.NoRedirect().redirect_request(None, "https://other.invalid/"))
            self.assertGreater(build.return_value.open.call_args.kwargs["timeout"], 0)
        with patch.object(catalogs, "_read", side_effect=[SHA, "<html>"]):
            with self.assertRaises(ValueError):
                catalogs.fetch("motion-primitives")


if __name__ == "__main__":
    unittest.main()
