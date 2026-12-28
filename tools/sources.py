"""Read bounded GitHub archives. Never execute code from a download."""
import io
from pathlib import Path, PurePosixPath
import re
import stat
import urllib.parse
import urllib.request
import zipfile

ORIGIN = "YEMAOYANG/product-ui-design"
MAX_BYTES = 96 * 1024 * 1024


def fetch(url, limit=MAX_BYTES):
    request = urllib.request.Request(url, headers={"User-Agent": "product-ui-design"})
    with urllib.request.urlopen(request, timeout=40) as response:
        final = urllib.parse.urlsplit(response.geturl())
        if final.scheme != "https" or final.hostname not in ("api.github.com", "codeload.github.com"):
            raise ValueError("Unexpected download host")
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Download too large")
    return data


def unpack(data, dest, locations):
    """Copy only named subtrees from one repository snapshot into an empty directory."""
    total = 0
    seen = set()
    roots = set()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for entry in archive.infolist():
            if "\\" in entry.orig_filename or "\x00" in entry.orig_filename:
                raise ValueError("Unsupported archive path separator")
            if entry.is_dir():
                continue
            root, sep, name = entry.filename.partition("/")
            if not sep or not any(name == p or name.startswith(p + "/") for p in locations):
                continue
            roots.add(root)
            mode = entry.external_attr >> 16
            parts = name.split("/")
            if (len(roots) != 1 or not root or "\\" in name or ":" in name
                    or any(x in ("", ".", "..") or x.endswith((" ", ".")) for x in parts)
                    or PurePosixPath(name).is_absolute() or name.casefold() in seen
                    or stat.S_IFMT(mode) not in (0, stat.S_IFREG)):
                raise ValueError(f"Unsupported archive entry: {name}")
            seen.add(name.casefold())
            total += entry.file_size
            if total > MAX_BYTES or len(seen) > 6000:
                raise ValueError("Selected files exceed extraction limit")
            target = dest.joinpath(*parts)
            target.resolve().relative_to(dest.resolve())
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as out:
                out.write(archive.read(entry))
            if mode & 0o111:
                target.chmod(0o755)
    if not seen:
        raise ValueError("No matching files in the downloaded archive")


def optional(item, tmp):
    repo, commit, path = (item[key] for key in ("repo", "commit", "path"))
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Expected an exact GitHub repository and pinned commit")
    if not path or any(p in ("", ".", "..") for p in path.split("/")) or ":" in path or "\\" in path:
        raise ValueError("Invalid skill directory")
    data = fetch(f"https://codeload.github.com/{repo}/zip/{commit}")
    unpack(data, tmp, [path, "LICENSE"])
    if not (tmp / path / "LICENSE").exists():
        (tmp / "LICENSE").rename(tmp / path / "LICENSE")
    return tmp / path


def latest_tag():
    """Read GitHub's stable release redirect without consuming REST API quota."""
    releases = f"https://github.com/{ORIGIN}/releases"
    request = urllib.request.Request(releases + "/latest", headers={"User-Agent": "product-ui-design"})
    with urllib.request.urlopen(request, timeout=40) as response:
        target = response.geturl()
    prefix = releases + "/tag/"
    if not target.startswith(prefix):
        raise ValueError("Unexpected GitHub release destination")
    tag = target[len(prefix):]
    if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise ValueError("Cannot interpret release tag")
    return tag


def release(tmp):
    tag = latest_tag()
    content = fetch(f"https://codeload.github.com/{ORIGIN}/zip/refs/tags/{tag}")
    unpack(content, tmp, ["skills/product-ui-design", "examples/AGENTS.ui.md", "tools/catalog.json", "companions", "VERSION"])
    if tag != "v" + (tmp / "VERSION").read_text(encoding="utf-8").strip():
        raise ValueError("Release version does not match its tag")
    return tmp
