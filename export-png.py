#!/usr/bin/env python3
"""
BlockRun.ai Brand Kit: write every logo file from the three drawings in index.html.

index.html holds the logo once, as three <symbol> elements:

    mark    the logo
    small   the simplified logo, for 32 px and below
    word    the logo with the name beside it

The brand kit page builds its downloads from those in the browser. This script
builds the same files on disk, so svg/, png/, wordmark/, favicon/ and social/
hold the current logo and a README, a site or a package can link to them.

Until 2027-01-01 those folders still held the previous logo (now in v1/),
because this script read its own copies of the drawing in svg/ and nobody
redrew them. It now reads index.html and nothing else, so a change to the
drawing there reaches every file the next time this runs.

Usage:
    pip install cairosvg pillow
    python export-png.py            # write every file
    python export-png.py --check    # exit 1 if a file on disk is out of date
"""

import io
import re
import sys
from pathlib import Path

try:
    import cairosvg
    from PIL import Image
except ImportError:
    print("Please install dependencies:")
    print("  pip install cairosvg pillow")
    sys.exit(1)

ROOT = Path(__file__).parent

# Brand colors (README.md, "Brand Colors").
BLACK = "#0F1419"
WHITE = "#FFFFFF"
BLUE = "#2563EB"
PURE_BLACK = "#000000"  # the page's dark background

# File-name word for each color. "primary" is the blue logo and has been since
# v1; the name is kept so existing links to logo-primary-*.png keep working.
VARIANTS = {"black": BLACK, "white": WHITE, "primary": BLUE}

SIZES = [16, 32, 48, 64, 128, 256, 512, 1024]
WORDMARK_HEIGHTS = [50, 100, 200, 400]
FAVICON_SIZES = [16, 32, 48, 180, 192, 512]

# "At 32px and below, use the simplified favicon version." (Usage Guidelines)
SMALL_MAX = 32


def read_symbols():
    """The three drawings, exactly as index.html has them."""
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    symbols = {}
    for name in ("mark", "small", "word"):
        m = re.search(r'<symbol id="%s" viewBox="([^"]+)">(.*?)</symbol>' % name, html, re.S)
        if not m:
            sys.exit(f"index.html has no <symbol id=\"{name}\">; nothing was written")
        paths = []
        for tag in re.findall(r"<path[^>]*>", m.group(2)):
            d = re.search(r'\sd="([^"]+)"', tag)
            if not d:
                sys.exit(f"a <path> in symbol \"{name}\" has no d attribute")
            paths.append(("fill-rule" in tag, d.group(1)))
        if not paths:
            sys.exit(f"symbol \"{name}\" has no paths")
        symbols[name] = (m.group(1), paths)
    return symbols


SYMBOLS = read_symbols()


def svg_of(kind, color):
    """Same markup as svgOf() in index.html, so a file here equals a download there."""
    view_box, paths = SYMBOLS[kind]
    body = "".join(
        f'<path fill="{color}"' + (' fill-rule="evenodd"' if even_odd else "") + f' d="{d}"/>'
        for even_odd, d in paths
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box}">{body}</svg>'


def kind_for(size):
    return "small" if size <= SMALL_MAX else "mark"


def raster(kind, color, width, height):
    data = cairosvg.svg2png(bytestring=svg_of(kind, color).encode(), output_width=width, output_height=height)
    return Image.open(io.BytesIO(data)).convert("RGBA")


def on_background(kind, color, width, height, background, logo=None):
    """The logo centred on a solid background; `logo` is its side, default the full canvas."""
    side = logo or min(width, height)
    canvas = Image.new("RGBA", (width, height), background)
    mark = raster(kind, color, side, side)
    canvas.alpha_composite(mark, ((width - side) // 2, (height - side) // 2))
    return canvas.convert("RGB")


def png_bytes(image):
    out = io.BytesIO()
    image.save(out, format="PNG", optimize=True)
    return out.getvalue()


def build():
    """Every file this kit ships, as {relative path: bytes}."""
    files = {}

    # Vector sources.
    for name, color in VARIANTS.items():
        files[f"svg/logo-{name}.svg"] = svg_of("mark", color).encode()
        files[f"svg/logo-small-{name}.svg"] = svg_of("small", color).encode()
        files[f"svg/wordmark-{name}.svg"] = svg_of("word", color).encode()

    # Logos on a transparent background.
    for name, color in VARIANTS.items():
        for size in SIZES:
            files[f"png/logo-{name}-{size}.png"] = png_bytes(raster(kind_for(size), color, size, size))

    # Logos on a solid background.
    backgrounds = {
        "black-on-white": (BLACK, WHITE),
        "primary-on-white": (BLUE, WHITE),
        "white-on-black": (WHITE, PURE_BLACK),
        "white-on-blue": (WHITE, BLUE),
    }
    for name, (color, background) in backgrounds.items():
        for size in SIZES:
            files[f"png/logo-{name}-{size}.png"] = png_bytes(on_background(kind_for(size), color, size, size, background))

    # Wordmarks, by height. The width follows the drawing's own proportions.
    _, _, word_w, word_h = (float(n) for n in SYMBOLS["word"][0].split())
    for name, color in VARIANTS.items():
        for height in WORDMARK_HEIGHTS:
            width = round(height * word_w / word_h)
            files[f"wordmark/wordmark-{name}-{height}h.png"] = png_bytes(raster("word", color, width, height))

    # Favicons: black on transparent, as the page's "Download All Favicons" makes them.
    favicons = {size: raster(kind_for(size), BLACK, size, size) for size in FAVICON_SIZES}
    for size, image in favicons.items():
        files[f"favicon/favicon-{size}.png"] = png_bytes(image)
    ico = io.BytesIO()
    favicons[48].save(ico, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)],
                      append_images=[favicons[16], favicons[32]])
    files["favicon/favicon.ico"] = ico.getvalue()
    # iOS paints a transparent icon on black, which would hide a black logo, so
    # this one is opaque: the logo at three quarters of the tile, on white.
    files["favicon/apple-touch-icon.png"] = png_bytes(on_background("mark", BLACK, 180, 180, WHITE, logo=136))

    # Social: the page's four presets. profile-400 and twitter-profile-400 keep
    # their v1 names and are the dark profile picture.
    dark_profile = png_bytes(on_background("mark", WHITE, 400, 400, PURE_BLACK, logo=240))
    files["social/profile-400.png"] = dark_profile
    files["social/twitter-profile-400.png"] = dark_profile
    files["social/profile-light-400.png"] = png_bytes(on_background("mark", BLACK, 400, 400, WHITE, logo=240))
    files["social/og-image-1200x630.png"] = png_bytes(on_background("mark", WHITE, 1200, 630, PURE_BLACK, logo=300))
    files["social/og-image-light-1200x630.png"] = png_bytes(on_background("mark", BLACK, 1200, 630, WHITE, logo=300))

    return files


def main():
    files = build()
    if "--check" in sys.argv:
        stale = [p for p, data in files.items() if not (ROOT / p).exists() or (ROOT / p).read_bytes() != data]
        if stale:
            print(f"{len(stale)} file(s) do not match index.html. Run: python export-png.py")
            for p in stale:
                print("  " + p)
            sys.exit(1)
        print(f"{len(files)} files match index.html.")
        return
    for path, data in files.items():
        target = ROOT / path
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)
    print(f"Wrote {len(files)} files from index.html.")


if __name__ == "__main__":
    main()
