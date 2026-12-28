"""Search the Stringers Motion directory locally. No media or code is downloaded."""
import argparse
import csv
import io
import json
from pathlib import Path
import re
import sys
import urllib.request

ORIGIN = "https://stringers.io"
INDEX = ORIGIN + "/motion/catalog.json"
MAX_BYTES = 4 * 1024 * 1024
# Match visible objects, forms and state changes. No industry-specific defaults.
# Words outside this short bilingual vocabulary are also matched directly.
OBJECTS = (
    "按钮 按键 button buttons", "菜单 menu menus", "导航 底栏 导航栏 navigation nav tabbar",
    "标签页 页签 选项卡 tabs tab", "弹窗 对话框 弹框 modal dialog popup",
    "抽屉 底面板 sheet drawer", "数字 计数 number counter digit numeric",
    "图表 柱状图 条形图 chart graph", "搜索 搜寻 search", "筛选 过滤 filter",
    "卡片 卡牌 卡组 叠卡 卡堆 card cards deck", "列表 列表项 list row rows",
    "网格 栅格 grid", "滑块 滑杆 slider", "进度 progress", "图片 照片 image photo",
    "键盘 keypad keyboard", "文字 标题 文本 text headline", "粒子 粒子群 particles particle",
    "玻璃 glass", "金属 metallic metal", "背景 background bg",
)
PATTERNS = (
    "轮播 carousel", "扇面 扇形 fan", "堆叠 层叠 叠卡 stack stacked",
    "圆形 环形 circular radial ring", "展开 展开式 expand expanded expansion",
    "切换 switch switching toggle", "选中 已选 选择 selected select selection",
    "拖动 拖拽 drag dragging", "滑动 侧滑 横滑 swipe", "滚动 滚轮 scroll scrolling",
    "按压 按下 press pressed", "长按 hold", "加载 loading", "成功 完成 success complete",
    "悬停 hover", "翻转 翻牌 flip", "转场 transition", "变形 形变 morph morphing",
    "弹性 回弹 spring bounce elastic", "折射 反射 reflection refraction",
    "发光 光晕 辉光 glow", "脉冲 pulse", "缩放 zoom scale", "模糊 blur",
)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def read_catalog(path):
    if path is None:
        req = urllib.request.Request(INDEX, headers={
            "User-Agent": "product-ui-design/2.2 (https://github.com/YEMAOYANG/product-ui-design)",
            "Accept": "application/json",
        })
        stream = urllib.request.build_opener(NoRedirect).open(req, timeout=20)
    else:
        stream = path.open("rb")
    with stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Motion directory exceeds the size limit")
    return parse(raw.decode("utf-8-sig"))


def parse(text):
    if text.lstrip().startswith("{"):
        data = json.loads(text).get("items")
    else:
        data = list(csv.DictReader(io.StringIO(text), delimiter="\t"))
    if not isinstance(data, list) or not data:
        raise ValueError("Expected Stringers catalog.json or index.tsv")
    rows = {}
    for item in data:
        if not isinstance(item, dict):
            continue
        slug = item.get("slug")
        if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            continue
        row = {k: item[k] for k in ("title", "en", "category", "tier", "gesture")
               if isinstance(item.get(k), str) and item[k].strip()}
        if not (row.get("title") or row.get("en")):
            continue
        row.update(slug=slug, preview=ORIGIN + "/motion/?m=" + slug)
        # Only link to published same-site paths that correspond to this exact entry.
        play = "/motion/play/" + slug + ".html"
        if item.get("play") in (play, ORIGIN + play):
            row["play"] = ORIGIN + play
        row["interactive"] = "play" in row or item.get("interactive") == "1"
        row["videos"] = {}
        for stack in ("swiftui", "expo"):
            entry = item.get(stack)
            video = entry.get("video") if isinstance(entry, dict) else None
            prefix = "/motion/videos/" + stack + "/" + slug
            if isinstance(video, str):
                path = video.removeprefix(ORIGIN)
                if re.fullmatch(re.escape(prefix) + r"\.mp4(?:\?v=\d+)?", path):
                    row["videos"][stack] = ORIGIN + path
        rows[slug] = row
    if not rows:
        raise ValueError("No usable motion entries")
    return list(rows.values())


def words(text):
    return set(re.findall("[a-z0-9]+", text.casefold()))


def features(text, groups):
    tokens = words(text)
    return {g for g in groups if any(
        (key in tokens if key.isascii() else key in text) for key in g.split()
    )}


def search(rows, query, limit):
    direct = words(query) - {"the", "for", "a", "an", "with", "of", "and", "to", "ui", "animation"}
    pairs = {s[i:i+2] for s in re.findall("[一-鿿]+", query) for i in range(len(s) - 1)}
    objects = features(query, OBJECTS)
    patterns = features(query, PATTERNS)

    def score(row):
        title = row.get("title", "")
        text = " ".join((title, row["slug"], row.get("en", ""), row.get("gesture", "")))
        exact = words(text)
        categories = words(row.get("category", "")) - exact
        matched = objects & features(text, OBJECTS)
        actions = patterns & features(text, PATTERNS)
        # Prefer the requested control over unrelated examples of a generic action.
        if objects and not matched:
            return 0
        return (6 * len(matched) + 3 * len(actions) + 2 * len(direct & exact)
                + len(direct & categories) + sum(pair in title for pair in pairs))

    ranked = [(score(row), row) for row in rows]
    ranked.sort(key=lambda pair: (-pair[0], not pair[1]["interactive"], pair[1]["slug"]))
    return [row for points, row in ranked if points][:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="+", help="public, generic interaction terms in Chinese or English")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--online", action="store_true", help="read the public JSON directory once")
    source.add_argument("--file", type=Path, help="read a local catalog.json or index.tsv offline")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error("--limit must be 1..20")
    try:
        rows = read_catalog(args.file)
        result = search(rows, " ".join(args.query), args.limit)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    report = {"source": INDEX if args.online else "local", "entries": len(rows),
              "observed": False, "candidates": result}
    if not result:
        report["hint"] = "No match. Try an object, gesture or state change, or check other references."
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
