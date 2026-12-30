"""Compare coarse edge and color placement directly and with the second grid mirrored."""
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
    # Hue-independent colorfulness locates accents even when the palette was swapped.
    r, g, b = rgb.split()
    hi = ImageChops.lighter(ImageChops.lighter(r, g), b)
    lo = ImageChops.darker(ImageChops.darker(r, g), b)
    return swatches, distribution(edges), distribution(ImageChops.subtract(hi, lo))


def distribution(channel):
    width, height = channel.size
    mass = []
    for y in range(GRID):
        for x in range(GRID):
            box = (x * width // GRID, y * height // GRID,
                   (x + 1) * width // GRID, (y + 1) * height // GRID)
            mass.append(sum(i * n for i, n in enumerate(channel.crop(box).histogram())))
    total = sum(mass)
    return [v / total for v in mass] if total else None


def overlap(first, second, *, mirror=False):
    if not first or not second:
        return None
    if mirror:
        second = [v for i in range(0, len(second), GRID) for v in reversed(second[i:i + GRID])]
    return round(100 * sum(min(x, y) for x, y in zip(first, second)), 2)


def compare(left, right):
    from PIL import Image

    with Image.open(left) as a, Image.open(right) as b:
        if a.size != b.size:
            raise ValueError("Match the viewport and pixel density before comparing.")
        first, second = describe(a), describe(b)

    def grid(mass):
        return [[round(100 * v, 2) for v in mass[i:i + GRID]]
                for i in range(0, len(mass), GRID)] if mass else None

    def report(pair):
        colors, edges, chroma = pair
        return {"top_color_bins": colors, "edge_share_pct": grid(edges), "chroma_share_pct": grid(chroma)}

    return {"size_px": a.size, "first": report(first), "second": report(second),
            "edge_overlap_pct": overlap(first[1], second[1]),
            "mirrored_edge_overlap_pct": overlap(first[1], second[1], mirror=True),
            "chroma_overlap_pct": overlap(first[2], second[2]),
            "mirrored_chroma_overlap_pct": overlap(first[2], second[2], mirror=True),
            "scope": "6x6 luma edge and RGB range distributions. Mirrored flips grid columns. "
                     "Inspect both screens. Texture, text and broad tints can dominate these signals."}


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
