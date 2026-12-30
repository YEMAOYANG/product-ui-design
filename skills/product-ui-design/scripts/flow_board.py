"""Build a self-contained visual comparison of local UI states. No network or dependencies."""

import argparse
from base64 import b64encode
from html import escape
import json
from pathlib import Path
import stat
import struct

from compare_motion import unique
from review_board import png_size


ROLES = {"entry": "首屏", "next": "下一步", "exception": "异常与边界", "recovery": "恢复与返回", "complete": "完成"}
NOTES = {"layout": "布局", "focus": "焦点", "motion": "动效", "action": "操作", "result": "结果"}


def local(name, *, root=None):
    """Reject remote names and linked components before following them."""
    value = str(name).replace("\\", "/")
    path = Path(value)
    if (value.startswith("//") or ":" in value[len(path.drive):] or ".." in path.parts
            or (path.drive and not path.is_absolute()) or (root and path.anchor)):
        raise ValueError("Use local paths and keep screenshots under their JSON folder.")
    path = (root or Path.cwd()) / path
    for part in reversed((path, *path.parents)):
        info = part.lstat()
        flags = getattr(info, "st_file_attributes", 0)
        if stat.S_ISLNK(info.st_mode) or flags & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0):
            raise ValueError("Use plain files without links or junctions.")
    return path


def jpeg_envelope(raw):
    """Check frame, nonzero dimensions, scan and end marker. Browser verifies decoding."""
    if not raw.startswith(b"\xff\xd8") or not raw.endswith(b"\xff\xd9"):
        return False
    pos, frame = 2, False
    while pos + 4 < len(raw) and raw[pos] == 255:
        code = raw[pos + 1]
        if code == 255:
            pos += 1
            continue
        size = int.from_bytes(raw[pos + 2:pos + 4], "big")
        if size < 2 or pos + 2 + size > len(raw) - 2:
            return False
        if code in (192, 193, 194):
            frame = size >= 11 and min(struct.unpack_from(">HH", raw, pos + 5)) > 0
        if code == 218:
            return frame and size >= 8 and pos + 2 + size < len(raw) - 2
        pos += 2 + size
    return False


def screenshot(root, value):
    if not isinstance(value, str) or not value:
        raise ValueError("Each state needs a relative image path.")
    path = local(value, root=root)
    if not path.is_file():
        raise ValueError("Expected a screenshot file.")
    if path.suffix.lower() == ".png":
        png_size(path)
        mime, raw = "png", path.read_bytes()
    elif path.suffix.lower() in (".jpg", ".jpeg") and jpeg_envelope(raw := path.read_bytes()):
        mime = "jpeg"
    else:
        raise ValueError("Use PNG or JPEG screenshots.")
    return f"data:image/{mime};base64," + b64encode(raw).decode("ascii")


def project(name, index):
    path = local(name)
    if path.suffix.lower() != ".json" or not path.is_file():
        raise ValueError("Expected a JSON record.")
    record = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    review = record.get("review") if isinstance(record, dict) else None
    flow = review.get("flow") if isinstance(review, dict) else None
    if not isinstance(flow, list) or not flow:
        raise ValueError("Supply a non-empty review.flow array.")
    task = record.get("task")
    title = escape(task) if isinstance(task, str) else ""
    cells = {key: [] for key in ROLES}
    for state in flow:
        role = state.get("role") if isinstance(state, dict) else None
        if not isinstance(role, str) or role not in cells:
            raise ValueError("Unknown flow role.")
        data = screenshot(path.parent, state.get("image"))
        notes = "".join(f"<p><b>{label}</b>{escape(state[key])}</p>" for key, label in NOTES.items()
                        if isinstance(state.get(key), str) and state[key].strip())
        label = f"{index:02d} · {ROLES[role]} · {len(cells[role]) + 1}"
        cells[role].append(f'<figure><button><img alt="{label}" src="{data}"></button>'
                           f'<figcaption>{notes}</figcaption></figure>')
    head = f'<th scope="row">{index:02d}<span class="task">{title}</span></th>'
    body = "".join("<td>" + ("".join(shots) or "—") + "</td>" for shots in cells.values())
    return f"<tr>{head}{body}</tr>", len(flow)


def build(output, records):
    value = str(output).replace("\\", "/")
    dest = Path(value)
    if value.startswith("//") or dest.suffix.lower() != ".html" or not records or ":" in dest.name:
        raise ValueError("Supply a new .html file and one or more JSON records.")
    dest = local(dest.parent) / dest.name
    rows, counts = zip(*(project(record, i) for i, record in enumerate(records, 1)))
    headings = "".join(f'<th scope="col">{title}</th>' for title in ROLES.values())
    template = Path(__file__).with_name("flow_board.html").read_text(encoding="utf-8")
    page = template.replace("<!--columns-->", headings).replace("<!--rows-->", "".join(rows))
    with dest.open("x", encoding="utf-8") as stream:
        stream.write(page)
    return {"projects": len(rows), "screens": sum(counts)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="New local HTML file")
    parser.add_argument("records", nargs="+", help="Local JSON records with review.flow screenshots")
    args = parser.parse_args()
    try:
        report = build(args.output, args.records)
    except FileExistsError:
        parser.error("Choose a new output file.")
    except (OSError, RuntimeError, ValueError, struct.error):
        parser.error("Check local paths, unique JSON keys, review.flow roles and relative PNG/JPEG images.")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
