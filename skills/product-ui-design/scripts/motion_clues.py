"""Bounded, read-only line indexes. No module resolution, evaluation or unit inference."""
import re


# Match the literal module, not the local binding. A Vue SFC can use all three forms.
MODULE = re.compile(
    r"""(?:\b(?:from|require|import(?:\s+url)?)\s*(?:\(\s*)?|<(?:style|script)\b[^>]{0,256}?\bsrc\s*=\s*)"""
    r"""['"]([^'"]{1,240})['"]|^\s*import\s+([\w.]+)\s*;?\s*$""")
TOKENS = {
    "input": (r"(?:on)?(?:pointer|touch|mouse|drag|pan|press|tap|scroll|swipe|key|(?:horizontal|vertical)drag)"
              r"(?:down|up|cancel|move|enter|leave|start|end|over|out|update|changed|ed)|"
              r"(?:on)?(?:click|hover|wheel|scroll|tap|drag|press)|GestureDetector|"
              r"(?:use)?(?:drag|pan|tap|magnify|longpress)?gesture|onChanged|onEnded|whileHover|whileTap"),
    "timeline": (r"@keyframes|animation(?:-delay|-duration)?|transition(?:Group|-delay|-duration)?|"
                 r"duration(?:Ms|Millis)?|delay(?:Ms|Millis)?|stagger|timeline(?:View)?|requestAnimationFrame|"
                 r"with(?:Timing|Animation|Delay|Sequence)|scrollTrigger|scrub|keyframes|gsap\.(?:fromTo|to|from)|"
                 r"animate|setTimeout|setInterval|CADisplayLink|tween|useFrame|useScroll|useTime|useTransform|"
                 r"AnimationController|_?controller\.(?:forward|reverse|animateTo|repeat|stop)|vsync"),
    "spring": (r"(?:with|use|interpolating|interactive)?spring|damping(?:Ratio|Fraction)?|stiffness|"
               r"mass|response|(?:initial)?velocity|bounce"),
    "easing": (r"cubic-bezier|cubicBezier|timingCurve|timingFunction|eas(?:ing|e)(?:-?in)?(?:-?out)?|"
               r"linear|steps|CurvedAnimation|Curves\.\w+|reverseCurve"),
    "render": (r"canvas|webgl2?|THREE|ShaderMaterial|shader(?:Library)?|(?:vertex|fragment)Shader|"
               r"WebGLRenderer|perspectiveCamera|u_?time|iTime|iResolution|vUv|gl_FragCoord|texture2D|"
               r"uniform|gl_FragColor|gl_Position|smoothstep|mix-blend-mode|blendMode|"
               r"transform(?:-origin)?|translate[xyz]?|rotate[xyz]?|scale[xyz]?|opacity|filter|"
               r"clip-path|mask|z-index|perspective|layerEffect|distortionEffect|particles?|"
               r"(?-i:Hero|AnimatedBuilder|CustomPaint|SlideTransition|FadeTransition)(?=\s*\()"),
    "fallback": (r"prefers-reduced-motion|(?:use|accessibility)?reduced?Motion|"
                 r"matchMedia|isReducedMotionEnabled|UIAccessibility\.isReduceMotionEnabled|fallback|"
                 r"disableAnimations(?:Of)?|AnimationBehavior\.(?:normal|preserve)"),
    "lifecycle": (r"onMounted|onUnmounted|onBeforeUnmount|use(?:Layout)?Effect|onAppear|onDisappear|"
                  r"cancelAnimationFrame|removeEventListener|clearTimeout|clearInterval|dispose|revert|kill|"
                  r"initState|didUpdateWidget|didChangeDependencies"),
    "host": (r"(?-i:BrowserWindow|webContents|ipcRenderer|ipcMain|contextBridge|nativeTheme|"
             r"backgroundThrottling|setWindowButtonVisibility)|ready-to-show|app\.whenReady|"
             r"(?:win|window|mainWindow)\.(?:setBounds|setOpacity|isDestroyed)"),
}
CLUE = re.compile(r"(?<!\w)(?:" + "|".join(f"(?P<{k}>{v})" for k, v in TOKENS.items()) + r")(?!\w)", re.I)
# Named scalar literals, plus time literals in CSS shorthand. Reject partial values in
# expressions such as "duration: 1 / fps". Bare numbers keep an unknown unit.
NUMBER = r"[-+]?(?:\d+(?:\.\d+)?|\.\d+)(?:e[+-]?\d+)?"
CURVE = re.compile(r"\b(cubic-bezier|cubicBezier|timingCurve)\s*\(\s*("
                   + NUMBER + r"(?:\s*,\s*" + NUMBER + r"){3})\s*\)", re.I)
LITERAL = re.compile(
    r"""\b(?P<name>(?:(?:animation|transition)-)?(?:duration|delay)(?:Ms|Millis)?|"""
    r"""stagger|damping(?:Fraction|Ratio)?|stiffness|mass|response|bounce|(?:initial)?velocity|"""
    r"""repeat|threshold|distance|offset|perspective|opacity|rotate[xyz]?|scale[xyz]?|translate[xyz]?|"""
    r"""seconds|milliseconds|microseconds)"""
    r"""['"]?\s*[:=(]\s*(?:['"]\s*)?(?:\{\s*)?(?P<number>""" + NUMBER + r")"
    r"""(?P<unit>ms|s|px|pt|dp|rem|em|%|vw|vh|deg|rad|turn)?(?=\s*(?:['",;})>]|$))"""
    r"|(?<![\w.])(?P<time>" + NUMBER + r")(?P<time_unit>ms|s)\b", re.I)
COMMENT = re.compile(r"/\*|<!--|(?<!:)//")
TIME_FIELDS = {"seconds": "s", "milliseconds": "ms", "microseconds": "µs"}


def code_lines(text):
    """Skip common comment blocks while retaining original line numbers."""
    end = None
    for line_number, line in enumerate(text.splitlines(), 1):
        pieces = []
        pos = 0
        while pos < len(line):
            if end:
                i = line.find(end, pos)
                if i < 0:
                    break
                pos, end = i + len(end), None
            match = COMMENT.search(line, pos)
            if not match:
                pieces.append(line[pos:])
                break
            pieces.append(line[pos:match.start()])
            if match[0] == "//":
                break
            end = "*/" if match[0] == "/*" else "-->"
            pos = match.end()
        if pieces:
            yield line_number, " ".join(pieces)


def analyze(text):
    """Give a reader places to inspect. Text matches can include strings or unused code."""
    clues = {key: [] for key in TOKENS}
    dependencies, parameters, truncated = [], [], set()

    def note(group, hits, hit, limit):
        if len(hits) < limit:
            hits.append(hit)
        else:
            truncated.add(group)

    for line, body in code_lines(text):
        for m in MODULE.finditer(body):
            note("dependencies", dependencies, {"line": line, "module": m[1] or m[2]}, 40)
        for m in CLUE.finditer(body):
            note(m.lastgroup, clues[m.lastgroup], {"line": line, "token": m[0]}, 24)
        for m in CURVE.finditer(body):
            note("parameters", parameters, {"line": line, "name": m[1], "value": m[2], "unit": None}, 80)
        for m in LITERAL.finditer(body):
            note("parameters", parameters, {
                "line": line, "name": m["name"] or "time", "value": m["number"] or m["time"],
                "unit": m["unit"] or m["time_unit"] or TIME_FIELDS.get(m["name"])
            }, 80)
    return dict(kind="static", dependencies=dependencies, clues=clues, parameters=parameters,
                truncated=sorted(truncated))
