"""Compare same-size UI screenshots in RGBA space, optionally saving a mask."""

import argparse
import json
from pathlib import Path
import sys


def compare(reference, current, tolerance, diff=None):
    from PIL import Image, ImageChops

    with Image.open(reference) as a, Image.open(current) as b:
        if a.size != b.size:
            raise ValueError(f"Different pixel sizes: {a.size} and {b.size}. Recapture at matching settings.")
        if getattr(a, "is_animated", False) or getattr(b, "is_animated", False):
            raise ValueError("Use still images. Check motion separately.")
        delta = ImageChops.difference(a.convert("RGBA"), b.convert("RGBA"))
        peak = Image.new("L", a.size)
        for channel in delta.split():
            peak = ImageChops.lighter(peak, channel)
        mask = peak.point(lambda value: 255 if value > tolerance else 0)
        if diff is not None:
            if Path(diff).suffix.lower() != ".png":
                raise ValueError("Use a new .png path for the difference mask.")
            with open(diff, "xb") as output:
                mask.save(output, format="PNG")
        return {
            "size_px": a.size,
            "tolerance": tolerance,
            "max_channel_delta": peak.getextrema()[1],
            "different_pixels": mask.histogram()[255],
            "bbox_left_top_right_bottom_exclusive": mask.getbbox(),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("current")
    parser.add_argument("--tolerance", type=int, default=0, help="per-channel threshold (0-255)")
    parser.add_argument("--diff", help="write a new PNG mask, white where the threshold was exceeded")
    args = parser.parse_args()
    if not 0 <= args.tolerance <= 255:
        parser.error("--tolerance must be in the range 0-255")
    try:
        result = compare(args.reference, args.current, args.tolerance, args.diff)
    except ImportError:
        parser.error("Pillow is unavailable. Use an existing visual comparison tool.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result))
    return int(result["different_pixels"] > 0)


if __name__ == "__main__":
    sys.exit(main())
