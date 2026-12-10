"""FastAPI backend: serves study content, the web UI, and per-profile progress stored in SQLite.

build_static.py turns the same content into a static site (GitHub Pages) with no server.
"""

import hashlib
import json
import re
import sqlite3
import time
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from content import (
    ABBREVIATIONS, CARD_IMAGES, CARD_LINKS, DECK_QUESTIONS, DECKS, DISPLAY_REPLACEMENTS, FLASHCARDS, IMAGES,
    LAST_UPDATED, LICENCE_URLS, LICENCES, LINKS, NO_EXPAND, P4, PARTS, QUESTION_IMAGES, QUESTION_LINKS, QUESTIONS,
)

ROOT = Path(__file__).parent
DATA = ROOT / "data"
DB_PATH = ROOT / "progress.db"
MAX_PROGRESS_BYTES = 512_000
PROFILE_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,39}$")

MATERIALS = {"book": ("Our Common Bond (book)", DATA / "book.txt")} | {
    f"ep{i}": (f"Podcast – Episode {i}", DATA / f"podcast_ep{i}.txt") for i in range(1, 6)
}
# the podcast transcripts are git-ignored, so a fresh clone may not have them
MATERIALS = {k: v for k, v in MATERIALS.items() if v[1].exists()}


def _check_images() -> None:
    """Fail fast if an image mapping points at a missing card/question or image file."""
    fronts = {f for _, f, _ in FLASHCARDS}
    texts = {q for _, q, _, _ in QUESTIONS}
    for mapping, known, kind in ((CARD_IMAGES, fronts, "flashcard"), (QUESTION_IMAGES, texts, "question")):
        for text, keys in mapping.items():
            assert text in known, f"CARD/QUESTION_IMAGES: no {kind} with text {text!r}"
            for k in keys:
                assert k in IMAGES and (ROOT / "static" / "img" / f"{k}.jpg").exists(), f"missing image {k!r}"
    for mapping, known, kind in ((CARD_LINKS, fronts, "flashcard"), (QUESTION_LINKS, texts, "question")):
        for text, keys in mapping.items():
            assert text in known, f"CARD/QUESTION_LINKS: no {kind} with text {text!r}"
            for k in keys:
                assert k in LINKS, f"missing link {k!r}"


_check_images()


CREDITS = json.loads((DATA / "image_credits.json").read_text())  # photographer/licence for Wikimedia photos


def _imgs(keys: list[str]) -> list[dict]:
    return [{"src": f"static/img/{k}.jpg", "caption": expand(IMAGES[k]), "credit": _credit(k)} for k in keys]


def _links(keys: list[str]) -> list[dict]:
    return [{"label": LINKS[k][0], "href": LINKS[k][1]} for k in keys]


def _credit(k: str) -> dict | None:
    c = CREDITS.get(k)
    return c and {**c, "license": licence(c["license"]), "licenseUrl": LICENCE_URLS.get(c["license"], "")}


# longest first so "MPs" wins over "MP"
_ABBR_RE = re.compile(r"(?<!\w)(" + "|".join(sorted(map(re.escape, ABBREVIATIONS), key=len, reverse=True)) + r")(?!\w)")


def expand(text: str) -> str:
    """Show each abbreviation as 'Full name (ABBR)' the first time it appears in this text."""
    if not text or text in NO_EXPAND:
        return text
    for old, new in DISPLAY_REPLACEMENTS:
        text = text.replace(old, new)
    defined = {a for a, full in ABBREVIATIONS.items() if f"{full} ({a})" in text}

    def sub(m: re.Match) -> str:
        abbr = m.group(1)
        t, i, j = m.string, m.start(), m.end()
        if t[i - 1 : i] == "(" and t[j : j + 1] == ")":  # already written as "(ABBR)" after its full name
            defined.add(abbr)
            return abbr
        if abbr in defined:
            return abbr
        defined.add(abbr)
        return f"{ABBREVIATIONS[abbr]} ({abbr})"

    return _ABBR_RE.sub(sub, text)


def licence(short: str) -> str:
    return f"{LICENCES[short]} ({short})" if short in LICENCES else short


def _id(*parts: str) -> str:
    return hashlib.sha1("|".join(parts).encode()).hexdigest()[:10]


