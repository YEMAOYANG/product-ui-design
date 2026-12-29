"""Explicit online catalog reads. No search terms, project files or code execution."""
from http.client import HTTPException
import json
import re
import urllib.request

from find_motion import CLIENT, NoRedirect, read_catalog
from reference_sites import SITES


_INDEX = {
    "vue-bits": "src/constants/Information.ts",
    "react-bits": "src/constants/Information.js",
    "magic-ui": "apps/www/registry.json",
    "motion-primitives": "public/c/registry.json",
}
PROVIDERS = (*_INDEX, "stringers")
_MAX = 4 * 1024 * 1024


def _read(url, accept="text/plain", limit=_MAX):
    req = urllib.request.Request(url, headers={"User-Agent": CLIENT, "Accept": accept})
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=12) as response:
            raw = response.read(limit + 1)
    except HTTPException as exc:
        raise ValueError("Invalid catalog response") from exc
    if len(raw) > limit:
        raise ValueError("Catalog response exceeds size limit")
    return raw.decode("utf-8-sig")


def _revision(repo):
    # HEAD refers to the default branch. Only a validated commit may enter another URL.
    try:
        sha = _read(f"https://api.github.com/repos/{repo}/commits/HEAD",
                    "application/vnd.github.sha", 256).strip()
    except (OSError, ValueError):
        return None
    return sha if re.fullmatch(r"[0-9a-f]{40}", sha) else None


def _bits_files(repo, sha):
    # The catalog has component keys, not paths. Verify the exact file at that revision.
    if not sha:
        return set()
    try:
        tree = json.loads(_read(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1",
                                "application/vnd.github+json"))
    except (OSError, ValueError, RecursionError):
        return set()
    if not isinstance(tree, dict) or not isinstance(tree.get("tree"), list):
        return set()
    return {f["path"] for f in tree["tree"] if isinstance(f, dict) and f.get("type") == "blob"
            and isinstance(f.get("path"), str) and f["path"].startswith("src/content/")}


def _record(provider, title, demo, path, sha, tags, description):
    row = dict(provider=provider, title=title, url=demo, demo=demo, tags=tags, observed=False)
    if isinstance(description, str):
        row["description"] = " ".join(description.split())[:300]
    if sha and path:
        row["source"] = f"https://github.com/{SITES[provider]['repo']}/blob/{sha}/{path}"
    else:
        row["source_status"] = "unverified"
    return row


# Only read literal metadata strings in Information.ts/Information.js as data.
# Never follow embedded links or evaluate a JS expression, import, template or function.
_KEY = re.compile(r"^  ['\"]([A-Za-z0-9]+)/([A-Za-z0-9]+)['\"]:\s*\{", re.M)
_FIELD = re.compile(r"""^\s*(docsUrl|videoUrl|description):\s*(['"])([^\r\n]{1,700}?)\2,?\s*$""", re.M)


def _bits(provider, text, sha):
    origin = SITES[provider]["url"].rstrip("/")
    ext = "vue" if provider == "vue-bits" else "jsx"
    # Keys can spell acronyms differently from the filename (AsciiText vs ASCIIText).
    files = {p.lower(): p for p in _bits_files(SITES[provider]["repo"], sha) if p.isascii()}
    keys = list(_KEY.finditer(text))
    for i, key in enumerate(keys):
        category, name = key.groups()
        block = text[key.end():keys[i + 1].start() if i + 1 < len(keys) else len(text)]
        if re.search(r"^\s*hidden:\s*true\b", block, re.M):
            continue
        fields = {k: val for k, _, val in _FIELD.findall(block)}
        demo = fields.get("docsUrl", "")
        if not re.fullmatch(re.escape(origin) + r"/[a-z0-9-]+/[a-z0-9-]+", demo):
            continue
        path = f"src/content/{category}/{name}/{name}.{ext}"
        title = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name)
        row = _record(provider, title, demo, files.get(path.lower()), sha,
                      [name, category], fields.get("description"))
        video = fields.get("videoUrl", "")
        if re.fullmatch(r"/assets/videos?/[a-z0-9_-]+\.webm", video):
            row["video"] = origin + video
        css = files.get((path.rsplit(".", 1)[0] + ".css").lower())
        if css and "source" in row:
            row["stylesheet"] = f"https://github.com/{SITES[provider]['repo']}/blob/{sha}/{css}"
        yield row


def _registry(provider, text, sha):
    data = json.loads(text)
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError("Invalid component registry")
    magic = provider == "magic-ui"
    for item in data["items"]:
        if not isinstance(item, dict) or item.get("type") != "registry:ui":
            continue
        name = item.get("name")
        files = item.get("files")
        if not isinstance(name, str) or not re.fullmatch("[a-z0-9-]+", name) or not isinstance(files, list):
            continue
        path = ("registry/magicui/" if magic else "components/core/") + name + ".tsx"
        if not any(isinstance(f, dict) and f.get("path") == path for f in files):
            continue
        # The client and server Tweet Card implementations share the same official docs.
        page = "tweet-card" if magic and name == "client-tweet-card" else name
        demo = SITES[provider]["url"] + ("docs/components/" if magic else "docs/") + page
        yield _record(provider, name.replace("-", " ").title(), demo,
                      "apps/www/" + path if magic else path, sha, [name], item.get("description"))


def _stringers():
    for item in read_catalog(None):
        tags = [item.get(k, "") for k in ("en", "gesture", "category", "slug")]
        for group in item["tags"].values():
            tags.extend(group)
        row = dict(provider="stringers", title=item.get("title") or item["en"], url=item["preview"],
                   slug=item["slug"], tags=list(dict.fromkeys(filter(None, tags))), observed=False,
                   codes=item["codes"], videos=item["videos"])
        if "play" in item:
            row["demo"] = item["play"]
        yield row


def fetch(provider):
    """Read a single fixed provider. The caller opts in and handles failures per provider."""
    if provider not in PROVIDERS:
        raise ValueError("Unknown catalog provider")
    try:
        if provider == "stringers":
            rows = list(_stringers())
        else:
            repo = SITES[provider]["repo"]
            sha = _revision(repo)
            index = f"https://raw.githubusercontent.com/{repo}/{sha or 'HEAD'}/{_INDEX[provider]}"
            parser = _bits if provider.endswith("-bits") else _registry
            rows = list(parser(provider, _read(index), sha))
    except (HTTPException, RecursionError) as exc:
        raise ValueError("Malformed catalog or interrupted response") from exc
    if not rows:
        raise ValueError(f"No valid entries in {provider} catalog")
    return rows
