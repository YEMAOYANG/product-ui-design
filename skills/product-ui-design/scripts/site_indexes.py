"""Small, fixed public indexes. Extract untrusted metadata only, never follow it."""
from html.parser import HTMLParser
import json
import re
from urllib.parse import urljoin, urlsplit

from reference_sites import SITES
from search_catalogs import _read, _revision

# Limit each page to its own host and to relevant resource paths. A changed
# site layout results in no matches, not a crawl of unknown links.
MAPS = {
    "motionsites": ("/sitemap.xml", r"/design/[a-z0-9-]+"),
    "jiro": ("/sitemap.xml", r"/(?:components|templates|popups)/[a-z0-9-]+/[a-z0-9-]+"),
    "namethatui": ("/sitemap.xml", r"/(?:macos|web|styles)/[a-z0-9-]+"),
    # Uiverse's individual element URLs use arbitrary names. Tags give useful search terms.
    "uiverse": ("/sitemaps/tags.xml", r"/tags/[a-zA-Z0-9-]+(?:%20[a-zA-Z0-9-]+)*"),
    "inspira-ui": ("/docs/sitemap.xml", r"(?:/docs)?/(?:en|fr)/components/[a-z0-9-]+/[a-z0-9-]+"),
    "motion": ("/sitemap.xml", r"/examples/[\w-]+"),
    "aceternity": ("/sitemap.xml", r"/(?:components|interactions)/[\w-]+"),
    "flutter": ("/sitemap.xml", r"/(?:ui/(?:animations|layout/scrolling|adaptive-responsive)|cookbook/(?:animation|navigation|gestures|lists|effects))(/[\w-]+)?"),
    "ant-design": ("/sitemap.xml", r"/components/[a-z][a-z0-9-]*-cn"),
    "gsap": ("/sitemap-docs.xml", r"/docs/v3/(?:Plugins|Eases|GSAP)/[a-zA-Z0-9./()-]+"),
}
PAGES = {
    "animejs": (r"/documentation/(?:animation|timeline|layout|draggable|events|easings|svg|text|"
                r"utilities|web-animation-api)(?:/[\w-]+){1,4}"),
    "site-of-sites": r"/websites/[\w.-]+",
    "lusion": r"/projects/[\w-]+",
    "immersive-garden": r"/projects/[\w-]+",
    "hoverstates": r"/features/[\w-]+",
    "art-of-the-title": r"/title/[\w-]+",
    "motionographer": r"/(?:news|quickie|20\d\d/\d\d/\d\d)/[\w-]+",
    "p5js": r"/examples/[\w-]+",
    # Paper lists its shaders one level below the root alongside general navigation.
    "paper-shaders": (r"/(?:[\w-]+-)?(?:texture|glass|water|dithering|dots|cmyk|distortion|heatmap|metal|"
                      r"smoke|gradient|orbit|grid|warp|spiral|swirl|waves|noise|voronoi|border|metaballs|"
                      r"panels|ring|rays)"),
    "transitions": r"/transitions/[\w-]+",
    "framer": r"/marketplace/components/[\w-]+",
    "codrops": r"/Demos/[\w-]+",
    "awwwards": r"/sites/[\w-]+",
    "uisdc": r"/[a-z0-9]+(?:-[a-z0-9]+)+",
    "mastergo": r"/community/resource/[0-9]+",
}
PROVIDERS = (*MAPS, *PAGES, "three", "flutter-samples")


def title_of(s):
    s = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", s)
    return re.sub("[-_/]+", " ", s).strip()


def entry(key, url, title):
    return dict(provider=key, url=url, title=title[:200], observed=False)


