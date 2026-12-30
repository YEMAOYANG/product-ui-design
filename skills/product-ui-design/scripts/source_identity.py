"""Offline provenance hints shared by motion discovery and evidence checks."""
from ipaddress import ip_address
import re
from urllib.parse import unquote, urlsplit

from reference_sites import SITES


def _site(host):
    """Group subdomains, with common country-code suffixes. Not a public suffix list."""
    try:
        return str(ip_address(host))
    except ValueError:
        pass
    labels = host.split(".")
    if len(labels) >= 3 and len(labels[-1]) == 2 and labels[-2] in {
            "co", "com", "net", "gov", "org", "ac", "edu", "ne", "or"}:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])


def _project(repo):
    # Vue Bits is the official Vue port of React Bits. Don't count both as independent.
    repo = repo.casefold().removesuffix(".git")
    aliases = {"davidhdev/vue-bits": "davidhdev/react-bits", "flutter/website": "flutter/samples"}
    return "github.com/" + aliases.get(repo, repo)


_PROJECTS = {_site(urlsplit(site["url"]).hostname): _project(site["repo"])
             for site in SITES.values() if site.get("repo")}


def source_key(address):
    """Group URLs by project or site, ignoring scheme, port, path variants and tracking."""
    parts = urlsplit(address)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        return "local"
    host = parts.hostname.encode("idna").decode("ascii").lower().rstrip(".")
    path = unquote(parts.path).strip("/")
    if host in ("github.com", "www.github.com", "raw.githubusercontent.com", "codeload.github.com"):
        slug = path
    elif host == "api.github.com" and path.startswith("repos/"):
        slug = path[6:]
    elif host == "cdn.jsdelivr.net" and path.startswith("gh/"):
        slug = path[3:].split("@", 1)[0]
    else:
        site = _site(host)
        site = {"screenlane.com": "pageflows.com", "savee.it": "savee.com"}.get(site, site)
        return _PROJECTS.get(site, site)
    pair = slug.split("/")[:2]
    if len(pair) != 2 or any(not re.fullmatch(r"[\w.-]+", s) or s in (".", "..") for s in pair):
        return "github.com"
    return _project("/".join(pair))


def count_sources(candidates):
    """Merge each reference, its site and its upstream into a single provenance group.

    A declared origin can merge public sites, never split one site into many. Local
    copies use their upstream if supplied, otherwise they form one unverified group.
    """
    groups = []
    for ref, address, origin in candidates:
        key = source_key(address)
        group = {("ref", ref)}
        if key != "local" or not origin:
            group.add(key)
        if origin:
            group.add(source_key(origin))
        for previous in groups[:]:
            if not group.isdisjoint(previous):
                group.update(previous)
                groups.remove(previous)
        groups.append(group)
    return len(groups)
