"""Check a design evidence record offline. This is not visual verification or user approval."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from compare_motion import compare_file, unique
from motion_clues import source_role
from source_identity import count_sources

MODES = ("original", "adapt", "strict")
FLOW_ROLES = ("entry", "next", "exception", "recovery", "complete")

# Only design and motion instructions can fill these two roles.
ROLES = {
    "design": set("design-taste-frontend interface-design baseline-ui improve-ui ui-ux-pro-max "
                  "adapt apple-design mobile-native web-design-guidelines impeccable "
                  "frontend-design enhance-prompt".split()),
    "motion": set("motion-design animate animate-expo choreograph improve-animations "
                  "animation-vocabulary fixing-motion-performance".split()),
}


def text(value):
    if not isinstance(value, str):
        return ""
    value = value.strip()
    return "" if value.casefold() in {"todo", "tbd", "n/a", "...", "-", "待补", "待定", "未验证"} else value


def local_file(value, base):
    # Reject UNC and URL-shaped paths before a filesystem lookup. Keep drive paths.
    if (not value or value.replace("\\", "/").startswith("//")
            or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]+:", value)):
        return None
    path = base / Path(value).expanduser()
    if str(path).replace("\\", "/").startswith("//"):
        return None
    if path.is_file():
        return path.resolve()
    return None


def placeholder(parsed):
    host = (parsed.hostname or "").casefold().rstrip(".")
    reserved = ("example", "test", "invalid", "example.org", "example.net", "example.com")
    return any(host == domain or host.endswith("." + domain) for domain in reserved)


def web_location(parsed):
    return (parsed.scheme in ("https", "http") and parsed.hostname and parsed.username is None and not placeholder(parsed)
            and not re.search(r"[\s\\%]", parsed.netloc))


def source(value, base, *, moving=False):
    """Normalize public references for counting, without fetching URLs."""
    address = text(value)
    parsed = urlsplit(address)
    suffix = Path(unquote(parsed.path)).suffix.casefold()
    if suffix in {".txt", ".md", ".json", ".tsv", ".csv", ".swift", ".dart", ".kt", ".kts", ".java",
                  ".m", ".mm", ".py", ".js", ".tsx", ".ts", ".css", ".jsx", ".vue", ".svelte",
                  ".scss", ".mjs", ".glsl", ".frag", ".vert"}:
        return None
    if moving and suffix in {".jpg", ".jpeg", ".bmp", ".png", ".svg", ".pdf"}:
        return None
    if web_location(parsed):
        # A gallery may route distinct interactive examples by fragment.
        # Static anchors still identify one page. Upstream sites are counted separately.
        return (parsed.hostname.rstrip("."), parsed.port, parsed.path.rstrip("/"),
                parsed.query, parsed.fragment if moving else "")
    if address.startswith("attachment:"):
        identifier = text(address.removeprefix("attachment:"))
        return address if identifier and not re.search(r"[\x00-\x1f\x7f]", address) else None
    return local_file(address, base)


def skill_name(value, base):
    name = text(value)
    if Path(name).name not in ("SKILL.md", "GUIDE.md"):
        return ""
    path = local_file(name, base)
    if not path or path.name != Path(name).name:
        return ""
    with path.open(encoding="utf-8-sig") as f:
        header = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", f.read(16384), re.S)
    if not header:
        return ""
    names = re.findall(r"""(?m)^name:[ \t]*['"]?([\w.-]+)['"]?[ \t]*(?:#.*)?$""", header[1])
    return names[0] if len(names) == 1 else ""


