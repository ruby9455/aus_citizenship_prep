"""Build the static version of the app (for GitHub Pages): no server, progress stays in the browser.

Run:  uv run python build_static.py [out_dir]     (default: site/)
Then open it locally with:  python3 -m http.server -d site 8000
"""

import json
import shutil
import sys
from pathlib import Path

from server import CONTENT, MATERIALS, ROOT

out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "site")
if out.exists():
    shutil.rmtree(out)
shutil.copytree(ROOT / "static", out / "static")
(out / "static" / "index.html").unlink()

html = (ROOT / "static" / "index.html").read_text()
assert '<html lang="en">' in html
(out / "index.html").write_text(html.replace('<html lang="en">', '<html lang="en" data-static="1">', 1))

(out / "content.json").write_text(json.dumps(CONTENT, ensure_ascii=False, separators=(",", ":")))
(out / "materials").mkdir()
for key, (title, path) in MATERIALS.items():
    (out / "materials" / f"{key}.json").write_text(json.dumps({"title": title, "text": path.read_text()}, ensure_ascii=False))
(out / ".nojekyll").write_text("")

print(f"Built {out}: {len(CONTENT['questions'])} questions, {len(CONTENT['flashcards'])} flashcards, materials: {', '.join(MATERIALS)}")