def listing(key, url, pattern):
    base = urlsplit(SITES[key]["url"])
    try:
        link = urlsplit(urljoin(base.geturl(), url))
    except ValueError:
        return None
    path = link.path.rstrip("/")
    if link.scheme != "https" or link.netloc != base.netloc or not re.fullmatch(pattern, path):
        return None
    if ".." in path or "//" in path:
        return None
    # The Inspira UI sitemap omits the /docs mount used by the live component links.
    target = "/docs" + link.path if key == "inspira-ui" and not path.startswith("/docs/") else link.path
    title = title_of(path.split("/")[-1].replace("%20", " "))
    row = entry(key, "https://" + base.netloc + target, title)
    if key in ("inspira-ui", "jiro"):
        # "Ripple" lives under backgrounds, while "Ripple Button" lives under buttons.
        row["tags"] = [title_of(path.split("/")[-2])]
    return row


class Cards(HTMLParser):
    def __init__(self, key):
        super().__init__()
        self.key, self.rows, self.current = key, {}, None
        self.text = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "a":
            self.current = listing(self.key, attr.get("href") or "", PAGES[self.key])
            self.text = []
        if self.key == "p5js" and tag == "astro-island":
            # Astro serializes links in props. Read relative example routes only, never run page code.
            for path in re.findall(r'"(/examples/[\w-]+/)"', attr.get("props") or ""):
                row = listing(self.key, path, PAGES[self.key])
                if row:
                    self.rows.setdefault(row["url"], row)

    def handle_data(self, data):
        if self.current and self.key in ("uisdc", "mastergo"):
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag != "a" or not self.current:
            return
        row = self.current
        name = " ".join("".join(self.text).split())[:150]
        if name:
            row["title"] = name
        if self.key != "mastergo" or name:
            self.rows.setdefault(row["url"], row)
        self.current = None


def parse(key, data):
    if key == "three":
        groups = json.loads(data)
        if not isinstance(groups, dict):
            raise ValueError("Expected Three.js examples by group")
        for files in groups.values():
            if not isinstance(files, list):
                continue
            for slug in files:
                if isinstance(slug, str) and re.fullmatch(r"[\w-]+", slug):
                    yield entry(key, SITES[key]["url"] + "#" + slug, title_of(slug))
    elif key in MAPS:
        # Some Inspira UI demos exist only in French. Prefer English when both are listed.
        components = {}
        for loc in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", data):
            row = listing(key, loc, MAPS[key][1])
            if row and key == "inspira-ui":
                slug = row["url"].partition("/components/")[2].rstrip("/")
                if slug not in components or "/docs/en/" in row["url"]:
                    components[slug] = row
            elif row:
                yield row
        yield from components.values()
    else:
        parser = Cards(key)
        parser.feed(data)
        parser.close()
        yield from parser.rows.values()


def flutter_sources():
    repo = SITES["flutter-samples"]["repo"]
    sha = _revision(repo)
    if not sha:
        raise ValueError("Could not pin Flutter samples")
    data = json.loads(_read(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1",
                            "application/vnd.github+json"))
    if not isinstance(data, dict) or not isinstance(data.get("tree"), list):
        raise ValueError("Expected a Git tree")
    for item in data["tree"]:
        if not isinstance(item, dict) or item.get("type") != "blob":
            continue
        path = item.get("path")
        if not isinstance(path, str) or not re.fullmatch(r"animations/lib/(?:[\w-]+/)*[\w-]+\.dart", path):
            continue
        url = f"https://github.com/{repo}/blob/{sha}/{path}"
        row = entry("flutter-samples", url, title_of(path[15:-5]))
        yield dict(row, source=url, tags=["Dart", "Flutter"])


def fetch(key):
    if key == "flutter-samples":
        return list(flutter_sources())
    base = SITES[key]["url"]
    if key == "three":
        url = base + "files.json"
    elif key in MAPS:
        url = urljoin(base, MAPS[key][0])
    elif key in PAGES:
        url = base
    else:
        raise ValueError("Unknown index")
    rows = parse(key, _read(url, "*/*"))
    return list({row["url"]: row for row in rows}.values())
