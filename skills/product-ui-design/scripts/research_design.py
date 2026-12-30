"""Plan bilingual research and rank candidates from independent upstream projects.

Only --online retrieves the fixed catalogs. A query never leaves this process.
Free-form --focus and --analogy terms generate separate, unverified follow-ups.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

from find_motion import OBJECTS, PATTERNS, features, words
from reference_sites import SITES
import search_catalogs
import site_indexes
from source_identity import source_key

DIRECT = (*search_catalogs.PROVIDERS, *site_indexes.PROVIDERS)
ALIASES = {alias: key for key, info in SITES.items() for alias in info.get("aliases", ())}
TARGETS = {
    "web": "motion vue-bits react-bits transitions aceternity",
    "vue": "vue-bits motion transitions aceternity",
    "react": "react-bits magic-ui motion-primitives motion aceternity",
    "electron": "electron view-transitions transitions motion gsap",
    "flutter": "flutter-samples flutter flutter-animations material",
    "ios": "apple-hig page-flows mobbin motion transitions",
    "android": "android material page-flows mobbin motion transitions",
    "mobile": "page-flows mobbin android apple-hig motion transitions",
    "expo": "page-flows mobbin android apple-hig motion transitions",
}
MOBILE = {"mobile", "flutter", "android", "ios", "expo"}
REACT_NATIVE = re.compile(r"\b(?:react[ -]?native|rn|expo)\b", re.I)
WINDOW = re.compile(r"原生窗口|主进程|系统菜单|跨屏|最小化|最大化|\b(?:browserwindow|native window|ipc|minimize|maximize)\b", re.I)
# Use the product task to find screens and the input / state to find interactions.
FOCUS = {
    "component": "ant-design tdesign magic-ui motion-primitives framer codepen",
    "product": "ant-design arco mastergo mobbin refero ui-cn",
    "navigation": "page-flows transitions mobbin js-design ant-design",
    "brand": "awwwards land-book siteinspire minimal godly behance framer zcool",
    "scroll": "gsap codrops framer awwwards codepen",
    "shader": "three codrops shadertoy shadergradient codepen aceternity",
    "state": "rive lottiefiles motion ant-design",
}
CONCEPTS = {
    "shader": r"粒子|光效|着色|材质|流体|三维|光影|极光|渐变|3d|webgl|shader|particles?|gradient|aurora",
    "scroll": r"滚动|视差|scroll|parallax",
    "navigation": r"页面|转场|导航|返回|路由|共享|详情|标签页|page|route|hero|navigation|shared|detail|tabs",
    "state": r"反馈|失败|加载|进度|成功|loading|success|feedback|progress",
    "brand": r"首屏|品牌|官网|落地页|landing|brand|marketing",
    "product": r"工作台|表格|后台|图表|仪表盘|列表|dashboard|chart|table|list",
}
GROUPS = (*OBJECTS, *PATTERNS,
    "开关 toggle switch", "复选框 checkbox", "加载器 loader spinner", "时间线 timeline",
    "描边 stroke", "界面提示词 prompt",
    "页面 路由 页面切换 导航页 page pages route screen", "返回 back dismiss",
    "共享元素 英雄 hero shared", "转场 transition transitions switcher", "详情 detail details",
    "底部导航 底栏 bottom tabbar", "折叠 收起 collapse collapsible",
    "首页 home", "结果 results", "预订 预定 booking",
    "设置 settings", "登录 login signin", "购物车 cart", "结算 checkout", "订单 order",
    "品牌 brand", "首屏 landing", "官网 website", "营销 marketing", "仪表盘 dashboard",
    "表单 form forms", "消息 messages", "工作台 dashboard", "编辑器 editor",
    "手势 跟手 拖动 gesture drag draggable dragging", "切页 侧滑 滑动 swipe swiping",
    "交错 错峰 stagger staggered sequence", "弹簧 弹性 spring springs physics",
    "渐变 gradient gradients", "光标 鼠标 指针 cursor pointer mouse",
    "波浪 波纹 水波 涟漪 wave waves ripple ripples", "光线 光束 beam beams lights rays",
    "水面 水纹 water", "玻璃 玻璃折射 glass", "金属 金属光泽 metal metallic", "液态 液体 liquid",
    "网点 半色调 halftone", "噪声 噪点 noise", "颗粒 grain", "纹理 texture", "烟雾 smoke",
    "镜头 透镜 lens", "螺旋 spiral", "网格 grid mesh", "抖色 抖动着色 dithering", "边框 border",
    "火花 星光 spark sparks sparkles", "极光 aurora", "三维 空间 3d",
    "着色器 着色 shader shaders", "流体 液态 liquid fluid", "扭曲 distort distortion",
    "视差 parallax", "淡入 淡出 渐隐 fade opacity", "侧边栏 侧栏 sidebar",
    "图标 icon icons", "点击 轻触 click tap", "提示 通知 notification toast",
    "展开 折叠 accordion collapse expand", "遮罩 揭示 reveal mask clip",
    "数字 计数 count counter number numbers", "文字 文本 text typography letters",
    "桌面 desktop", "窗口 窗体 window", "轮播 carousel slider",
    "相册 画廊 gallery", "路径 path motionpath", "变形 形变 morph morphing",
)
STOP = set("the an a for with of and to animation animations animated ui ux motion effect effects "
           "demo design vue react electron flutter ios android expo web css js svg tsx mobile app native rn".split())


def unique(items):
    return list(dict.fromkeys(items))


def manifest(path):
    """Only read a manifest in the nominated app. Return capability names, never its contents."""
    if not path.is_file() or path.is_symlink() or path.stat().st_size > 512 * 1024:
        return set()
    raw = path.read_text(encoding="utf-8-sig")
    if path.name == "pubspec.yaml":
        return {"flutter"} if re.search(r"(?m)^\s*sdk:\s*['\"]?flutter\b", raw) else set()
    data = json.loads(raw)
    return {n for k in ("dependencies", "devDependencies", "peerDependencies")
            if isinstance(data, dict) and isinstance(data.get(k), dict) for n in data[k]}


def environment(folder, target, query):
    deps, notes = set(), []
    if folder:
        if not folder.is_dir():
            raise ValueError("--project must be an application directory")
        for name in ("pubspec.yaml", "package.json"):
            try:
                deps.update(manifest(folder / name))
            except (OSError, ValueError, RecursionError):
                notes.append("Inspect " + name + " manually")
    stacks = [stack for stack, aliases in (
        ("flutter", {"flutter"}), ("electron", {"electron", "electron-vite"}),
        ("expo", {"expo"}), ("mobile", {"react-native"}),
        ("vue", {"vue", "nuxt"}), ("react", {"react", "next"})) if deps & aliases]
    if target == "auto":
        target = next(iter(stacks), None) or next((t for t in ("electron", "flutter", "expo",
                       "ios", "android") if t in words(query)), None)
        if not target and REACT_NATIVE.search(query):
            target = "mobile"
        target = target or next((t for t in ("vue", "react") if t in words(query)), None)
        target = target or ("mobile" if re.search(r"手机|移动端|\b(app|mobile)\b", query, re.I) else "web")
    if "flutter" in stacks and "electron" in stacks:
        notes.append("Multiple targets detected. Check the active app and choose --target.")
    return target, stacks, notes


def renderer_stacks(target, stacks, query):
    """Use explicit renderer hints only if Electron has no known renderer."""
    if target != "electron" or {"vue", "react"}.intersection(stacks):
        return stacks
    return stacks + [name for name in ("vue", "react") if name in words(query)]


def plan(target, stacks, focuses):
    core = TARGETS[target].split()
    if target == "electron":
        core += [n + "-bits" for n in ("vue", "react") if n in stacks]
    if target in MOBILE:
        core = "uinotes meiye mobbin page-flows gummble".split() + core
        core += "mastergo js-design tdesign ui-cn".split()
    specialist = [k for focus in focuses for k in FOCUS[focus].split()]
    origins = unique(core + specialist + ["stringers", "ant-design", "uisdc", "github"])
    regional = [k for k in origins if SITES[k]["region"] == "cn"]
    global_sites = [k for k in origins if SITES[k]["region"] != "cn"]
    return unique(regional + ["zcool", "mastergo", "ui-cn"]), unique(global_sites + ["refero", "awwwards"])


def first_pass(target, stacks, focuses, sites):
    """Point to task-specific starting places, keeping the full plan available."""
    if target in MOBILE:
        screens = ["uinotes", "page-flows"]
    elif "brand" in focuses:
        screens = ["zcool", "awwwards"]
    else:
        screens = ["ui-cn", "refero"]
    platform = TARGETS[target].split()[:2]
    if target in {"mobile", "expo"}:
        platform = ["android", "apple-hig", "stringers"]
    elif target == "ios":
        platform = ["apple-hig", "stringers"]
    elif target == "web":
        platform = ["motion", "vue-bits", "react-bits"]
    if target == "electron":
        platform += [n + "-bits" for n in ("vue", "react") if n in stacks]
    if "shader" in focuses:
        effects = ["three", "codrops", "shadertoy"]
    elif "scroll" in focuses:
        effects = ["gsap", "codrops", "framer"]
    elif "state" in focuses:
        effects = ["rive", "lottiefiles", "ant-design"]
    elif target in MOBILE:
        effects = ["stringers", "transitions", "material" if target == "flutter" else "motion"]
    else:
        effects = ["motion", "transitions", "stringers"]
    effects = unique(effects + ["ant-design", "stringers", "motion"])
    return {role: [k for k in keys if k in sites][:3] for role, keys in (
        ("screens", screens), ("platform", platform), ("motion", effects))}


# Supplemental leads only. Never upload assets or treat a mockup as a product screen.
SPECIALISTS = {
    "namethatui": (r"控件名称|组件名|术语|叫什么|\b(?:namethatui|ui terms?|component name)\b",
                   "UI element", "vocabulary"),
    "motionsites": (r"网站动效|网站模板|动态网站|动效网站|\b(?:motionsites|animated websites?|motion sites?)\b",
                    "website preview", "inspiration"),
    "jiro": (r"设计提示词|界面提示词|网页提示词|UI\s*提示词|\b(?:jiro|design prompts?|ui prompts?)\b",
             "design prompt", "inspiration"),
    "inspira-ui": (r"涟漪|波纹|水波|\b(?:inspira|ripples?)\b", "interactive component", "component"),
    "uiverse": (r"开关|加载器|复选框|按钮特效|加载动画|\b(?:uiverse|loaders?|checkbox|toggles?|css buttons?)\b",
                "interactive control", "component"),
    "animejs": (r"交错动画|错峰|动画时间线|路径动画|描边动画|\b(?:anime[. -]?js|stagger\w*|motion path|animation timeline|svg animation)\b",
                "animation", "technique"),
    "saasframe": (r"企业工具|工作台|仪表盘|后台|定价页|\b(?:saas|dashboard|pricing|admin)\b", "SaaS UI", "screens"),
    "art-of-the-title": (r"片头|动态字体|动态排版|\b(?:title sequence|kinetic type|kinetic typography)\b",
                         "title sequence", "film"),
    "motionographer": (r"动态设计|分镜|材质揭示|动态海报|\b(?:motion design|storyboard|motion graphics)\b",
                       "motion design", "film"),
    "hoverstates": (r"光标|悬停|鼠标跟随|实验性导航|\b(?:cursor|hover)\b", "interaction", "motion"),
    "p5js": (r"生成艺术|创意编程|生成图形|粒子系统|\b(?:generative|creative coding|particle system|p5js)\b",
             "interactive sketch", "technique"),
    "book-of-shaders": (r"距离场|分形|噪声|\b(?:glsl|noise|sdf|fractal)\b", "shader", "technique"),
    "paper-shaders": (r"着色器|纹理|噪声|半色调|抖色|水面|流体|液态|金属|玻璃|光影|\b(?:shaders?|noise|glass|liquid|dithering|iridescence)\b",
                      "shader", "technique"),
    "lusion": (r"三维|空间镜头|(?<![0-9a-z])3d(?![0-9a-z])|\bwebgl\b", "interactive 3D", "studio"),
    "immersive-garden": (r"章节过渡|滚动叙事|沉浸式滚动|视差|\b(?:parallax|scrollytelling)\b",
                         "scroll experience", "studio"),
    "active-theory": (r"沉浸|空间导航|虚拟展|\b(?:immersive|spatial)\b", "interactive experience", "studio"),
    "unseen": (r"实验交互|品牌动效|创意交互|\b(?:experimental interaction|brand motion)\b",
               "interactive experiment", "studio"),
    "devault-ascii": (r"字符画|字符艺术|字符特效|字符动效|点阵艺术|\bascii\b", "ASCII art", "technique"),
    "ultramock": (r"样机|设备模型|样板机|\bmock[ -]?ups?\b", "device mockup", "presentation"),
    "reelfolio": (r"作品集视频|展示卷|展示短片|作品混剪|\b(?:show[ -]?reel|portfolio reel)s?\b",
                  "portfolio reel", "presentation"),
    "posts-design": (r"社交帖|社媒|分享封面|分享图|贴文|帖子|\b(?:social posts?|social media|og image)\b",
                     "social post", "graphic"),
    "icon-museum": (r"图标|应用图示|\bicons?\b", "app icon", "graphic"),
    "navbar-gallery": (r"导航|菜单|\b(?:nav|navbar|navigation|menus?)\b", "navigation", "component"),
    "cta-gallery": (r"主行动|行动召唤|主按钮|购买按钮|转化|立即购买|注册按钮|\b(?:cta|call.to.action|buy button)\b",
                    "call to action", "component"),
    "60fps": (r"微交互|手势|跟手|转场|\b(?:micro[ -]?interactions?|gesture|60fps)\b", "interaction", "motion"),
    "site-of-sites": (r"网站版式|网页布局|官网|落地页|\b(?:website|landing page)\b", "website", "inspiration"),
    "savee": (r"摄影|光色|取景|摄影裁切|\b(?:photography|lighting|framing)\b", "photography", "inspiration"),
    "pinterest": (r"情绪板|实物|印刷|空间装置|\b(?:mood[ -]?board|printmaking|installation)\b",
                  "visual reference", "inspiration"),
    "cosmos": (r"跨领域|艺术指导|视觉隐喻|形态探索|\b(?:art direction|visual metaphor)\b",
               "art direction", "inspiration"),
    "layers": (r"字体|字形|界面细节|视觉精修|\b(?:typography|typeface|visual craft)\b", "design", "inspiration"),
    "dribbble": (r"组件细节|界面精美|视觉创意|界面美化|界面灵感|\b(?:ui concept|ui inspiration)\b", "UI", "inspiration"),
    "inspora": (r"灵感|艺术指导|风格|视觉探索|品牌识别|\b(?:logo|inspiration|art direction)\b",
                "design", "inspiration"),
    "devault": (r"布局|排版|流程|整[体套]改版|跨页|重建|\b(?:redesign|layout|flow|typography)\b",
                "screen layout", "screens"),
}


def specialists(query, target, focus):
    if target == "electron" and WINDOW.search(query):
        return []
    # Treat mixed-language names such as SaaS后台 and 玻璃Shader as separate keywords.
    query = re.sub(r"(?<=[一-鿿])(?=[a-zA-Z0-9])|(?<=[a-zA-Z0-9])(?=[一-鿿])", " ", query)
    picks = [key for key, (pattern, _, _) in SPECIALISTS.items() if re.search(pattern, query, re.I)]
    if target in MOBILE:
        picks = [k for k in picks if k not in {"uiverse", "animejs", "inspira-ui", "motionsites"}]
    if re.search(r"高级|精美|独特|有辨识度|有设计感|原创|AI\s*味|art direction", query, re.I):
        if re.search(r"特效|动效|动画|motion|effects?", query, re.I):
            picks.append("60fps" if target in MOBILE else "unseen")
        picks.extend(("layers", "dribbble", "cosmos"))
    if target in MOBILE and not {"shader", "scroll"}.intersection(focus):
        picks.append("60fps")
    if "brand" in focus:
        picks.extend(("inspora", "site-of-sites", "savee", "unseen"))
        if target not in MOBILE:
            picks.extend(("motionsites", "jiro"))
    if "shader" in focus and ("brand" in focus or "scroll" in focus):
        picks.extend(("paper-shaders", "lusion"))
    if {"product", "brand", "navigation"}.intersection(focus) or target in MOBILE:
        picks.append("devault")
    return unique(picks)


def access(key):
    if key == "21st":
        return "authorized-or-manual"
    return "index" if key in DIRECT else "browser"


def community_task(target, stacks, focuses, query, prompt):
    """Generate a handoff only. Never connect, inspect credentials or run external tools."""
    if target in MOBILE:
        context = "mobile app"
        if target == "expo" or (target == "mobile" and ("mobile" in stacks or REACT_NATIVE.search(query))):
            context = "React Native / Expo"
    else:
        context = "desktop renderer" if target == "electron" else "web"
    if "brand" in focuses and target not in MOBILE:
        path, scope = "", "brand layout"
    elif {"product", "navigation"}.intersection(focuses):
        path, scope = "community/apps", "screens and task flow"
    else:
        path, scope = "community/components", "interactive components"
    if target == "electron":
        reason = "Renderer only. Check BrowserWindow separately."
    elif target == "flutter":
        reason = "Study transitions and gestures. Verify the Dart implementation in Flutter Samples."
    elif target == "vue":
        reason = "Compare interaction states. Look for Vue implementations in Vue Bits."
    elif target in MOBILE:
        reason = "Check the complete return path. Verify the runtime before considering native code."
    else:
        reason = "Compare the rendered design, prompt, usage and actual component separately."
    return dict(url=SITES["21st"]["url"] + path, query=f"{prompt} {context} {scope}",
                reason=reason, access=access("21st"), observed=False,
                instructions="Only use a previously authorized official MCP/CLI or a manual visit. "
                             "No scraping. If unavailable, continue with other allowed sources.")


def queries(query):
    terms = features(query, GROUPS)
    cn = " ".join(re.findall(r"[一-鿿]+", query))
    en = " ".join(re.findall("[a-zA-Z0-9-]+", query))
    translated = [g.split() for g in GROUPS if g in terms]
    return {"cn": " ".join(unique(cn.split() + [a[0] for a in translated])).strip(),
            "global": " ".join(unique(en.lower().split() + [
                next(k for k in a if k.isascii()) for a in translated])).strip()}


def product_searches(query, target):
    """Host-executed leads for real products. Keep the subject when translation is partial."""
    platform = {"electron": ("桌面端", "desktop app"), "ios": ("iOS", "iOS app"),
                "android": ("安卓", "Android app")}.get(
        target, ("手机端", "mobile app") if target in MOBILE else ("网页版", "web app"))
    subject = re.sub(r"(?<![a-z0-9])(?:react[ -]?native|react|expo|vue|flutter|electron|web|ios|android)"
                     r"(?![a-z0-9])", " ", query, flags=re.I)
    subject = " ".join(subject.split()) or query
    terms = queries(subject)
    cn = bool(re.search(r"[一-鿿]", subject))
    en = bool(re.search(r"[a-zA-Z]", subject))
    tasks = []
    for region, device, suffix, translate in (
            ("cn", platform[0], "同类产品 操作演示 界面", not cn),
            ("global", platform[1], "product walkthrough screenshots", not en)):
        # The built-in lexicon knows interaction words, not arbitrary business domains.
        topic = subject if translate else terms[region] or subject
        if translate and terms[region]:
            topic += " " + terms[region]
        tasks.append(dict(region=region, subject=subject, query=" ".join([topic, device, suffix]),
                          translate_subject=translate, executed=False, observed=False))
    return tasks


def indexes(keys):
    """Read in parallel, preserving deterministic priority and isolating source failures."""
    def pull(key):
        try:
            rows = (search_catalogs if key in search_catalogs.PROVIDERS else site_indexes).fetch(key)
            return (rows, "ok" if rows else "empty")
        except (ValueError, OSError, HTTPException, RecursionError, OverflowError) as e:
            return [], type(e).__name__
    report, data = {}, []
    with ThreadPoolExecutor(max_workers=5) as pool:
        for key, (rows, status) in zip(keys, pool.map(pull, keys)):
            report[key] = {"status": status, "entries": len(rows)}
            data.extend(rows)
    return data, report


def saved(file):
    if file.stat().st_size > 12 * 1024 * 1024:
        raise ValueError("Local index exceeds 12 MiB")
    data = json.loads(file.read_text(encoding="utf-8-sig"))
    if isinstance(data, dict):
        data = data.get("candidates")
    if not isinstance(data, list) or not all(isinstance(i, dict) for i in data):
        raise ValueError("Expected a list of candidate objects or a saved report")
    return data


def _candidate_link(parts):
    """Compare destinations without rewriting the actual demo link or its selectors."""
    query = "&".join(p for p in parts.query.split("&")
                     if not re.match(r"(?:utm_[^=]+|fbclid|gclid|msclkid)(?:=|$)", p, re.I))
    return parts._replace(netloc=parts.netloc.lower().removesuffix(":443"), query=query)


def _shortlist(best, limit):
    """Rotate upstreams within each fit, showing distinct works before their ports."""
    rounds, titles, ordered = {}, set(), []
    for (fit, score, *_), hit in sorted(best.values(), key=lambda p: p[0][:2], reverse=True):
        work = (fit, hit["upstream"], " ".join(hit["title"].casefold().split()))
        fresh = work not in titles
        titles.add(work)
        group = (fit, fresh, hit["upstream"])
        turn = rounds.get(group, 0)
        rounds[group] = turn + 1
        ordered.append((fit, fresh, -turn, score, hit))
    return [p[-1] for p in sorted(ordered, key=lambda p: p[:4], reverse=True)[:limit]]


def rank(rows, query, target, stacks, limit, *, literal=False):
    terms = features(query, GROUPS)
    direct = words(query) - STOP
    objects = features(query, OBJECTS)
    # A gallery's Backgrounds category establishes placement, not the requested effect.
    background = {g for g in objects if g.startswith("背景 ")}
    details = terms - background if background and not literal else set()
    primary = {g for g in terms if g.startswith(("共享元素 ", "侧边栏 ", "标签页 ", "详情 ", "底部导航 "))}
    primary |= objects
    if any(g.startswith("底部导航 ") for g in primary):
        primary -= {g for g in primary if g.startswith("导航 ")}
    # When a trigger is specified, an effect such as bounce alone does not match it.
    triggers = {g for g in terms if g.startswith((
        "手势 ", "切页 ", "点击 ", "返回 ", "拖动 ", "滑动 ", "滚动 ", "按压 ", "长按 ", "悬停 ", "光标 "))}
    actions = triggers or {g for g in terms if g in PATTERNS or g.startswith(("折叠 ", "展开 ", "转场 "))}
    cn = {s[i:i+2] for s in re.findall("[一-鿿]+", query) for i in range(len(s)-1)}
    preferred = set(TARGETS[target].split())
    if target == "electron":
        preferred.update(n + "-bits" for n in ("vue", "react") if n in stacks)
    if literal:
        phrases = [v.strip().casefold() for v in re.findall(r"[一-鿿]+|[a-zA-Z0-9][a-zA-Z0-9 -]*", query)]
    best = {}
    for row in rows:
        title, url, key = (row.get(k) for k in ("title", "url", "provider"))
        if not all(isinstance(s, str) and s.strip() for s in (title, url, key)):
            continue
        try:
            parts = urlsplit(url)
            if parts.scheme != "https" or not parts.hostname or parts.username is not None:
                continue
            origin = source_key(url)
        except ValueError:
            continue
        tags = row.get("tags", [])
        labels = title
        if isinstance(tags, list):
            terms_for_match = [tag for tag in tags if isinstance(tag, str)]
            if key == "stringers":
                # Broad category slugs and runtime capabilities (Metal, Gesture) are not visible effects.
                terms_for_match = [t for t in terms_for_match
                                   if "_" not in t and t not in ("Metal", "Gesture", "Canvas")]
            labels += " " + " ".join(terms_for_match)
        # A physical reference such as "railway switch" is not a UI toggle.
        # Keep its literal terms separate from UI synonym expansion.
        if literal:
            clues = [p for p in phrases if p in labels.casefold()]
            if not clues:
                continue
        common = set() if literal else terms & features(labels, GROUPS)
        tokens = words(labels)
        exact = direct & tokens
        pairs = {s for s in cn if s in title}
        score = 5 * len(common) + 3 * len(exact) + 2 * len(pairs)
        if literal:
            # The literal match above can be a Chinese tag on an English title.
            score = max(1, score)
        description = row.get("description")
        extra = set()
        if not literal and isinstance(description, str):
            extra = (features(description, GROUPS) & terms) - common
            score += min(3, len(extra))
        if not score or (details and not details & (common | extra)):
            continue
        score += 5 * len(primary & common)
        if any(g.startswith("共享元素 ") for g in common):
            score += 6
        if key in preferred:
            score += 3
        if target in tokens:
            score += 2
        hit = {k: row[k] for k in ("provider", "title", "url", "source", "stylesheet", "source_status",
               "demo", "video", "slug", "codes", "videos") if k in row}
        if isinstance(tags, list):
            hit["tags"] = [v for v in tags if isinstance(v, str)]
        if isinstance(description, str):
            hit["description"] = description
        if not literal:
            # Report only words present in the catalog, never the full query or a quality score.
            related = {w for g in common for w in g.split()
                       if (w in tokens if w.isascii() else w in labels)}
            if extra:
                desc_tokens = words(description)
                related.update(w for g in extra for w in g.split()
                               if (w in desc_tokens if w.isascii() else w in description))
            clues = sorted((exact | related) or pairs)
        hit.update(upstream=origin, observed=False, matched_terms=[w for w in clues if len(w) <= 32][:6])
        if key in SPECIALISTS:
            hit["purpose"] = SPECIALISTS[key][2]
        if origin == "21st.dev" or key == "21st":
            hit["access"] = access("21st")
        # A new upstream alone should not displace a matching control and gesture.
        fit = (bool(primary & common), bool(objects & common), bool(actions & common),
               bool(details & common and background & common),
               bool(common or exact or pairs or literal))
        link = _candidate_link(parts)
        pointers = sum(bool(hit.get(k)) for k in ("demo", "video", "videos", "source", "codes"))
        priority = (fit, score, pointers, link.query == parts.query)
        if link not in best or priority > best[link][0]:
            best[link] = (priority, hit)
    return _shortlist(best, limit)


def clue(value):
    """Only accept short public search terms, not addresses or file paths."""
    value = " ".join(value.split())
    if (not re.search(r"[一-鿿A-Za-z0-9]", value) or len(value) > 180
            or re.search(r"[@:/\\?=]", value)):
        raise argparse.ArgumentTypeError("Use short public keywords without addresses, paths or parameters")
    return value


def follow_up(kind, phrase, rows, target, stacks, limit, sites):
    """Plan one new line of inquiry without reusing the product task as a style."""
    literal = kind == "analogy"
    terms = ({"cn": " ".join(re.findall(r"[一-鿿]+", phrase)),
              "global": " ".join(re.findall(r"[a-zA-Z0-9-]+", phrase))}
             if literal else queries(phrase))
    suffix = ({"cn": "结构 细节", "global": "structure details"} if literal else
              {"cn": "交互 操作演示", "global": "interaction demo"})
    prompts = {k: (v or phrase) + " " + suffix[k] for k, v in terms.items()}
    proposals = []
    if sites:
        for key in unique(sites):
            region = SITES[key]["region"]
            proposals.append(dict(region=region, query=prompts[region], site=key, access=access(key)))
    else:
        proposals = [dict(region=k, query=v, access="browser") for k, v in prompts.items()]
    return dict(kind=kind, terms=phrase, observed=False, proposals=proposals,
                candidates=rank(rows, phrase, target, stacks, min(limit, 3), literal=literal))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="generic, public tasks and objects only")
    parser.add_argument("--target", choices=["auto", *TARGETS], default="auto")
    parser.add_argument("--project", type=Path, help="directory of the target application")
    parser.add_argument("--focus", type=clue, action="append", default=[],
                        help="task category (" + ", ".join(sorted(FOCUS)) +
                             ") or public terms for a new action or state, repeatable")
    parser.add_argument("--analogy", type=clue, action="append", default=[],
                        help="public terms for a cross-domain object, graphic or process, repeatable")
    parser.add_argument("--mode", choices=("original", "adapt", "strict"), default="original")
    parser.add_argument("--limit", type=int, default=9)
    parser.add_argument("--site", choices=sorted(set(SITES) | set(ALIASES)), action="append")
    parser.add_argument("--list", action="store_true", help="list public entry points and access methods")
    parser.add_argument("--quick", action="store_true",
                        help="start with priority sources only. Explicit --site choices take precedence")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--online", action="store_true")
    group.add_argument("--file", type=Path, action="append", help="local JSON indexes or reports")
    args = parser.parse_args()
    if args.list:
        return {k: dict(v, access=access(k)) for k, v in SITES.items()}
    if args.site:
        args.site = unique(ALIASES.get(k, k) for k in args.site)
    query = " ".join(args.query).strip()
    if not query or not 1 <= args.limit <= 40:
        parser.error("Provide a query and --limit 1..40")
    target, stacks, notes = environment(args.project, args.target, query)
    result = dict(target=target, detected=stacks, mode=args.mode, observed=False, notes=notes)
    if args.mode == "strict":
        notes.append("Use motion_reference.py for the specified variant. Skip candidate discovery.")
        return result
    focus = ([k for k in args.focus if k in FOCUS]
             or [k for k, pattern in CONCEPTS.items() if re.search(pattern, query, re.I)] or ["component"])
    stacks = renderer_stacks(target, stacks, query)
    cn, global_sites = plan(target, stacks, focus)
    if set(focus) - {"shader", "scroll"} and not (target == "electron" and WINDOW.search(query)):
        global_sites.append("21st")
    extras = specialists(query, target, focus) if not args.site else [k for k in args.site if k in SPECIALISTS]
    sites = unique(args.site or cn + global_sites + extras)
    starter = first_pass(target, stacks, focus, sites)
    if extras:
        starter["specialists"] = unique(extras)[:2]
        notes.append("Open the original work. Separate product screens, visual studies and films from tested input.")
    if args.quick and not args.site:
        shortlist = unique(k for group in starter.values() for k in group)
        sites = shortlist + (["21st"] if "21st" in sites else [])
        notes.append("First pass only. Use --site for targeted follow-up or omit --quick to broaden discovery.")
    tasks = []
    terms = queries(query)
    if not args.site and not args.file:
        result["product_searches"] = product_searches(query, target)
        notes.append("Use host search first. Check subject translations, compare rendered domestic and "
                     "international products on the same task. Link the observations that changed the design.")
    for key in sites:
        info = SITES[key]
        region = info["region"]
        prompt = terms[region] or query
        if key == "21st":
            role = "screens" if {"brand", "product", "navigation"}.intersection(focus) else "platform"
            backup = starter[role] or [s for s in sites if s != key][:3]
            if not starter[role]:
                starter[role] = [key]
            tasks.append(dict(site=key, region=region, focus=info["focus"],
                              fallback=backup,
                              **community_task(target, stacks, focus, query, prompt)))
            continue
        if target in MOBILE and "product" in info["topics"]:
            prompt += " App 页面流程" if region == "cn" else " mobile app flow"
        elif target == "electron" and "product" in info["topics"]:
            prompt += " 桌面客户端" if region == "cn" else " desktop app"
        details = {}
        if key in SPECIALISTS:
            _, term, purpose = SPECIALISTS[key]
            # Study the interaction regardless of the target implementation language.
            subject = re.sub(r"\b(?:flutter|vue|react|electron|expo|swiftui|dart)\b", "", prompt, flags=re.I)
            prompt = " ".join(unique((subject + " " + term).split()))
            details = dict(purpose=purpose, observed=False)
        tasks.append(dict(site=key, region=region, url=info["url"], focus=info["focus"],
                          query="site:" + urlsplit(info["url"]).hostname + " " + prompt,
                          access=access(key), **details))
    rows, stats = [], {}
    if args.online:
        rows, stats = indexes([k for k in sites if k in DIRECT])
        if any(v["status"] != "ok" for v in stats.values()):
            notes.append("Missing catalog data. Try the public page within scope or disclose the gap.")
    if args.file:
        rows = [r for file in args.file for r in saved(file)
                if not args.site or (isinstance(r.get("provider"), str)
                                     and ALIASES.get(r["provider"], r["provider"]) in sites)]
    hits = rank(rows, query, target, stacks, args.limit)
    n = len({hit["upstream"] for hit in hits})
    if n < 3:
        notes.append("Try other terms within the allowed sources and access methods. Do not add unrelated effects.")
    notes.append("Inspect actual product screens and replay selected effects. A hit is not evidence.")
    result.update(focus=focus, catalogs=stats, candidates=hits, candidate_sources=n,
                  first_pass=starter, browser_tasks=tasks)
    directions = [("focus", k) for k in args.focus if k not in FOCUS]
    directions.extend(("analogy", k) for k in args.analogy)
    if directions:
        result["follow_up"] = [follow_up(kind, term, rows, target, stacks, args.limit, args.site)
                               for kind, term in unique(directions)]
        notes.append("Follow-up proposals are unexecuted search terms. Check local candidate matches "
                     "against the new direction. Supply translations for missing subject terms.")
    return result


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(main(), ensure_ascii=False, indent=2))
    except (OSError, ValueError, RecursionError) as exc:
        sys.exit("Research input error: " + str(exc))
