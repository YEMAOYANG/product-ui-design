"""Describe color area and coarse edge placement on a pair of local screenshots."""
import argparse
import json
from pathlib import Path

GRID = 6


def describe(image):
    from PIL import ImageChops

    width, height = image.size
    if min(image.size) < GRID or width * height > 24_000_000:
        raise ValueError("Use a screen-sized capture (at least 6x6 and at most 24 MP).")
    if getattr(image, "is_animated", False):
        raise ValueError("Use a still frame for each design.")
    if image.mode not in ("RGB", "L") or "transparency" in image.info:
        if image.convert("RGBA").getchannel("A").getextrema()[0] < 255:
            raise ValueError("Capture the UI on its intended opaque background.")
    rgb = image.convert("RGB")
    # Group small variations in flat surfaces while keeping the bin centers explicit.
    bins = rgb.point([v // 16 * 16 + 8 for v in range(256)] * 3)
    colors = sorted(bins.getcolors(4096), reverse=True)
    swatches = [{"bin_center": "#%02X%02X%02X" % color, "area_pct": round(100 * n / (width * height), 2)}
                for n, color in colors[:5]]
    # Absolute luma differences to the preceding pixel along each axis, no wrap.
    gray = rgb.convert("L")
    dx = ImageChops.difference(gray, ImageChops.offset(gray, 1, 0))
    dy = ImageChops.difference(gray, ImageChops.offset(gray, 0, 1))
    dx.paste(0, (0, 0, 1, height))
    dy.paste(0, (0, 0, width, 1))
    edges = ImageChops.lighter(dx, dy)
    mass = []
    for y in range(GRID):
        for x in range(GRID):
            box = (x * width // GRID, y * height // GRID,
                   (x + 1) * width // GRID, (y + 1) * height // GRID)
            mass.append(sum(i * n for i, n in enumerate(edges.crop(box).histogram())))
    total = sum(mass)
    return swatches, [v / total for v in mass] if total else None


def compare(left, right):
    from PIL import Image

    with Image.open(left) as a, Image.open(right) as b:
        if a.size != b.size:
            raise ValueError("Match the viewport and pixel density before comparing.")
        first, second = describe(a), describe(b)

    def report(pair):
        colors, mass = pair
        rows = [[round(100 * v, 2) for v in mass[i:i + GRID]]
                for i in range(0, len(mass), GRID)] if mass else None
        return {"top_color_bins": colors, "edge_share_pct": rows}

    overlap = None
    if first[1] and second[1]:
        overlap = round(100 * sum(min(x, y) for x, y in zip(first[1], second[1])), 2)
    return {"size_px": a.size, "first": report(first), "second": report(second),
            "edge_overlap_pct": overlap,
            "scope": "6x6 luma edge distributions and RGB bins only. Inspect the original screens. "
                     "Similar textures and text density can obscure layout differences."}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("first", type=Path)
    cli.add_argument("second", type=Path)
    args = cli.parse_args()
    try:
        result = compare(args.first, args.second)
    except ImportError:
        cli.error("Pillow is unavailable. Compare the two screens visually.")
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