_card_id = {f: _id(p, f) for p, f, _ in FLASHCARDS}
for _k, _t, _fronts in DECKS:
    _missing = [f for f in _fronts if f not in _card_id]
    assert not _missing, f"DECKS[{_k!r}]: no flashcard with text {_missing}"
_q_id = {q: _id(p, q) for p, q, _, _ in QUESTIONS}
for _k, _texts in DECK_QUESTIONS.items():
    _missing = [t for t in _texts if t not in _q_id]
    assert not _missing, f"DECK_QUESTIONS[{_k!r}]: no question with text {_missing}"

CONTENT = {
    "lastUpdated": LAST_UPDATED,
    "parts": PARTS,
    "valuesPart": P4,
    # IDs and image/deck lookups use the original wording; what's displayed is expand()-ed
    "flashcards": [
        {"id": _id(p, f), "part": p, "front": expand(f), "back": expand(b), "images": _imgs(CARD_IMAGES.get(f, [])),
         "links": _links(CARD_LINKS.get(f, []))}
        for p, f, b in FLASHCARDS
    ],
    "questions": [
        {"id": _id(p, q), "part": p, "text": expand(q), "options": [expand(x) for x in o], "answer": expand(o[0]),
         "explanation": expand(e), "images": _imgs(QUESTION_IMAGES.get(q, [])),
         "links": _links(QUESTION_LINKS.get(q, []))}
        for p, q, o, e in QUESTIONS
    ],
    "materials": [{"key": k, "title": t} for k, (t, _) in MATERIALS.items()],
    "credits": [{"caption": expand(IMAGES[k]), **_credit(k)} for k in CREDITS],
    "decks": [
        {"key": k, "title": t, "ids": [_card_id[f] for f in fronts], "qids": [_q_id[q] for q in DECK_QUESTIONS.get(k, [])]}
        for k, t, fronts in DECKS
    ],
}


def db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS progress (profile TEXT PRIMARY KEY, data TEXT NOT NULL, updated_at REAL NOT NULL)"
    )
    return conn


def check_profile(profile: str) -> str:
    profile = profile.strip().lower()
    if not PROFILE_RE.match(profile):
        raise HTTPException(400, "Profile name must be 2–40 chars: letters, numbers, - or _")
    return profile


app = FastAPI(title="Citizenship Test Prep")


@app.get("/api/content")
def get_content():
    return CONTENT


@app.get("/api/material/{key}")
def get_material(key: str):
    if key not in MATERIALS:
        raise HTTPException(404)
    title, path = MATERIALS[key]
    return {"title": title, "text": path.read_text()}


@app.get("/api/progress/{profile}")
def get_progress(profile: str):
    profile = check_profile(profile)
    with closing(db()) as conn:
        row = conn.execute("SELECT data, updated_at FROM progress WHERE profile=?", (profile,)).fetchone()
    if not row:
        return {"profile": profile, "data": None, "updatedAt": 0}
    return {"profile": profile, "data": json.loads(row[0]), "updatedAt": row[1]}


@app.put("/api/progress/{profile}")
@app.post("/api/progress/{profile}")  # navigator.sendBeacon uses POST
async def put_progress(profile: str, request: Request):
    profile = check_profile(profile)
    body = await request.body()
    if len(body) > MAX_PROGRESS_BYTES:
        raise HTTPException(413, "Progress too large")
    try:
        data = json.loads(body)
    except ValueError:
        raise HTTPException(400, "Invalid JSON")
    if not isinstance(data, dict):
        raise HTTPException(400, "Progress must be an object")
    now = time.time()
    with closing(db()) as conn, conn:
        conn.execute(
            "INSERT INTO progress (profile, data, updated_at) VALUES (?, ?, ?) "
            "ON CONFLICT(profile) DO UPDATE SET data=excluded.data, updated_at=excluded.updated_at",
            (profile, json.dumps(data), now),
        )
    return {"ok": True, "updatedAt": now}


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


@app.get("/")
def index():
    # always revalidate the page so phones/iPads pick up new versions of app.js/styles.css
    return FileResponse(ROOT / "static" / "index.html", headers={"Cache-Control": "no-cache"})