def verify_source(spec, base, gaps, limits):
    """Check the selected variant locally. A remote hash is a record, not a network request."""
    if spec.get("aligned") is False:
        gaps.append("fidelity: resolve the conflict between the requested and observed versions")
    elif spec.get("aligned") is not True:
        gaps.append("fidelity.aligned must confirm which version was observed")
    if spec.get("basis") == "estimated":
        reason = text(spec.get("unavailable"))
        if not reason:
            gaps.append("fidelity.unavailable must explain the missing implementation")
        limits.append("Motion inferred from playback. Source parameters not verified.")
        return
    if spec.get("basis") != "source":
        gaps.append("fidelity.basis must be source or estimated")
        return
    location, digest = text(spec.get("source")), text(spec.get("sha256")).lower()
    url = urlsplit(location)
    remote = url.scheme == "https" and web_location(url)
    local = None if remote else local_file(location, base)
    if not (local or remote):
        gaps.append("fidelity.source requires an implementation file or HTTPS URL")
    body = None
    if not re.fullmatch(r"[0-9a-f]{64}", digest):
        gaps.append("fidelity.sha256 must identify the inspected source bytes")
    elif local:
        h = hashlib.sha256()
        with local.open("rb") as stream:
            # Bound the optional classification scan. Hash the whole file, even for large sources.
            head = stream.read(1024 * 1024 + 1)
            h.update(head)
            for chunk in iter(lambda: stream.read(65536), b""):
                h.update(chunk)
        if not head.strip() or b"\0" in head or digest != h.hexdigest():
            gaps.append("fidelity.source changed, empty or binary. Inspect this version again")
        elif len(head) <= 1024 * 1024:
            try:
                body = head.decode("utf-8-sig")
            except UnicodeDecodeError:
                gaps.append("fidelity.source needs UTF-8 implementation code")
    role = source_role(location, body)
    if role in ("usage", "demo", "notes", "media"):
        gaps.append(f"fidelity.source looks like {role}. Trace the implementation or use basis estimated")
    if spec.get("source_role") in ("missing", "link", "usage", "demo", "notes", "media"):
        gaps.append("fidelity.source_role does not indicate an inspected implementation")
    trace = spec.get("trace")
    # Older self-contained samples may already bind playback and the motion implementation
    # to the very same bytes. A caller, linked file or static literal alone cannot do that.
    inline = (body is not None and role in ("implementation_candidate", "inline_demo_candidate")
              and location == spec.get("reference"))
    if "trace" in spec or not inline:
        if not isinstance(trace, dict) or not all(text(trace.get(key)) for key in ("implementation", "effective")):
            gaps.append("fidelity.trace needs the implementation location and effective caller/overrides")
    if "parameters_verified" in spec and spec["parameters_verified"] is not True:
        gaps.append("fidelity.parameters_verified must confirm effective values or use basis estimated")


def check_direction(record, stage, base, observed, require, gaps):
    """Validate decision evidence, never assign a taste score."""
    art = record.get("art_direction", {})
    if not isinstance(art, dict):
        raise ValueError("art_direction must be an object")
    require(art, "art_direction", "cue layout alternative language signature feedback")
    if text(art.get("alternative")) and text(art["alternative"]) == text(art.get("layout")):
        gaps.append("art_direction.alternative must describe a different structure or interaction")
    study = art.get("study", {})
    if not isinstance(study, dict):
        raise ValueError("art_direction.study must be an object")
    require(study, "art_direction.study", "observation decision")
    kind = study.get("kind")
    ref = source(study.get("source"), base, moving=kind == "interaction")
    if kind not in ("visual", "interaction") or not ref:
        gaps.append("art_direction.study needs a visual or interaction source for this direction")
    elif kind == "interaction" and ref not in observed:
        gaps.append("art_direction.study interaction requires its own motion[].seen observations")
    if stage != "review":
        return False
    critique = record.get("review", {}).get("critique", {})
    if not isinstance(critique, dict):
        raise ValueError("review.critique must be an object")
    require(critique, "review.critique", "recognition peer_swap friction")
    if critique.get("method") not in ("independent", "self"):
        gaps.append("review.critique.method must identify an independent or self review")
    verdict = critique.get("verdict")
    if verdict == "rework":
        gaps.append("review.critique requires a revision and replay before delivery")
        return True
    if verdict == "revised":
        require(critique, "review.critique", "revision retest")
    elif verdict == "keep":
        require(critique, "review.critique", "reason")
    else:
        gaps.append("review.critique.verdict must be keep, revised or rework")
    return False


def check_selection(record, base, require, gaps):
    """Bind design choices to two inspected products. Keep aesthetic judgment with the reviewer."""
    selection = record.get("art_direction", {}).get("selection", {})
    if not isinstance(selection, dict):
        raise ValueError("art_direction.selection must be an object")
    fields = ("why", "leave", "craft", "peak")
    require(selection, "art_direction.selection", " ".join(fields))
    answers = [" ".join(text(selection.get(k)).casefold().split()) for k in fields]
    if all(answers) and len(set(answers)) != len(fields):
        gaps.append("art_direction.selection needs different observations for layout, omission, craft and peak")

    cases = record.get("visual", [])
    choices = []
    for role in ("lead", "contrast"):
        index = selection.get(role)
        if type(index) is not int or not 1 <= index <= len(cases):
            gaps.append(f"art_direction.selection.{role} must point to a visual entry, starting at 1")
            continue
        row = cases[index - 1]
        if ("observed" in row and row["observed"] is not True) or row.get("purpose") in (
                "presentation", "film", "inspiration", "technique", "studio"):
            gaps.append(f"visual[{index - 1}] needs an inspected product screen for {role}")
        choices.append((text(row.get("product")).casefold(), source(row.get("source"), base)))
    if len(choices) == 2 and any(a == b for a, b in zip(*choices)):
        gaps.append("art_direction.selection needs different products and visual sources")


