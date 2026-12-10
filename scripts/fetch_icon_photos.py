"""Download photos of each state/territory's icons from Wikimedia Commons (freely licensed).

Run:  uv run --no-project --with pillow python scripts/fetch_icon_photos.py
Writes static/img/<key>.jpg and data/image_credits.json (photographer + licence, shown in the app).
Only needed once — outputs are kept in the repo.
"""

import html
import io
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "static" / "img"
CREDITS = ROOT / "data" / "image_credits.json"
UA = {"User-Agent": "citizenship-study-app/1.0 (personal study tool)"}
MAX_WIDTH = 720

# key -> Wikimedia Commons file name (hand-picked: each clearly shows the icon)
PHOTOS = {
    "nsw-opera-house": "Sydney_Opera_House_2026.jpg",
    "nsw-harbour-bridge": "Sydney_Harbour_Bridge-16_October_2025.jpg",
    "vic-mcg": "2017_AFL_Grand_Final_panorama_during_national_anthem.jpg",
    "vic-12-apostles": "The_Twelve_Apostles_2011.jpg",
    "vic-royal-exhibition": "Royal_exhibition_building_tulips_straight.jpg",
    "qld-great-barrier-reef": "Heart Reef and Lagoon Great Barrier Reef.jpg",
    "wa-ningaloo": "00 1870 Ningaloo Reef - Westaustralien.jpg",
    "wa-margaret-river": "Gralyn Winery, Margaret River, Australia.jpg",
    "wa-kimberley": "A Bungle Bungle Nationalpark (Kimberleys - Australien).jpg",
    "sa-barossa": "Barossa_Valley_South_Australia.jpg",
    "sa-flinders-ranges": "Flinders_Ranges_SA_5434,_Australia_-_panoramio_(21).jpg",
    "tas-cradle-mountain": "Cradle_Mountain_Behind_Dove_Lake.jpg",
    "tas-port-arthur": "PortArthurPenitentiary.jpg",
    "tas-bay-of-fires": "Bay_of_Fires-15.jpg",
    "nt-uluru": "ULURU.jpg",
    "nt-kata-tjuta": "Aerial_Kata_Tjuta_olgas4799.jpg",
    "nt-kings-canyon": "Kings_Canyon_NT_view.jpg",
    "act-parliament-house": "Parliament_House_at_dusk,_Canberra_ACT.jpg",
    "act-high-court": "High Court of Australia building, Canberra 03.jpg",
    "opal": "16.42cts_Lightning_Ridge_black_Opal.JPG",
    "constitution": "CommonwealthOfAustraliaConstitutionAct-NAA.jpg",
    "king": "King_Charles_III_(July_2023).jpg",
}


def fetch(url: str, retries: int = 5) -> bytes:
    for attempt in range(retries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == retries - 1:
                raise
            time.sleep(10 * (attempt + 1))  # Wikimedia rate limit


def strip_html(s: str | None) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def main() -> None:
    credits = {}
    for key, name in PHOTOS.items():
        q = urllib.parse.urlencode({
            "action": "query", "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 960,
            "titles": "File:" + name, "format": "json",
        })
        page = next(iter(json.loads(fetch("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values()))
        info = page["imageinfo"][0]
        meta = info["extmetadata"]

        img = Image.open(io.BytesIO(fetch(info["thumburl"]))).convert("RGB")  # re-encode: drops EXIF/GPS
        if img.width > MAX_WIDTH:
            img = img.resize((MAX_WIDTH, round(img.height * MAX_WIDTH / img.width)), Image.LANCZOS)
        out = IMG_DIR / f"{key}.jpg"
        img.save(out, "JPEG", quality=80, optimize=True, progressive=True)

        artist = strip_html(meta.get("Artist", {}).get("value")) or "Unknown"
        credits[key] = {
            "artist": artist if len(artist) <= 60 else artist[:57] + "…",
            "license": strip_html(meta.get("LicenseShortName", {}).get("value")),
            "source": info["descriptionurl"],
        }
        print(f"{out.relative_to(ROOT)}  {img.width}x{img.height}  {out.stat().st_size // 1024} KB  "
              f"{credits[key]['license']} · {credits[key]['artist']}")
        time.sleep(1)

    CREDITS.write_text(json.dumps(credits, indent=1, ensure_ascii=False) + "\n")
    print("wrote", CREDITS.relative_to(ROOT))


if __name__ == "__main__":
    main()
