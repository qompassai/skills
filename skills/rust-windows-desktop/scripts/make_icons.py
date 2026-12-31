#!/usr/bin/env python3
"""Build a Windows icon set from one master PNG.

Usage:
    python3 make_icons.py <master.png> <out_dir> [--padding 0]
    python3 make_icons.py --demo <out_dir>          # draw a placeholder mark and build icons from it

Writes <out_dir>/icon.ico (16, 20, 24, 32, 40, 48, 64, 128, 256 px, 32-bit RGBA, the 256 entry
PNG-compressed) and <out_dir>/icon.png (256 px, for the window icon and `[bundle] icon`).
The master should be square, >= 256 px (1024 ideal) with transparent corners.

--padding N   shrink the artwork by N percent of the canvas on every side (default 0) before
              resizing, e.g. 8 for a master that touches its edges.
--demo DIR    also writes DIR/master.png (1024 px) first: a rounded square in the accent colour with
              a white glyph, so a new project has an icon on day one. Replace it with real artwork.

Requires Python 3.9+ and Pillow only.
"""
from __future__ import annotations

import argparse
import struct
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:  # pragma: no cover
    sys.exit("Pillow is required: pip install Pillow")

SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
ACCENT = (15, 108, 189, 255)  # matches --accent in fluent.css; change it with the CSS


def validate_master(img: Image.Image) -> list[str]:
    """Return warnings; raise ValueError when the master is unusable."""
    w, h = img.size
    if w != h:
        raise ValueError(f"master must be square, got {w}x{h}")
    if w < 256:
        raise ValueError(f"master must be at least 256 px, got {w}")
    warnings = []
    if w < 1024:
        warnings.append(f"master is {w}px; 1024px gives the sharpest result")
    if "A" not in img.getbands():
        warnings.append("master has no alpha channel; the icon will be an opaque square")
    else:
        corners = [img.getpixel(p)[3] for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]]
        if min(corners) > 8:
            warnings.append(
                "corners are opaque: Windows shows a full square tile. "
                "Use transparent rounded corners (about 22% radius) unless that is intended"
            )
    return warnings


def resize(img: Image.Image, px: int) -> Image.Image:
    out = img.resize((px, px), Image.LANCZOS)
    if px <= 32:
        # LANCZOS softens tiny sizes; a mild unsharp mask keeps edges crisp in the taskbar/title bar
        out = out.filter(ImageFilter.UnsharpMask(radius=0.6, percent=60, threshold=1))
    return out


def apply_padding(img: Image.Image, percent: float) -> Image.Image:
    if percent <= 0:
        return img
    w = img.size[0]
    inner = max(1, round(w * (1 - 2 * percent / 100)))
    canvas = Image.new("RGBA", img.size, (0, 0, 0, 0))
    scaled = img.resize((inner, inner), Image.LANCZOS)
    off = (w - inner) // 2
    canvas.paste(scaled, (off, off))
    return canvas


def write_ico(frames: dict[int, Image.Image], path: Path) -> None:
    """Write an ICO by hand so every entry is a PNG-compressed 32-bit RGBA image.

    (PNG entries are valid from Windows Vista on and avoid the BMP/AND-mask quirks; Pillow's own
    ICO writer picks its sizes less predictably.)
    """
    import io

    blobs = []
    for px in sorted(frames):
        buf = io.BytesIO()
        frames[px].save(buf, format="PNG", optimize=True)
        blobs.append((px, buf.getvalue()))
    header = struct.pack("<HHH", 0, 1, len(blobs))
    offset = 6 + 16 * len(blobs)
    directory = b""
    for px, data in blobs:
        dim = 0 if px >= 256 else px  # 0 means 256
        directory += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    path.write_bytes(header + directory + b"".join(d for _, d in blobs))


def ico_sizes(path: Path) -> list[int]:
    """Read the sizes back from the ICO directory."""
    data = path.read_bytes()
    reserved, kind, count = struct.unpack_from("<HHH", data, 0)
    if reserved != 0 or kind != 1:
        raise ValueError("not an ICO file")
    sizes = []
    for i in range(count):
        w = data[6 + 16 * i]
        sizes.append(256 if w == 0 else w)
    return sizes


def build(master_path: Path, out_dir: Path, padding: float = 0) -> None:
    img = Image.open(master_path).convert("RGBA")
    for w in validate_master(img):
        print(f"warning: {w}", file=sys.stderr)
    img = apply_padding(img, padding)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = {px: resize(img, px) for px in SIZES}
    ico = out_dir / "icon.ico"
    png = out_dir / "icon.png"
    write_ico(frames, ico)
    frames[256].save(png, format="PNG", optimize=True)
    # verify by re-opening
    with Image.open(ico) as check:
        pil_sizes = sorted(s[0] for s in check.ico.sizes())
    print(f"wrote {ico} ({ico.stat().st_size} bytes) sizes: {', '.join(map(str, ico_sizes(ico)))}")
    print(f"wrote {png} (256x256)")
    missing = sorted(set(SIZES) - set(pil_sizes))
    if missing:
        sys.exit(f"error: icon.ico is missing sizes {missing}")


def draw_demo_master(path: Path, accent=ACCENT) -> None:
    """A placeholder mark: rounded square in the accent colour with a white check-in-tile glyph."""
    n = 1024
    scale = 4  # draw at 4x and downsample for smooth edges
    s = n * scale
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = int(s * 0.04)
    d.rounded_rectangle([pad, pad, s - pad, s - pad], radius=int(s * 0.22), fill=accent)
    # glyph: a white document with a folded corner and two text lines
    x0, y0, x1, y1 = int(s * 0.30), int(s * 0.22), int(s * 0.70), int(s * 0.78)
    fold = int(s * 0.12)
    d.polygon([(x0, y0), (x1 - fold, y0), (x1, y0 + fold), (x1, y1), (x0, y1)], fill=(255, 255, 255, 255))
    d.polygon([(x1 - fold, y0), (x1, y0 + fold), (x1 - fold, y0 + fold)], fill=(255, 255, 255, 170))
    lh = int(s * 0.03)
    for k, frac in enumerate((0.50, 0.60, 0.70)):
        y = int(s * frac)
        right = x1 - int(s * 0.07) if k < 2 else x0 + int(s * 0.18)
        d.rounded_rectangle([x0 + int(s * 0.07), y - lh, right, y + lh], radius=lh, fill=accent)
    img = img.resize((n, n), Image.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, format="PNG")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Build icon.ico + icon.png from one master PNG.")
    p.add_argument("master", nargs="?", help="square master PNG, ideally 1024 px with transparent corners")
    p.add_argument("out_dir", nargs="?", help="output directory (e.g. assets)")
    p.add_argument("--padding", type=float, default=0, help="percent of the canvas to leave empty on each side")
    p.add_argument("--demo", metavar="OUT_DIR", help="draw a placeholder master and build icons from it")
    args = p.parse_args(argv)

    if args.demo:
        out = Path(args.demo)
        master = out / "master.png"
        draw_demo_master(master)
        print(f"wrote {master} (placeholder; replace with real artwork)")
        build(master, out, args.padding)
        return 0
    if not args.master or not args.out_dir:
        p.error("give <master.png> <out_dir>, or --demo <out_dir>")
    try:
        build(Path(args.master), Path(args.out_dir), args.padding)
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
