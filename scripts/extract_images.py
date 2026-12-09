"""Extract the study images (flags, Coat of Arms, symbols, map…) from the official PDF.

Run:  uv run --with pymupdf python scripts/extract_images.py
Writes web-sized files into static/img/. Only needed once (outputs are kept in the repo).
"""

from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "our-common-bond-testable.pdf"
OUT = ROOT / "static" / "img"

# name -> (1-based page, image xref | clip Rect in PDF points)
IMAGES = {
    "map": (12, pymupdf.Rect(60, 160, 490, 530)),
    "flag-nsw": (13, 83),
    "flag-vic": (13, 85),
    "flag-qld": (13, 87),
    "flag-wa": (13, 89),
    "flag-sa": (13, 91),
    "flag-tas": (13, 93),
    "flag-act": (13, 95),
    "flag-nt": (13, 97),
    "flag-australia": (16, 112),
    "flag-aboriginal": (16, 114),
    "flag-tsi": (16, 116),
    "coat-of-arms": (17, 123),
    "national-colours": (17, pymupdf.Rect(315, 524, 530, 594)),
    "wattle": (17, 132),
    "opal": (17, 134),
    "constitution": (27, 175),
    "king": (28, 180),
    "house-of-reps": (30, 186),
    "senate": (30, 188),
}
MAX_WIDTH_PX = 720


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF)
    for name, (pno, src) in IMAGES.items():
        page = doc[pno - 1]
        rect = src if isinstance(src, pymupdf.Rect) else page.get_image_rects(src)[0]
        rect = rect & page.rect  # some images bleed off the page edge
        dpi = min(300, int(MAX_WIDTH_PX / (rect.width / 72)))
        pix = page.get_pixmap(clip=rect, dpi=dpi, alpha=False)
        path = OUT / f"{name}.jpg"
        pix.save(path, jpg_quality=82)
        print(f"{path.relative_to(ROOT)}  {pix.width}x{pix.height}  {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