def review_block(review, key, fields, require, gaps):
    item = review.get(key, {})
    if not isinstance(item, dict):
        raise ValueError(f"review.{key} must be an object")
    require(item, f"review.{key}", fields)
    return failed(item, f"review.{key}", gaps)


def failed(item, label, gaps):
    if "matches" in item and not isinstance(item["matches"], bool):
        raise ValueError(f"{label}.matches must be a boolean")
    if item.get("matches") is False:
        gaps.append(f"{label} needs revision and a replay")
        return True
    return False


def check_flow(review, require, gaps):
    """Check a rendering critique and a replay record, never judge taste from strings."""
    states = review.get("flow", [])
    if not isinstance(states, list) or not all(isinstance(row, dict) for row in states):
        raise ValueError("review.flow must be an array of objects")
    omitted = review.get("omitted", {})
    if not isinstance(omitted, dict) or set(omitted) - {"exception", "recovery"}:
        raise ValueError("review.omitted may only explain absent exception or recovery states")
    roles = set()
    interactions = set()
    mismatch = False

    for i, row in enumerate(states):
        label = f"review.flow[{i}]"
        if row.get("role") not in FLOW_ROLES:
            raise ValueError(f"{label}.role must be one of {', '.join(FLOW_ROLES)}")
        roles.add(row["role"])
        require(row, label, "layout focus motion action result")
        interactions.add((text(row.get("action")), text(row.get("result"))))
        mismatch |= failed(row, label, gaps)
    if len(states) > 1 and len(interactions) == 1:
        gaps.append("review.flow needs distinct actions or outcomes")
    for role in FLOW_ROLES:
        if role in omitted and role in roles:
            raise ValueError(f"review.omitted conflicts with a recorded {role} state")
        if role not in roles and not text(omitted.get(role)):
            gaps.append(f"review.flow missing {role}")

    mismatch |= review_block(review, "chain", "first next outcome fallback", require, gaps)
    chain = review.get("chain", {})
    if chain and len({text(chain.get(k)) for k in ("first", "next", "outcome")}) < 3:
        gaps.append("review.chain needs the prior state, a distinct next action and its outcome")
    return mismatch


