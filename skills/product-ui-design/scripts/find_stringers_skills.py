"""Select design skill candidates locally. Never execute or install a candidate."""
import argparse
import json
from pathlib import Path
import re
import sys
import urllib.request

INDEX = "https://stringers.io/skills/reports/index.json"
MAX_BYTES = 16 * 1024 * 1024
CATEGORIES = {"ui": "UI", "motion": "动效", "graphic": "平面", "video": "视频"}
# The installer copies the lead skill separately from tools/catalog.json.
# These original search hints refer to bundle contents, not installation status.
SOURCES = {
    "pbakaus/impeccable": ("adapt clarify harden", "UI", "响应式 跨屏 文案 边界 错误 表单 校验 国际化 mobile responsive validation"),
    "emilkowalski/skills": ("animate animate-expo animation-vocabulary apple-design choreograph "
                            "improve-animations mobile-native", "动效",
                            "原生 手势 拖拽 抽屉 卡片 切换 转场 弹簧 编排 gesture drag transition spring native iOS"),
    "ibelick/skills": ("baseline-ui fixing-accessibility fixing-metadata fixing-motion-performance improve-ui",
                       "UI", "无障碍 评审 基线 动效性能 对比度 SEO accessibility performance review"),
    "Leonxlnx/taste-skill": ("design-taste-frontend", "UI",
                            "落地页 官网 品牌 叙事 排版 主视觉 作品集 构图 landing brand storytelling typography portfolio"),
    "google-labs-code/stitch-skills": ("enhance-prompt site-md", "UI", "提示词 站点结构 页面规划 prompt sitemap"),
    "greensock/gsap-skills": ("gsap-core gsap-frameworks gsap-performance gsap-plugins gsap-react "
                              "gsap-scrolltrigger gsap-timeline gsap-utils", "动效",
                              "滚动 视差 时间线 编排 叙事 scroll timeline parallax"),
    "Dammyjay93/interface-design": ("interface-design", "UI",
                                   "导航 层级 布局 看板 表格 列表 筛选 编辑器 工作区 dashboard layout navigation editor"),
    "LottieFiles/motion-design-skill": ("motion-design", "动效",
                                       "表单 反馈 按钮 开关 切换 微交互 转场 编排 动画 form feedback toggle animation"),
    "nextlevelbuilder/ui-ux-pro-max-skill": ("ui-ux-pro-max", "UI",
                                             "图表 数据 可视化 比较 配色 字体 色板 chart data visualization color font"),
    "vercel-labs/agent-skills": ("web-design-guidelines", "UI",
                                 "评审 可访问性 无障碍 网页 导航 键盘 焦点 audit accessibility keyboard focus"),
}
BUNDLED = {repo.lower(): names.split() for repo, (names, _, _) in SOURCES.items()}
HINTS = {repo.lower(): tags.casefold() for repo, (_, _, tags) in SOURCES.items()}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def online():
    request = urllib.request.Request(INDEX, headers={
        "User-Agent": "product-ui-design/2.2 (https://github.com/YEMAOYANG/product-ui-design)"
    })
    with urllib.request.build_opener(NoRedirect).open(request, timeout=20) as response:
        return response.read(MAX_BYTES + 1)


def decode(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("Index exceeds 16 MiB")
    data = raw.decode("utf-8-sig")
    try:
        payload = json.loads(data)
    except json.JSONDecodeError:
        payload = [json.loads(line) for line in data.splitlines() if line.strip()]
    if isinstance(payload, dict):
        payload = payload.get("skills", [payload])
    if not isinstance(payload, list) or not any(
            isinstance(row, dict) and {"slug", "repo", "badge", "cat"} <= row.keys() for row in payload):
        raise ValueError("Expected Stringers skills JSON or cards JSONL")
    return [row for row in payload if isinstance(row, dict)]


def bundled():
    return [dict(repo=repo, name=repo, cat=category, best_for=tags)
            for repo, (_, category, tags) in SOURCES.items()]


def plain(value, size=160):
    if isinstance(value, list):
        value = " · ".join(item for item in value if isinstance(item, str))
    if not isinstance(value, str):
        return ""
    return " ".join(value.split())[:size]


def choose(items, words, category=None, limit=5, *, local=False):
    terms = set(" ".join(words).casefold().split())
    # Avoid accidental fragments such as "art" in "chart" or "ui" in "build".
    patterns = {term: re.compile(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])")
                if term.isascii() else re.compile(re.escape(term)) for term in terms if len(term) >= 2}
    hits = []
    for item in items:
        repo = plain(item.get("repo"))
        if not re.fullmatch(r"[\w-]+/[\w.-]+", repo, re.ASCII) or repo.split("/")[1] in (".", ".."):
            continue
        cat = plain(item.get("cat"))
        if cat not in CATEGORIES.values() or (category and cat != CATEGORIES[category]):
            continue
        slug = plain(item.get("slug"))
        badge = plain(item.get("badge"))
        if not local and (not re.fullmatch("[a-zA-Z0-9_-]+", slug)
                          or badge not in ("值得装", "看场景备选") or item.get("excluded")):
            continue
        peers = BUNDLED.get(repo.lower(), [])
        name = plain(item.get("name")) or repo
        primary = " ".join([name, repo, slug, *peers]).casefold()
        details = " ".join(plain(item.get(k), 600) for k in
                           ("title", "best_for", "visual_vibe", "medium", "cat")).casefold()
        hints = HINTS.get(repo.lower(), "")
        matches = [term for term, pattern in patterns.items()
                   if pattern.search(primary) or pattern.search(details) or pattern.search(hints)]
        if not matches:
            continue
        result = dict(name=name, category=cat, source="https://github.com/" + repo,
                      related_bundle_skills=peers, best_for=plain(item.get("best_for")))
        if peers and not local:
            result["bundle_keyword_matches"] = sorted(term for term in matches if patterns[term].search(hints))
        if not local:
            result.update(badge=badge, avoid_when=plain(item.get("avoid_when")),
                          delivery=plain(item.get("delivery_mode"), 60),
                          license_hint=plain(item.get("license"), 80) or "Unknown",
                          report=f"https://stringers.io/skills/reports/{slug}/")
        rank = (len(matches), sum(bool(patterns[t].search(primary)) for t in matches),
                bool(peers), badge == "值得装")
        hits.append((rank, result))
    return [entry for _, entry in sorted(hits, key=lambda hit: hit[0], reverse=True)[:limit]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("words", nargs="+", help="short search terms, matched on this computer")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--online", action="store_true", help="read the public static index once")
    source.add_argument("--file", type=Path, help="local index.json or cards.jsonl")
    parser.add_argument("--category", choices=CATEGORIES)
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error("--limit must be between 1 and 20")
    try:
        if args.online:
            label, items = INDEX, decode(online())
        elif args.file:
            if not args.file.is_file():
                raise ValueError("Expected a regular local file")
            with args.file.open("rb") as fp:
                label, items = "local-index", decode(fp.read(MAX_BYTES + 1))
        else:
            label, items = "bundle-only", bundled()
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f"Cannot read index: {error}. Check https://stringers.io/skills/ or use --file.\n")
    results = choose(items, args.words, args.category, args.limit, local=label == "bundle-only")
    print(json.dumps(dict(index=label, records_scanned=len(items), candidates=results),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
