"""Build an offline comparison board beside local stills and optional prototypes."""

import argparse
import html
import json
from pathlib import Path
import string
import struct
from urllib.parse import quote


def local_file(root, name, suffixes):
    # Require portable relative URLs. Never follow a parent traversal or a web link.
    parts = name.replace("\\", "/").split("/")
    if ":" in name or any(p in ("", "..") for p in parts):
        raise ValueError(f"Use a relative path under the board's folder: {name!r}")
    path = root.joinpath(*parts)
    if (path.suffix.lower() not in suffixes or not path.resolve().is_relative_to(root)
            or not path.is_file() or not path.stat().st_size):
        raise ValueError(f"Expected a nonempty local {suffixes} file: {name!r}")
    return path, quote(path.relative_to(root).as_posix())


def png_size(path):
    """Inspect the envelope only. The viewer requires every image to decode."""
    with path.open("rb") as src:
        if src.read(16) != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
            raise ValueError(f"Expected a PNG screenshot: {path}")
        size = struct.unpack(">II", src.read(8))
        src.seek(33)  # signature and IHDR
        data = False
        while True:
            length, tag = struct.unpack(">I4s", src.read(8))
            if tag == b"acTL":
                raise ValueError(f"Use a still PNG, not an animated image: {path}")
            if tag == b"IEND":
                if not data or not min(size) or length or len(src.read(5)) != 4:
                    raise ValueError(f"Invalid PNG: {path}")
                return size
            data |= tag == b"IDAT" and length > 0
            src.seek(length + 4, 1)


def build(output, title, items, lang="zh"):
    if output.suffix.lower() != ".html" or not title.strip() or len(items) < 2:
        raise ValueError("Supply a new .html file, a title and two or more --item entries.")
    root = output.parent.resolve(strict=True)
    views = []
    size = None
    for item in items:
        if len(item) not in (2, 3):
            raise ValueError("--item takes LABEL PNG [PROTOTYPE.html]")
        label = item[0].strip()
        if not label or any(entry["label"] == label for entry in views):
            raise ValueError("Each label must be nonempty and unique.")
        path, image = local_file(root, item[1], (".png",))
        dims = png_size(path)
        if size and size != dims:
            raise ValueError(f"Different pixel sizes: {size} and {dims}. Recapture at matching settings.")
        size = dims
        proto = local_file(root, item[2], (".html", ".htm"))[1] if len(item) == 3 else None
        views.append(dict(label=label, image=image, proto=proto))

    template = Path(__file__).with_name("review_board.html").read_text(encoding="utf-8")
    page = string.Template(template).substitute(
        title=html.escape(title), lang=lang, width=size[0], height=size[1],
        views=json.dumps(views).replace("<", r"\u003c"),
    )
    with output.open("x", encoding="utf-8") as file:
        file.write(page)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new .html path in the preview directory")
    parser.add_argument("--title", required=True, help="scenario, version and viewport")
    parser.add_argument("--lang", choices=("zh", "en"), default="zh")
    parser.add_argument("--item", required=True, action="append", nargs="+",
                        help="LABEL PNG [PROTOTYPE.html], paths relative to the output folder")
    args = parser.parse_args()
    try:
        build(args.output, args.title, args.item, args.lang)
    except struct.error:
        parser.error("Truncated PNG screenshot.")
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps({"board": str(args.output), "items": len(args.item)}))


if __name__ == "__main__":
    main()
