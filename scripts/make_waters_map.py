"""Make static/img/map-waters.jpg: the book's map of Australia, labelled with the
Torres Strait, Coral Sea, Bass Strait and Great Australian Bight.

Run:  uv run --no-project --with pymupdf --with pillow python scripts/make_waters_map.py
"""

import io
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "our-common-bond-testable.pdf"
OUT = ROOT / "static" / "img" / "map-waters.jpg"

CLIP = pymupdf.Rect(20, 135, 575, 545)  # page 12 map, with extra sea around the coast (PDF points)
DPI = 144                                # 2 px per point -> 1110 x 820 px
BLUE = (21, 101, 192)

# label text, anchor point for the text (px), optional pointer line from text to (x, y)
LABELS = [
    ("Torres Strait", (712, 40), (670, 60)),
    ("Coral Sea", (880, 210), None),
    ("Great Australian Bight", (150, 596), (410, 530)),
    ("Bass Strait", (520, 690), (728, 683)),
]


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def main() -> None:
    page = pymupdf.open(PDF)[11]
    pix = page.get_pixmap(clip=CLIP, dpi=DPI, alpha=False)
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, img.width, 52], fill="white")                        # page text above the map
    d.rectangle([0, img.height - 12, img.width, img.height], fill="white")  # rule line below it

    f = font(30)
    for text, (x, y), target in LABELS:
        box = d.textbbox((x, y), text, font=f)
        if target:
            # pointer from the point on the label's box nearest the target
            sx = min(max(target[0], box[0] - 4), box[2] + 4)
            sy = min(max(target[1], box[1] - 4), box[3] + 4)
            d.line([(sx, sy), target], fill=BLUE, width=3)
            d.ellipse([target[0] - 6, target[1] - 6, target[0] + 6, target[1] + 6], fill=BLUE)
        d.text((x, y), text, font=f, fill=BLUE, stroke_width=4, stroke_fill="white")

    img.save(OUT, "JPEG", quality=85, optimize=True)
    print(f"{OUT.relative_to(ROOT)}  {img.width}x{img.height}  {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
