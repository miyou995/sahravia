"""Make small WebP copies of every photo for responsive <img srcset>.

Run on your own machine after adding or replacing a photo in static/images/:

    .venv/bin/pip install -r requirements-dev.txt
    .venv/bin/python tools/optimize_images.py

It writes static/images/opt/<name>-<width>.webp and static/images/opt/manifest.json.
Commit those files: the server only reads them and does not need Pillow.
"""

import json
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "static" / "images"
OUT = SRC / "opt"
WIDTHS = [480, 960, 1200, 1600]
QUALITY = 72
SKIP = {"logo-dark-original.jpg", "logo-light-original.jpg"}


def main():
    OUT.mkdir(exist_ok=True)
    manifest = {}
    for path in sorted(SRC.glob("*.jpg")):
        if path.name in SKIP:
            continue
        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            width, height = im.size
            widths = sorted({w for w in WIDTHS if w < width} | {min(width, WIDTHS[-1])})
            files = {}
            for w in widths:
                h = round(height * w / width)
                target = OUT / f"{path.stem}-{w}.webp"
                im.resize((w, h), Image.Resampling.LANCZOS).save(target, "WEBP", quality=QUALITY, method=6)
                files[w] = f"images/opt/{target.name}"
            manifest[f"images/{path.name}"] = {"width": width, "height": height, "files": files}
            before = path.stat().st_size // 1024
            after = (OUT / f"{path.stem}-{widths[min(1, len(widths) - 1)]}.webp").stat().st_size // 1024
            print(f"{path.name:28} {before:5} KB jpg -> {after:4} KB webp at {widths[min(1, len(widths) - 1)]}px")
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    make_logos()


def make_logos():
    """Small logo files: shown at most 70px (icon) and 30px (text) tall, saved at 2x for sharp screens."""
    for name, height in [("logo-icon", 140), ("logo-text", 60)]:
        with Image.open(SRC / f"{name}.png") as im:
            im = im.convert("RGBA")
            w = round(im.width * height / im.height)
            small = im.resize((w, height), Image.Resampling.LANCZOS)
            small.save(OUT / f"{name}.webp", "WEBP", quality=90, method=6)
            print(f"{name}.png {(SRC / f'{name}.png').stat().st_size // 1024} KB -> {(OUT / f'{name}.webp').stat().st_size // 1024} KB webp, {w}x{height}")
    with Image.open(SRC / "logo-icon.png") as im:
        im = im.convert("RGBA")
        side = max(im.size)
        square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        square.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
        square.resize((64, 64), Image.Resampling.LANCZOS).save(OUT / "favicon.png", optimize=True)
        square.resize((180, 180), Image.Resampling.LANCZOS).save(OUT / "apple-touch-icon.png", optimize=True)


if __name__ == "__main__":
    main()