def check(record, stage="design", base=None, mode=None, art_direction=False, flow=False, curate=False):
    if not isinstance(record, dict) or stage not in ("design", "review"):
        raise ValueError("Expected a JSON object and a design or review stage")
    base = Path.cwd() if base is None else Path(base)
    gaps = []
    limits = record.get("limitations", [])
    if not isinstance(limits, list) or not all(text(item) for item in limits):
        raise ValueError("limitations must be a list of specific reasons")
    limits = list(limits)
    mode = mode or record.get("mode", "original")
    if mode not in MODES or mode != record.get("mode", mode):
        raise ValueError("Expected original, adapt or strict. CLI and record modes must agree")
    if mode == "original" and "fidelity" in record:
        raise ValueError("Use adapt or strict for a selected motion reference")
    if flow and stage != "review":
        raise ValueError("--flow requires --stage review")
    review = record.get("review")
    flow = flow or (stage == "review" and isinstance(review, dict) and "flow" in review)
    art = record.get("art_direction")
    curate = curate or (isinstance(art, dict) and "selection" in art)
    directed = curate or flow or art_direction or "art_direction" in record
    if directed and mode == "strict":
        raise ValueError("Use the specified reference for strict recreation, without art direction")

    # No profile means an explicitly requested legacy comparative audit.
    profile = record.get("profile", "comparative")
    if profile not in ("comparative", "static", "focused"):
        raise ValueError("Use a comparative, static or focused profile")
    comparative, static = profile == "comparative", profile == "static"
    if static and (mode != "original" or flow or record.get("motion") or
                   isinstance(review, dict) and any(k in review for k in
                     ("checkpoints", "measurements", "reference", "replay", "interrupt", "timing"))):
        raise ValueError("Do not use static records to audit motion or a flow")

    def rows(key):
        values = record.get(key, [])
        if not isinstance(values, list) or not all(isinstance(v, dict) for v in values):
            raise ValueError(f"{key} must be a list of objects")
        return values

    def require(obj, label, fields):
        missing = [field for field in fields.split() if not text(obj.get(field))]
        if missing:
            gaps.append(f"{label} missing {', '.join(missing)}")

    def sequence(obj, label):
        if not isinstance(obj, dict):
            raise ValueError(f"{label} must be an object")
        if obj.get("kind") not in ("interactive", "video", "frames"):
            gaps.append(f"{label} needs a live interaction, recording or continuous frames")
        require(obj, label, "start middle end layers timing interrupt")
        if len({text(obj.get(k)) for k in ("start", "middle", "end")}) == 1:
            gaps.append(f"{label} needs separate observations of the motion phases")

    require(record, "brief", "task business direction")
    # Network or device limitations cannot explain a missing task or proposed direction.
    missing_brief = bool(gaps)
    cases = {"cn": set(), "global": set()}
    for i, case in enumerate(rows("visual")):
        key = f"visual[{i}]"
        require(case, key, "product layout take")
        region, ref = case.get("region"), source(case.get("source"), base)
        if region not in ("cn", "global") or not ref or case.get("kind") not in (
                "page", "screenshot", "demo", "video"):
            gaps.append(f"{key} needs a cn/global visual source, not copy or search results")
        else:
            cases[region].add((text(case.get("product")).casefold(), ref))
    if comparative and mode != "strict" and not any(p != q and a != b for p, a in cases["cn"] for q, b in cases["global"]):
        gaps.append("visual requires distinct cn and global products and sources")

    candidates, observed, used = [], set(), set()
    if mode == "original" and not static:
        require(record, "motion", "innovation")
    for i, item in enumerate(rows("motion")):
        key = f"motion[{i}]"
        address = text(item.get("source"))
        ref = source(address, base, moving=True)
        origin = text(item.get("origin"))
        upstream = urlsplit(origin)
        if "origin" in item and not (upstream.scheme == "https" and web_location(upstream)):
            gaps.append(f"{key}.origin needs the upstream project's HTTPS URL")
            origin = ""
        if not ref or not text(item.get("fit")):
            gaps.append(f"{key} needs a source and fit")
        else:
            candidates.append((ref, address, origin))
        if mode != "strict":
            if item.get("decision") == "use":
                if "seen" not in item:
                    gaps.append(f"{key} needs seen observations before use")
                elif ref:
                    used.add(ref)
            elif item.get("decision") != "skip":
                gaps.append(f"{key}.decision must be use or skip")
        if "seen" in item:
            sequence(item["seen"], key + ".seen")
            if ref:
                observed.add(ref)
    source_count = count_sources(candidates)
    if comparative and mode != "strict" and source_count < 3:
        gaps.append(f"motion needs three independent sources (found {source_count}). "
                    "Compare another project or document the specific limitation")
    if not observed and not static:
        gaps.append("motion needs a selected candidate with seen observations")

    applied = set()
    for i, item in enumerate(rows("skills")):
        role = item.get("role")
        name = skill_name(item.get("path"), base)
        if role in ("design", "motion") and text(item.get("use")) and (
                name in ROLES[role] or (role == "motion" and name.startswith("gsap-"))):
            applied.add(role)
        else:
            gaps.append(f"skills[{i}] needs a matching SKILL.md or GUIDE.md and a concrete use")
    for role in sorted(ROLES.keys() - applied) if comparative else ():
        gaps.append(f"skills missing applied {role} specialist")

    mismatch = False
    selected = None
    if mode != "original":
        spec = record.get("fidelity", {})
        if not isinstance(spec, dict):
            raise ValueError("fidelity must be an object")
        selected = source(spec.get("reference"), base, moving=True)
        if not selected or selected not in observed:
            gaps.append("fidelity.reference must identify the observed motion")
        if mode == "adapt" and selected not in used:
            gaps.append("fidelity.reference must identify an observed motion marked use")
        require(spec, "fidelity", "platform target version alignment mechanism deviations acceptance")
        verify_source(spec, base, gaps, limits)
        mismatch = spec.get("aligned") is False
        params = spec.get("parameters", [])
        if not isinstance(params, list) or not all(isinstance(p, dict) for p in params):
            raise ValueError("fidelity.parameters must be an array of objects")
        if not params:
            gaps.append("fidelity requires parameter mappings for the selected effect")
        for i, param in enumerate(params):
            require(param, f"fidelity.parameters[{i}]", "name reference target")
    if stage == "review":
        result = record.get("review", {})
        if not isinstance(result, dict):
            raise ValueError("review must be an object")
        if static or "image" in result:
            from flow_board import screenshot
            try:
                screenshot(base, result.get("image"))
            except (ValueError, OSError) as error:
                gaps.append(f"review.image needs a local PNG/JPEG relative to the record: {error}")
        if static:
            require(result, "review", "target comparison")
        else:
            sequence(result, "review")
            require(result, "review", "target comparison replay reduced")
        if (len(observed) > 1 or "reference" in result) and source(
                result.get("reference"), base, moving=True) not in observed:
            gaps.append("review.reference must identify one observed motion source")
        mismatch |= result.get("matches") is False
        if mode != "original":
            if source(result.get("reference"), base, moving=True) != selected:
                gaps.append("review.reference differs from the selected motion")
            require(result, "review", "parameter_check performance")
        # An original can be measured against an approved prototype too. Honor all supplied failures.
        if "measurements" in result:
            raw = local_file(text(result["measurements"]), base)
            if not raw or raw.suffix.lower() != ".json":
                gaps.append("review.measurements needs a local JSON with both sampled tracks")
            else:
                delta = compare_file(raw)
                if not delta["matches"]:
                    mismatch = True
                    gaps.append("Measured motion mismatch: " + ", ".join(delta["issues"]))
        if "checkpoints" in result or (mode != "original" and "measurements" not in result):
            frames = result.get("checkpoints", [])
            if not isinstance(frames, list) or not all(isinstance(p, dict) for p in frames):
                raise ValueError("review.checkpoints must be an array of objects")
            if len({text(p.get("at")) for p in frames}) < 3:
                gaps.append("review needs measurements or three distinct observed checkpoints")
            for i, frame in enumerate(frames):
                require(frame, f"review.checkpoints[{i}]", "at expected actual")
                if frame.get("matches") is not True:
                    gaps.append(f"review.checkpoints[{i}] lacks a verified match")
                mismatch |= frame.get("matches") is False
        if result.get("matches") is not True:
            gaps.append("review needs a verified match after comparing the result with its target")

    if directed:
        mismatch |= check_direction(record, stage, base, observed, require, gaps)
    if curate:
        check_selection(record, base, require, gaps)
    if stage == "review" and (curate or flow):
        mismatch |= review_block(result, "visual", "composition craft effect continuity critique", require, gaps)
    if flow:
        mismatch |= check_flow(result, require, gaps)
    if mismatch:
        status = "mismatch"
    elif missing_brief:
        status = "incomplete"
    else:
        status = "limited" if limits else "incomplete" if gaps else "complete"
    return {"stage": stage, "profile": profile, "mode": mode, "status": status, "gaps": gaps, "limitations": limits,
            "motion_sources": source_count, "art_direction_checked": directed, "flow_checked": flow,
            "selection_checked": curate,
            "scope": "Checks records and supplied measurements. Does not prove observation, fidelity or approval."}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("record", nargs="?", default="-", help="UTF-8 JSON path or - for stdin")
    cli.add_argument("--stage", choices=("design", "review"), default="design")
    cli.add_argument("--mode", choices=MODES, help="required intent, otherwise use the record's mode")
    cli.add_argument("--art-direction", action="store_true",
                     help="require the design rationale and, at review, a critique of the rendered work")
    cli.add_argument("--curate", action="store_true",
                     help="require art direction, visual reference choices and review of the rendered result")
    cli.add_argument("--flow", action="store_true",
                     help="at review, require art direction, cross-state composition and a chained replay")
    args = cli.parse_args()
    try:
        path = None if args.record == "-" else Path(args.record)
        raw = sys.stdin.buffer.read() if path is None else path.read_bytes()
        record = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
        result = check(record, args.stage, path.parent if path else None, args.mode,
                       args.art_direction, args.flow, args.curate)
    except (ValueError, OSError, RuntimeError) as exc:
        cli.error(str(exc))
    print(json.dumps(result))
    return {"complete": 0, "incomplete": 1, "mismatch": 1, "limited": 3}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
