"""Offline fixtures for public leads. No previews, code execution or linked downloads."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
from reference_sites import SITES
from research_design import rank
import site_indexes
from source_identity import source_key


class PublicIndexTests(unittest.TestCase):
    def test_only_fixed_indexes_are_read_and_hits_are_unobserved(self):
        cases = [
            ("motionsites", "motionsites.ai/sitemap.xml", "/design/glass-ornaments", "/pricing"),
            ("jiro", "jiro.build/sitemap.xml", "/components/features/scroll-image-gallery", "/components/free"),
            ("namethatui", "namethatui.com/sitemap.xml", "/macos/menu-bar", "/account/menu-bar"),
            ("uiverse", "uiverse.io/sitemaps/tags.xml", "/tags/hover%20effect", "/tags/a%2Fb"),
            ("inspira-ui", "inspira-ui.com/docs/sitemap.xml", "/en/components/backgrounds/ripple", "/en/getting-started"),
            ("animejs", "animejs.com/documentation/animation/", "/documentation/easings/spring", "/documentation/editor/open"),
        ]
        for key, index, path, other in cases:
            with self.subTest(key=key):
                host = index.split("/")[0]
                base = "https://" + host
                links = [base + path + "?q=test#id", base + path, base + other, "http://" + host + path,
                         base + ".invalid" + path, base + "@other.invalid" + path, base + path + "/%2e%2e"]
                if key == "animejs":
                    body = "".join(f'<a href="{url}">link</a>' for url in links)
                    body += """<script>const text = '<a href="/documentation/layout/usage">test</a>'</script>"""
                else:
                    body = "".join(f"<loc>{url}</loc>" for url in links)
                with patch.object(site_indexes, "_read", return_value=body) as read:
                    row, = site_indexes.fetch(key)
                read.assert_called_once_with("https://" + index, "*/*")
                target = "/docs" + path if key == "inspira-ui" else path
                self.assertEqual(row["url"], base + target)
                self.assertEqual(row["provider"], key)
                self.assertIs(row["observed"], False)
                if key == "uiverse":
                    self.assertEqual(row["title"], "hover effect")

    def test_inspira_keeps_unique_demos_with_correct_mount_and_language(self):
        url = "https://inspira-ui.com/docs/en/components/buttons/ripple-button"
        fr = "https://inspira-ui.com/fr/components/special-effects/scratch-to-reveal"
        links = [url, url.replace("/docs/en/", "/fr/"), fr]
        for order in (links, reversed(links)):
            rows = site_indexes.parse("inspira-ui", "".join(f"<loc>{link}</loc>" for link in order))
            self.assertEqual({row["url"] for row in rows}, {url, fr.replace("/fr/", "/docs/fr/")})

    def test_ripple_background_and_button_use_different_placements(self):
        links = ["buttons/ripple-button", "backgrounds/ripple"]
        data = "".join(f"<loc>https://inspira-ui.com/en/components/{slug}</loc>" for slug in links)
        rows = list(site_indexes.parse("inspira-ui", data))
        for query, slug in zip(("波纹按钮", "波纹背景"), links):
            hit, = rank(rows, query, "vue", [], 1)
            self.assertTrue(hit["url"].endswith(slug))

    def test_engine_docs_and_source_share_one_upstream(self):
        for key, repo in (("animejs", "juliangarnier/anime"), ("inspira-ui", "unovue/inspira-ui")):
            with self.subTest(key=key):
                self.assertEqual(source_key(SITES[key]["url"]), source_key(f"https://github.com/{repo}"))


if __name__ == "__main__":
    unittest.main()
