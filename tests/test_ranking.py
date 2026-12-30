"""Offline behavior of the reference shortlist."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/product-ui-design/scripts"))
from research_design import rank


def entry(title, url, **extra):
    return dict(title=title, url=url, provider="custom", **extra)


class RankingTests(unittest.TestCase):
    def test_background_category_cannot_displace_the_requested_effect(self):
        rows = [dict(provider="aceternity", title=name + " Background",
                     url="https://ui.aceternity.com/components/" + name)
                for name in ("Aurora", "Noise", "Gradient", "Ripple")]
        rows += [dict(provider=key, title="Waves", tags=["Waves", "Backgrounds"],
                      url="https://" + host + "/backgrounds/waves")
                 for key, host in (("react-bits", "reactbits.dev"), ("vue-bits", "vue-bits.dev"))]
        rows += [entry("Silk", "https://example.org/silk", tags=["Backgrounds"],
                       description="Folds ripple on click.")]
        for query in ("ripple waves background animation", "波纹背景"):
            with self.subTest(query=query):
                hits = rank(rows, query, "vue", [], 12)
                self.assertEqual({h["provider"] for h in hits[:2]}, {"vue-bits", "aceternity"})
                self.assertCountEqual([h["title"] for h in hits],
                                      ["Ripple Background", "Waves", "Waves", "Silk"])
                self.assertEqual(len({h["upstream"] for h in hits}), 3)
                self.assertTrue(all(not h["observed"] for h in hits))
                self.assertEqual(set(hits[-1]["matched_terms"]), {"backgrounds", "ripple"})
                self.assertEqual(rank(hits, query, "vue", [], 12), hits)
        self.assertEqual(len(rank(rows, "背景", "web", [], 12)), len(rows))
        self.assertEqual(rank(rows, "烟雾背景", "web", [], 12), [])

    def test_other_works_precede_duplicate_ports_but_keep_the_platform_choice(self):
        rows = [dict(provider=key, title=title, url="https://" + host + "/" + title.lower())
                for title in ("Particles", "Particle")
                for key, host in (("react-bits", "reactbits.dev"), ("vue-bits", "vue-bits.dev"))]
        for target, stacks, preferred in (("react", [], "react-bits"), ("vue", [], "vue-bits"),
                                          ("electron", ["vue"], "vue-bits")):
            with self.subTest(target=target):
                hits = rank(rows, "粒子", target, stacks, 4)
                self.assertEqual(len(hits), 4)
                self.assertEqual(len({h["upstream"] for h in hits}), 1)
                self.assertEqual({h["title"] for h in hits[:2]}, {"Particles", "Particle"})
                self.assertEqual({h["provider"] for h in hits[:2]}, {preferred})

    def test_match_control_and_trigger_then_rotate_upstreams(self):
        rows = [
            entry("Drag Card", "https://vue-bits.dev/card"),
            entry("Drag Card Stack", "https://reactbits.dev/stack"),
            entry("Drag Cards", "https://vue-bits.dev/cards"),
            entry("Deck", "https://example.org/deck", tags=["draggable"]),
            entry("Card", "https://example.org/card", tags=["draggable"]),
            entry("Drag Window", "https://motion.dev/examples/window"),
            entry("Card Bounce", "https://example.net/card"),
            entry("Sidebar", "https://example.com/sidebar", description="drag a card"),
        ]
        hits = rank(rows, "卡片 拖动 回弹", "web", [], 4)
        self.assertEqual([h["title"] for h in hits], ["Drag Card", "Deck", "Drag Card Stack", "Card"])
        self.assertEqual(len({h["upstream"] for h in hits}), 2)
        self.assertEqual(set(hits[1]["matched_terms"]), {"deck", "draggable"})
        self.assertEqual(rank(hits, "卡片 拖动 回弹", "web", [], 4), hits)

    def test_library_categories_and_platform_names_are_not_the_requested_effect(self):
        def shot(title, slug, group):
            return dict(title=title, provider="stringers", url="https://stringers.io/motion/?m=" + slug,
                        tags=[slug, group, "Metal", "Gesture", "Canvas"])
        rows = [shot("数量切换", "quantity-stepper", "controls_nav"),
                shot("搜索切换", "search-pill", "gesture_drawer_nav"),
                shot("悬浮底栏", "floating-tabbar", "gesture_drawer_nav"),
                entry("Navigation switch", "https://example.org/nav")]
        hits = rank(rows, "Flutter App 底部导航 切换 微交互", "flutter", [], 4)
        self.assertEqual(hits[0]["title"], "悬浮底栏")
        self.assertNotIn("nav", hits[0]["matched_terms"])
        self.assertFalse(rank(rows, "metal", "ios", [], 4))

    def test_tracking_variants_share_one_slot_but_demo_selectors_survive(self):
        motion = "https://stringers.io/motion/?m="
        three = "https://threejs.org/examples/"
        rows = [entry("Particles", url) for url in (
            motion + "glow&utm_source=feed", motion + "glow", motion + "orbit",
            three + "?fbclid=123#waves", three + "#waves", three + "#snow",
        )]
        hits = rank(rows, "粒子", "web", [], 10)
        self.assertCountEqual([h["url"] for h in hits], [
            motion + "glow", motion + "orbit", three + "#waves", three + "#snow",
        ])

    def test_duplicate_keeps_more_useful_links_without_inheriting_claims(self):
        url = "https://cdn.21st.dev/components/menu"
        rows = [entry("Menu", url), entry("Menu", url, demo=url + "/demo", observed=True,
                                          access="index", matched_terms=["invented"])]
        hit, = rank(rows, "menu private-term", "react", [], 2)
        self.assertEqual(hit["demo"], url + "/demo")
        self.assertEqual(hit["matched_terms"], ["menu"])
        self.assertFalse(hit["observed"])
        self.assertEqual(hit["access"], "authorized-or-manual")


if __name__ == "__main__":
    unittest.main()
