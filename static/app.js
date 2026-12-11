"use strict";

/* ====================================================================== state */
// STATIC = the GitHub Pages build (no server): content comes from JSON files and progress stays in this browser.
const STATIC = document.documentElement.dataset.static === "1";
let C = null;            // content from api/content (or content.json)
let P = null;            // progress (synced to server, or kept in this browser)
let profile = null;
let serverTs = 0;        // updatedAt of the last progress we loaded/saved
let saveTimer = null;
let saving = false;

const ui = {             // per-device UI state (not synced)
  view: "home",
  flipped: false,
  quizParts: null,
  quizDeck: null,         // focus deck key for the quiz, or null = by part
  quizMode: "all",
  quizCount: 10,
  material: "book",
  cardsDone: new Set(),   // "include known" mode: cards finished this round
  query: "",
  filtersOpen: false,     // flashcard filter sheet
};
const materialCache = {};

const $ = (s, el = document) => el.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const shortPart = (p) => p.split(" – ")[0];
const partName = (p) => p.split(" – ")[1] || p;
const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const pct = (n, d) => (d ? Math.round((100 * n) / d) : 0);
const LETTERS = "ABCDEFGH";
const FEEDBACK_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfi_4-W55fOQBVIhaoxxjo6CtEp1O6Tlemz5blBObnH16mAEA/viewform";
const LIKES_API_URL = "https://script.google.com/macros/s/AKfycbyfOdb2IeWS3aepYClQmvQTZoAOmwu52ynm_1KipUlqcttvmXOuus4MOtF36TqcH_sc/exec";
function reportQuestionUrl(text) {
  const p = new URLSearchParams({
    usp: "pp_url",
    "entry.1313967676": "Question or answer mistake",
    "entry.255337097": text,
  });
  return `${FEEDBACK_FORM_URL}?${p.toString()}`;
}

const freshProgress = () => ({ v: 1, cards: {}, qstats: {}, tests: [], quiz: null, test: null, cardParts: null, cardOrder: [] });

/* ====================================================================== sync */
function setDot(cls, title) {
  const d = $("#syncDot");
  d.className = "dot " + cls;
  d.title = title;
}

async function api(path, opts) {
  const r = await fetch(path, opts);
  if (!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || r.statusText);
  return r.json();
}

function cacheKey() { return "progress:" + profile; }

async function loadProgress() {
  if (STATIC) {
    const cached = localStorage.getItem(cacheKey());
    P = Object.assign(freshProgress(), cached ? JSON.parse(cached) : {});
    setDot("ok", "Saved in this browser");
    return;
  }
  setDot("saving", "Loading…");
  try {
    const r = await api("api/progress/" + encodeURIComponent(profile));
    serverTs = r.updatedAt;
    P = Object.assign(freshProgress(), r.data || {});
    setDot("ok", "Synced");
  } catch (e) {
    // offline: fall back to this device's cached copy
    const cached = localStorage.getItem(cacheKey());
    P = Object.assign(freshProgress(), cached ? JSON.parse(cached) : {});
    setDot("err", "Offline – using this device's copy");
  }
}

function save() {
  try { localStorage.setItem(cacheKey(), JSON.stringify(P)); } catch {}
  if (STATIC) { setDot("ok", "Saved in this browser"); return; }
  setDot("saving", "Saving…");
  clearTimeout(saveTimer);
  saveTimer = setTimeout(flush, 500);
}

async function flush() {
  clearTimeout(saveTimer);
  saveTimer = null;
  saving = true;
  try {
    const r = await api("api/progress/" + encodeURIComponent(profile), {
      method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify(P),
    });
    serverTs = r.updatedAt;
    setDot("ok", "Synced");
  } catch (e) {
    setDot("err", "Not saved to server – will retry");
    saveTimer = setTimeout(flush, 5000);
  } finally {
    saving = false;
  }
}

// When you come back to this tab (e.g. after studying on your phone), pull newer progress.
async function pullIfNewer() {
  if (STATIC || !profile || saveTimer || saving) return;
  try {
    const r = await api("api/progress/" + encodeURIComponent(profile));
    if (r.updatedAt > serverTs) {
      serverTs = r.updatedAt;
      P = Object.assign(freshProgress(), r.data || {});
      ui.flipped = false;
      render();
    }
    setDot("ok", "Synced");
  } catch { setDot("err", "Offline"); }
}
document.addEventListener("visibilitychange", () => { if (!document.hidden) pullIfNewer(); });
window.addEventListener("focus", pullIfNewer);
window.addEventListener("pagehide", () => {
  if (!STATIC && saveTimer) navigator.sendBeacon?.("api/progress/" + encodeURIComponent(profile), new Blob([JSON.stringify(P)], { type: "application/json" }));
});

/* ====================================================================== profile */
function showProfileModal() {
  $("#profileModal").hidden = false;
  $("#profileInput").value = profile || "";
  $("#profileError").textContent = "";
  setTimeout(() => $("#profileInput").focus(), 50);
}

$("#profileForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const name = $("#profileInput").value.trim().toLowerCase();
  if (!/^[a-z0-9][a-z0-9_-]{1,39}$/.test(name)) {
    $("#profileError").textContent = "Use 2–40 letters, numbers, - or _ (start with a letter or number).";
    return;
  }
  if (saveTimer) await flush();
  profile = name;
  localStorage.setItem("profile", profile);
  $("#profileName").textContent = profile;
  $("#profileModal").hidden = true;
  await loadProgress();
  render();
});
$("#profileChip").addEventListener("click", () => (STATIC ? showBackupModal() : showProfileModal()));

/* ====================================================================== backup (static site) */
function showBackupModal() {
  $("#backupMsg").textContent = "";
  $("#backupModal").hidden = false;
}
$("#backupClose").addEventListener("click", () => { $("#backupModal").hidden = true; });
$("#backupModal").addEventListener("click", (e) => { if (e.target.id === "backupModal") $("#backupModal").hidden = true; });
$("#exportBtn").addEventListener("click", () => {
  const blob = new Blob([JSON.stringify({ app: "citizenship-prep", savedAt: new Date().toISOString(), progress: P })], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `citizenship-progress-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  $("#backupMsg").textContent = "Saved. Open this file with Restore on your other device.";
});
$("#importFile").addEventListener("change", async (e) => {
  const f = e.target.files[0];
  e.target.value = "";
  if (!f) return;
  try {
    const d = JSON.parse(await f.text());
    if (d.app !== "citizenship-prep" || typeof d.progress !== "object") throw new Error();
    if (!confirm("Replace the progress in this browser with the one in this file?")) return;
    P = Object.assign(freshProgress(), d.progress);
    save();
    ui.flipped = false;
    render();
    $("#backupMsg").textContent = "Progress restored.";
  } catch {
    $("#backupMsg").textContent = "That file is not a progress backup from this app.";
  }
});

/* ====================================================================== storage notice (static site) */
if (STATIC) {
  $("#storageNotice").hidden = false;
  const BROWSERS = {
    chrome: { name: "Chrome", keep: "No expiry date. Kept until you clear it.", lost: 'Lost if you clear browsing data, use an Incognito tab, or turn on "Clear cookies and site data when you close all windows".', clear: "Settings → Privacy → Delete browsing data → Cookies and site data." },
    edge: { name: "Edge", keep: "No expiry date. Kept until you clear it.", lost: 'Lost if you clear browsing data, use an InPrivate window, or turn on "Clear browsing data on close" for cookies and site data.', clear: "Settings → Privacy, search, and services → Clear browsing data → Cookies and other site data." },
    safari: { name: "Safari", keep: "Stricter: if you do not open this site for about 7 days of using Safari, Safari may delete it. Adding this page to your Home Screen avoids that.", lost: "Also lost if you clear website data or use a Private tab.", clear: "Settings → Safari → Advanced → Website Data, then remove this site." },
  };
  const pop = $("#browserPopover");
  let openBrowser = null;
  const closePop = () => {
    pop.hidden = true; openBrowser = null;
    document.querySelectorAll("#browserRow .chip").forEach((b) => b.classList.remove("on"));
  };
  $("#browserRow").addEventListener("click", (e) => {
    const b = e.target.closest("[data-browser]");
    if (!b) return;
    if (openBrowser === b.dataset.browser) return closePop();
    closePop();
    const d = BROWSERS[b.dataset.browser];
    openBrowser = b.dataset.browser;
    b.classList.add("on");
    pop.innerHTML = `<b>${d.name}</b><p><b>How long:</b> ${d.keep}</p><p>${d.lost}</p><p><b>To clear:</b> ${d.clear}</p>`;
    pop.hidden = false;
  });
  document.addEventListener("click", (e) => { if (openBrowser && !e.target.closest("#browserRow, #browserPopover")) closePop(); });
  $("#clearProgressBtn").addEventListener("click", () => {
    if (!confirm("Clear all progress saved in this browser? This cannot be undone.")) return;
    try { localStorage.removeItem(cacheKey()); } catch {}
    P = freshProgress();
    ui.flipped = false;
    render();
    alert("Progress cleared.");
  });
}

/* ====================================================================== helpers */
const cardById = (id) => C.flashcards.find((c) => c.id === id);
const qById = (id) => C.questions.find((q) => q.id === id);

function recordAnswer(id, correct) {
  const s = P.qstats[id] || { right: 0, wrong: 0 };
  correct ? s.right++ : s.wrong++;
  s.last = correct;
  P.qstats[id] = s;
}

function chipsHTML(selected, act) {
  return `<div class="chips">${C.parts.map((p) =>
    `<button class="chip ${selected.includes(p) ? "on" : ""}" data-act="${act}" data-part="${esc(p)}" title="${esc(p)}">${esc(shortPart(p))}<span class="chip-long"> · ${esc(partName(p).replace("Democratic beliefs, rights and liberties", "Rights & liberties").replace("Government and the law", "Government & law"))}</span></button>`).join("")}</div>`;
}

function toggleIn(list, item) {
  const next = list.includes(item) ? list.filter((x) => x !== item) : [...list, item];
  return next.length ? next : list; // never allow empty
}

function optionsHTML(q, opts, { selected, reveal, act }) {
  return `<div class="options">${opts.map((o, i) => {
    let cls = "";
    if (reveal) cls = o === q.answer ? "correct" : o === selected ? "wrong" : "";
    else if (o === selected) cls = "sel";
    return `<button class="opt ${cls}" ${reveal ? "disabled" : ""} data-act="${act}" data-qid="${q.id}" data-opt="${i}">
      <span class="letter">${reveal && o === q.answer ? "✓" : reveal && o === selected ? "✗" : LETTERS[i]}</span><span>${esc(o)}</span></button>`;
  }).join("")}</div>`;
}

function figs(images, cls = "") {
  if (!images?.length) return "";
  return `<div class="figs n${images.length} ${cls}">${images.map((im) =>
    `<figure class="fig"><img src="${esc(im.src)}" alt="${esc(im.caption)}" loading="lazy" data-act="zoom" data-caption="${esc(im.caption)}"
      ${im.credit ? `data-credit="Photo: ${esc(im.credit.artist)} · ${esc(im.credit.license)}" data-source="${esc(im.credit.source)}"` : ""}>
      <figcaption>${esc(im.caption)}${im.credit ? `<a class="credit" href="${esc(im.credit.source)}" target="_blank" rel="noopener">Photo: ${esc(im.credit.artist)}</a>` : ""}</figcaption></figure>`).join("")}</div>`;
}

function refLinks(links) {
  if (!links?.length) return "";
  return `<div class="ref-links">${links.map((l) =>
    `<a class="ref-link" href="${esc(l.href)}" target="_blank" rel="noopener">${esc(l.label)} ↗</a>`).join("")}</div>`;
}

function preload(images) { (images || []).forEach((im) => { new Image().src = im.src; }); }

const progressBar = (n, d) => `<div class="progress"><div style="width:${pct(n, d)}%"></div></div>`;

/* ====================================================================== views */
const VIEWS = {};
const TITLES = { home: "Home", cards: "Flashcards", quiz: "Quiz", test: "Practice test", study: "Study material" };

/* ---------- home ---------- */
VIEWS.home = () => {
  const known = C.flashcards.filter((c) => P.cards[c.id]?.known).length;
  const attempted = C.questions.filter((q) => P.qstats[q.id]);
  const right = attempted.filter((q) => P.qstats[q.id].last).length;
  const mistakes = attempted.length - right;
  const best = P.tests.reduce((m, t) => Math.max(m, t.score), 0);
  const passes = P.tests.filter((t) => t.passed).length;

  const parts = C.parts.map((p) => {
    const cards = C.flashcards.filter((c) => c.part === p);
    const k = cards.filter((c) => P.cards[c.id]?.known).length;
    const qs = C.questions.filter((q) => q.part === p && P.qstats[q.id]);
    const r = qs.filter((q) => P.qstats[q.id].last).length;
    return `<div class="part-row">
      <div class="top"><b>${esc(p)}</b></div>
      ${progressBar(k, cards.length)}
      <div class="sub muted">${k}/${cards.length} cards · ${qs.length ? pct(r, qs.length) + "% correct" : "no answers yet"}</div></div>`;
  }).join("");

  return `
    <div class="card-box">
      <h3>Pick up where you left off</h3>
      <div class="btn-row">
        ${P.quiz ? `<button class="btn gold" data-act="go" data-view="quiz">${P.quiz.i >= P.quiz.ids.length ? "▶ See quiz results" : `▶ Resume quiz (${P.quiz.i + 1}/${P.quiz.ids.length})`}</button>` : ""}
        ${P.test && !P.test.submitted ? `<button class="btn gold" data-act="go" data-view="test">▶ Resume practice test</button>` : ""}
        <button class="btn primary" data-act="go" data-view="cards">🃏 Flashcards</button>
        <button class="btn" data-act="quizMistakes" ${mistakes ? "" : "disabled"}>🔁 Redo ${mistakes} mistake${mistakes === 1 ? "" : "s"}</button>
        <button class="btn" data-act="go" data-view="test">📝 Practice test</button>
      </div>
    </div>
    <div class="stats">
      <div class="stat"><div class="num">${known}/${C.flashcards.length}</div><div class="lbl">Flashcards known</div></div>
      <div class="stat"><div class="num">${attempted.length}/${C.questions.length}</div><div class="lbl">Questions tried</div></div>
      <div class="stat"><div class="num">${attempted.length ? pct(right, attempted.length) + "%" : "–"}</div><div class="lbl">Latest accuracy</div></div>
      <div class="stat"><div class="num">${P.tests.length ? best + "/20" : "–"}</div><div class="lbl">Best test (${passes} pass${passes === 1 ? "" : "es"})</div></div>
    </div>
    <div class="card-box"><h3>Progress by topic</h3>${parts}</div>
    <div class="card-box"><h3>Focus decks</h3>
      <div class="deck-list">${C.decks.map((d) => {
        const k = d.ids.filter((id) => P.cards[id]?.known).length;
        return `<button class="btn deck-btn" data-act="openDeck" data-deck="${d.key}"><span>${esc(d.title)}</span><span class="muted small">${k}/${d.ids.length} known</span></button>`;
      }).join("")}</div></div>
    <p class="muted small center">${STATIC
      ? `Progress is saved in this browser only. To move it to another device, tap <b>💾 Backup</b> at the top.`
      : `Progress is saved to profile <b>${esc(profile)}</b>. Open this app on any device with the same name to continue.`}</p>`;
};

/* ---------- flashcards ---------- */
const deckByKey = (k) => C.decks.find((d) => d.key === k);

function deckChipsHTML(current, act, decks = C.decks) {
  return `<div class="chips decks">
      <button class="chip ${current ? "" : "on"}" data-act="${act}" data-deck="">📚 By part</button>
      ${decks.map((d) => `<button class="chip ${current === d.key ? "on" : ""}" data-act="${act}" data-deck="${d.key}">${esc(d.title)}</button>`).join("")}
    </div>`;
}

// all cards in the current selection: a focus deck, or the chosen parts
function cardSelection() {
  const deck = P.cardDeckKey && deckByKey(P.cardDeckKey);
  if (deck) return deck.ids.map(cardById);
  const parts = P.cardParts || C.parts;
  return C.flashcards.filter((c) => parts.includes(c.part));
}

// cards still to go: unlearned ones, or (include-known mode) ones not finished this round
function cardDeck() {
  const pool = cardSelection()
    .filter((c) => (P.cardIncludeKnown ? !ui.cardsDone.has(c.id) : !P.cards[c.id]?.known))
    .map((c) => c.id);
  const inPool = new Set(pool);
  const order = (P.cardOrder || []).filter((id) => inPool.has(id));
  const seen = new Set(order);
  const missing = shuffle(pool.filter((id) => !seen.has(id)));
  P.cardOrder = order.concat(missing);
  return P.cardOrder;
}

VIEWS.cards = () => {
  const parts = P.cardParts || C.parts;
  const selection = cardSelection();
  const total = selection.length;
  const known = selection.filter((c) => P.cards[c.id]?.known).length;
  const deck = cardDeck();
  const done = total - deck.length;
  const deckObj = P.cardDeckKey && deckByKey(P.cardDeckKey);
  const scope = deckObj ? deckObj.title : parts.length === C.parts.length ? "📚 All parts" : "📚 " + parts.map(shortPart).join(", ");
  const head = `<details class="filters" ${ui.filtersOpen ? "open" : ""}>
      <summary><span class="f-label">${esc(scope)}</span>${P.cardIncludeKnown ? '<span class="f-tag">+ known</span>' : ""}<span class="chev" aria-hidden="true"></span></summary>
      <div class="filters-body">
        ${deckChipsHTML(P.cardDeckKey, "cardDeckPick")}
        ${P.cardDeckKey ? "" : chipsHTML(parts, "cardPart")}
        <label class="switch"><input type="checkbox" data-change="cardIncludeKnown" ${P.cardIncludeKnown ? "checked" : ""}>
          <span>Include cards I've marked “Got it”</span></label>
        <div class="btn-row">
          <button class="btn" data-act="cardShuffle">🔀 Shuffle</button>
          <button class="btn" data-act="cardReset">↺ Reset these cards</button>
        </div>
      </div>
    </details>
    <div class="prog-line small muted"><span>${P.cardIncludeKnown
      ? `Card ${Math.min(done + 1, total)} of ${total}`
      : `${deck.length} left`}</span><span>${known}/${total} known</span></div>${progressBar(P.cardIncludeKnown ? done : known, total)}`;

  if (!deck.length) {
    return P.cardIncludeKnown
      ? `${head}<div class="card-box empty"><div class="big">✅</div>
          <h2>You've been through all ${total} cards!</h2>
          <p class="muted">${known} of them are marked “Got it”.</p>
          <button class="btn primary" data-act="cardRound">🔁 Go through them again</button></div>`
      : `${head}<div class="card-box empty"><div class="big">🎉</div>
          <h2>You know every card here!</h2>
          <p class="muted">Turn on “Include cards I've marked Got it” to review them, reset them, or pick another deck.</p>
          <button class="btn primary" data-act="cardReset">↺ Reset these cards</button></div>`;
  }
  const c = cardById(deck[0]);
  const isKnown = P.cards[c.id]?.known;
  preload(c.images);
  if (deck[1]) preload(cardById(deck[1]).images);
  return `${head}
    <div class="flash ${ui.flipped ? "flipped" : ""}" id="flash" data-act="flip">
      <div class="flash-inner">
        <div class="flash-face flash-front"><div class="tag">${esc(shortPart(c.part))}${isKnown ? " · ✓ Got it" : ""}</div><div class="flash-text">${esc(c.front)}</div><div class="tap">Tap to flip</div></div>
        <div class="flash-face flash-back"><div class="tag">Answer</div>${figs(c.images)}<div class="flash-text">${esc(c.back)}</div>${refLinks(c.links)}<div class="tap swipe-hint">← Again · Got it →</div></div>
      </div>
    </div>
    <div class="action-bar" id="cardCtl">${cardControls()}</div>
    <p class="muted small kbd-hint">Keyboard: Space = flip · → = got it · ← = review again</p>`;
};

function cardControls() {
  return ui.flipped
    ? `<div class="btn-row"><button class="btn lg" data-act="cardAgain">🔁 Again</button><button class="btn lg primary" data-act="cardKnown">✅ Got it</button></div>`
    : `<button class="btn lg primary block" data-act="flip">Show answer</button>`;
}

/* ---------- quiz ---------- */
// questions in the chosen focus deck, or in the chosen parts
function quizSelection() {
  const deck = ui.quizDeck && deckByKey(ui.quizDeck);
  if (deck) return deck.qids.map(qById);
  const parts = ui.quizParts || C.parts;
  return C.questions.filter((q) => parts.includes(q.part));
}

function quizPool(mode, selection = quizSelection()) {
  return selection.filter((q) => {
    const s = P.qstats[q.id];
    if (mode === "mistakes") return s && s.last === false;
    if (mode === "unseen") return !s;
    return true;
  });
}

// If a question's wording changed since a quiz/test was saved, refresh its options so answers still match.
function syncOpts(store, q) {
  const o = store.opts[q.id];
  if (o && o.length === q.options.length && o.every((x) => q.options.includes(x))) return;
  store.opts[q.id] = shuffle(q.options);
  if (store.selected != null && !q.options.includes(store.selected)) store.selected = null;
  if (store.answers && store.answers[q.id] != null && !q.options.includes(store.answers[q.id])) delete store.answers[q.id];
}

function startQuiz(qs) {
  P.quiz = {
    ids: qs.map((q) => q.id),
    opts: Object.fromEntries(qs.map((q) => [q.id, shuffle(q.options)])),
    i: 0, score: 0, answered: false, choice: null, selected: null, missed: [],
  };
  save();
}

VIEWS.quiz = () => {
  const Q = P.quiz;
  if (!Q) {
    const parts = ui.quizParts || C.parts;
    const pool = quizPool(ui.quizMode);
    const max = pool.length;
    const count = Math.min(Math.max(ui.quizCount, Math.min(5, max)), max);
    const mistakes = quizPool("mistakes").length;
    const unseen = quizPool("unseen").length;
    return `<div class="card-box">
      <div class="field"><label>Topics</label>
        ${deckChipsHTML(ui.quizDeck, "quizDeckPick", C.decks.filter((d) => d.qids.length))}
        ${ui.quizDeck ? "" : chipsHTML(parts, "quizPart")}</div>
      <div class="field"><label for="quizMode">Questions</label>
        <select id="quizMode" data-change="quizMode">
          <option value="all" ${ui.quizMode === "all" ? "selected" : ""}>All questions (${quizPool("all").length})</option>
          <option value="unseen" ${ui.quizMode === "unseen" ? "selected" : ""}>Not tried yet (${unseen})</option>
          <option value="mistakes" ${ui.quizMode === "mistakes" ? "selected" : ""}>My mistakes (${mistakes})</option>
        </select></div>
      ${max ? `<div class="field"><label for="quizCount">How many? <span id="quizCountLbl">${count}</span></label>
        <input type="range" id="quizCount" min="1" max="${max}" value="${count}" data-input="quizCount"></div>
        <button class="btn primary block" data-act="quizStart">Start quiz</button>`
      : `<p class="muted">No questions match. ${ui.quizMode === "mistakes" ? "No mistakes to redo — nice!" : ""}</p>`}
    </div>`;
  }

  if (Q.i >= Q.ids.length) {
    const n = Q.ids.length;
    const good = pct(Q.score, n) >= 75;
    return `<div class="result-banner ${good ? "pass" : "fail"}">
        <div class="big">${Q.score}/${n}</div><div>${pct(Q.score, n)}% · ${good ? "Great work!" : "Keep practising — aim for 75%+"}</div></div>
      ${Q.missed.length ? `<h3>Review what you missed</h3>${Q.missed.map((m) => {
        const q = qById(m.id);
        return `<details class="missed"><summary>${esc(q.text)}</summary>
          <p>❌ You said: ${esc(m.choice)}<br>✅ <b>${esc(q.answer)}</b></p>${q.explanation ? `<p class="muted small">${esc(q.explanation)}</p>` : ""}</details>`;
      }).join("")}` : ""}
      <div class="btn-row" style="margin-top:16px">
        ${Q.missed.length ? `<button class="btn gold" data-act="quizRetryMissed">🔁 Retry these ${Q.missed.length}</button>` : ""}
        <button class="btn primary" data-act="quizNew">New quiz</button>
      </div>`;
  }

  const q = qById(Q.ids[Q.i]);
  if (!Q.answered) syncOpts(Q, q);
  const opts = Q.opts[q.id];
  const correct = Q.choice === q.answer;
  return `<div class="prog-line small muted"><span>Question ${Q.i + 1} of ${Q.ids.length} · Score ${Q.score}</span>
      <button class="linklike" data-act="quizQuit">End quiz</button></div>
    ${progressBar(Q.i, Q.ids.length)}
    <div class="card-box">
      <div class="small muted">${esc(q.part)}</div>
      <div class="q-text">${esc(q.text)}</div>
      ${optionsHTML(q, opts, { selected: Q.answered ? Q.choice : Q.selected, reveal: Q.answered, act: "quizPick" })}
      ${Q.answered
        ? `<div class="feedback ${correct ? "ok" : "bad"}">${correct ? "✅ Correct!" : `❌ Not quite. Answer: ${esc(q.answer)}`}
            ${q.explanation ? `<div class="explain">${esc(q.explanation)}</div>` : ""}</div>
           ${figs(q.images, "quiz-figs")}${refLinks(q.links)}<div class="report-row"><a class="report-link" href="${esc(reportQuestionUrl("Quiz: " + q.text))}" target="_blank" rel="noopener">Report an issue with this question ↗</a></div>`
        : ""}
    </div>
    <div class="action-bar">${Q.answered
      ? `<button class="btn lg primary block" data-act="quizNext">${Q.i + 1 >= Q.ids.length ? "See results" : "Next question →"}</button>`
      : `<button class="btn lg primary block" data-act="quizCheck" ${Q.selected == null ? "disabled" : ""}>Check answer</button>`}</div>`;
};

/* ---------- practice test ---------- */
VIEWS.test = () => {
  const T = P.test;
  const history = P.tests.length ? `<div class="card-box"><h3>Your past tests</h3>
    <div style="overflow-x:auto"><table class="history"><tr><th>Date</th><th>Score</th><th>Values</th><th>Result</th></tr>
    ${P.tests.slice().reverse().slice(0, 15).map((t) => `<tr><td>${new Date(t.at).toLocaleDateString()}</td><td>${t.score}/20</td><td>${t.values}/5</td><td>${t.passed ? "✅ Pass" : "❌ Fail"}</td></tr>`).join("")}
    </table></div></div>` : "";

  if (!T) {
    return `<div class="card-box">
      <h3>Just like the real test</h3>
      <p><b>20 random questions</b>, including <b>5 on Australian values</b> (marked <span class="badge">VALUES</span>).</p>
      <p>To pass you need <b>all 5 values questions correct</b> and <b>at least 75% (15/20)</b> overall.</p>
      <button class="btn primary block" data-act="testStart">Start practice test</button></div>${history}`;
  }

  const qs = T.ids.map(qById);
  if (!T.submitted) qs.forEach((q) => syncOpts(T, q));
  const answered = qs.filter((q) => T.answers[q.id] != null).length;
  let banner = "";
  if (T.submitted) {
    const score = qs.filter((q) => T.answers[q.id] === q.answer).length;
    const values = qs.filter((q) => q.part === C.valuesPart && T.answers[q.id] === q.answer).length;
    const passed = values === 5 && score >= 15;
    const why = [values < 5 && "you need all 5 values questions right", score < 15 && "you need at least 15/20"].filter(Boolean).join(" and ");
    banner = `<div class="result-banner ${passed ? "pass" : "fail"}">
      <div class="big">${passed ? "PASS ✅" : "NOT YET ❌"}</div>
      <div>Overall ${score}/20 (${pct(score, 20)}%) · Values ${values}/5</div>
      ${passed ? "" : `<div class="small">${esc(why)}. Answers are shown below.</div>`}</div>
      <div class="btn-row" style="margin-bottom:16px"><button class="btn primary" data-act="testNew">New practice test</button></div>`;
  }

  return `${banner}<div class="card-box">
    ${qs.map((q, n) => `<div class="test-q">
      <div class="q-text">${n + 1}. ${esc(q.text)}${q.part === C.valuesPart ? '<span class="badge">VALUES</span>' : ""}</div>
      ${optionsHTML(q, T.opts[q.id], { selected: T.answers[q.id], reveal: T.submitted, act: "testPick" })}
      ${T.submitted && q.explanation && T.answers[q.id] !== q.answer ? `<p class="muted small">${esc(q.explanation)}</p>` : ""}
    </div>`).join("")}
  </div>
  ${T.submitted ? `<button class="btn primary block" data-act="testNew">New practice test</button>` : `<div class="action-bar">
    <div class="prog-line small muted"><span>${answered} of 20 answered</span><button class="linklike" data-act="testQuit">Discard</button></div>${progressBar(answered, 20)}
    <button class="btn lg primary block" data-act="testSubmit">Submit test</button></div>`}
  ${history}`;
};

/* ---------- study material ---------- */
function creditsHtml() {
  return `<p class="muted small">National and state flags (excluding the Torres Strait Islander Flag), wattle, the map (waterway labels added on the waters map) and Parliament chamber photos are from <i>Australian Citizenship: Our Common Bond</i>
      (© Commonwealth of Australia 2020, Department of Home Affairs, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">Creative Commons Attribution 4.0 (CC BY 4.0)</a>; the Coat of Arms is excluded and linked on pmc.gov.au instead). Landmark, opal, Constitution and King Charles III photos are from Wikimedia Commons:</p>
      <ul>${C.credits.map((c) => {
        const lic = c.licenseUrl
          ? `<a href="${esc(c.licenseUrl)}" target="_blank" rel="noopener">${esc(c.license)}</a>`
          : esc(c.license);
        return `<li><a href="${esc(c.source)}" target="_blank" rel="noopener">${esc(c.caption)}</a> — ${esc(c.artist)} · ${lic}</li>`;
      }).join("")}</ul>`;
}
$("#creditsBtn").addEventListener("click", () => {
  if (!C) return;
  $("#creditsBody").innerHTML = creditsHtml();
  $("#creditsModal").hidden = false;
});
$("#creditsClose").addEventListener("click", () => { $("#creditsModal").hidden = true; });
$("#creditsModal").addEventListener("click", (e) => { if (e.target.id === "creditsModal") $("#creditsModal").hidden = true; });

VIEWS.study = () => {
  setTimeout(loadMaterial, 0);
  return `<div class="field"><label for="matSel">Source</label>
      <select id="matSel" data-change="material">${C.materials.map((m) =>
        `<option value="${m.key}" ${m.key === ui.material ? "selected" : ""}>${esc(m.title)}</option>`).join("")}</select></div>
    <div class="field"><label for="matSearch">Search</label>
      <input id="matSearch" type="text" placeholder="for example: senate, wattle, referendum" value="${esc(ui.query)}" data-input="query"></div>
    <div id="matOut" class="muted">Loading…</div>
    <details class="card-box credits" style="margin-top:16px"><summary><b>Photo credits</b></summary>
      ${creditsHtml()}
    </details>`;
};

async function loadMaterial() {
  const key = ui.material;
  if (!materialCache[key]) materialCache[key] = (await api(STATIC ? `materials/${key}.json` : "api/material/" + key)).text;
  if (ui.view !== "study" || ui.material !== key) return;
  renderMaterial();
}

function renderMaterial() {
  const out = $("#matOut");
  const text = materialCache[ui.material];
  if (!out || text == null) return;
  const q = ui.query.trim();
  if (!q) {
    out.className = "material";
    out.innerHTML = esc(text);
    return;
  }
  const re = new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "gi");
  const hits = text.split("\n").filter((l) => re.test(l) && (re.lastIndex = 0, true));
  out.className = "";
  out.innerHTML = `<p class="muted small">${hits.length} matching line${hits.length === 1 ? "" : "s"}</p>
    <div class="card-box" style="padding:0">${hits.map((l) => `<div class="hit">${esc(l).replace(new RegExp(esc(q).replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "gi"), (m) => `<mark>${m}</mark>`)}</div>`).join("") || '<div class="hit muted">No matches</div>'}</div>`;
}

/* ====================================================================== actions */
const ACT = {
  go: (el) => navigate(el.dataset.view),
  zoom: (el) => {
    $("#lightboxImg").src = el.src;
    $("#lightboxImg").alt = el.alt;
    $("#lightboxCap").textContent = el.dataset.caption || "";
    const cr = $("#lightboxCredit");
    cr.hidden = !el.dataset.credit;
    cr.textContent = el.dataset.credit || "";
    cr.href = el.dataset.source || "#";
    $("#lightbox").hidden = false;
  },

  flip: () => {
    ui.flipped = !ui.flipped;
    $("#flash")?.classList.toggle("flipped", ui.flipped);  // animate in place
    const ctl = $("#cardCtl"); if (ctl) ctl.innerHTML = cardControls();
  },
  cardKnown: () => {
    const id = P.cardOrder[0];
    ui.cardsDone.add(id);
    P.cards[id] = { ...(P.cards[id] || {}), known: true };
    P.cardOrder.shift();
    ui.flipped = false; save(); render();
  },
  cardAgain: () => {
    const id = P.cardOrder.shift();
    P.cards[id] = { ...(P.cards[id] || {}), reviews: (P.cards[id]?.reviews || 0) + 1 };
    P.cardOrder.push(id);
    ui.flipped = false; save(); render();
  },
  cardShuffle: () => { P.cardOrder = shuffle(P.cardOrder); ui.flipped = false; save(); render(); },
  cardReset: () => {
    cardSelection().forEach((c) => { if (P.cards[c.id]) P.cards[c.id].known = false; });
    P.cardOrder = []; ui.cardsDone.clear(); ui.flipped = false; save(); render();
  },
  cardRound: () => { ui.cardsDone.clear(); P.cardOrder = []; ui.flipped = false; render(); },
  cardPart: (el) => { P.cardParts = toggleIn(P.cardParts || C.parts, el.dataset.part); ui.cardsDone.clear(); ui.flipped = false; save(); render(); },
  cardDeckPick: (el) => { P.cardDeckKey = el.dataset.deck || null; ui.cardsDone.clear(); ui.flipped = false; save(); render(); },
  openDeck: (el) => { P.cardDeckKey = el.dataset.deck; ui.cardsDone.clear(); ui.flipped = false; save(); navigate("cards"); },

  quizPart: (el) => { ui.quizParts = toggleIn(ui.quizParts || C.parts, el.dataset.part); render(); },
  quizDeckPick: (el) => { ui.quizDeck = el.dataset.deck || null; render(); },
  quizStart: () => {
    const pool = quizPool(ui.quizMode);
    const n = Math.min(ui.quizCount, pool.length);
    startQuiz(shuffle(pool).slice(0, n)); render();
  },
  quizMistakes: () => {
    startQuiz(shuffle(quizPool("mistakes", C.questions)).slice(0, 20));
    navigate("quiz");
  },
  quizPick: (el) => { if (P.quiz.answered) return; P.quiz.selected = P.quiz.opts[el.dataset.qid][+el.dataset.opt]; save(); render(); },
  quizCheck: () => {
    const Q = P.quiz; const q = qById(Q.ids[Q.i]);
    Q.answered = true; Q.choice = Q.selected;
    const ok = Q.choice === q.answer;
    if (ok) Q.score++; else Q.missed.push({ id: q.id, choice: Q.choice });
    recordAnswer(q.id, ok); save(); render();
    $(".feedback")?.scrollIntoView({ block: "nearest", behavior: "smooth" }); // keep the result above the pinned bar
  },
  quizNext: () => { const Q = P.quiz; Q.i++; Q.answered = false; Q.choice = Q.selected = null; save(); render(); window.scrollTo(0, 0); },
  quizQuit: () => {
    const Q = P.quiz;
    if (Q.i === 0 && !Q.answered) P.quiz = null;
    else { Q.ids = Q.ids.slice(0, Q.answered ? Q.i + 1 : Q.i); Q.i = Q.ids.length; }
    save(); render();
  },
  quizRetryMissed: () => { startQuiz(shuffle(P.quiz.missed.map((m) => qById(m.id)))); render(); },
  quizNew: () => { P.quiz = null; save(); render(); },

  testStart: () => {
    const values = C.questions.filter((q) => q.part === C.valuesPart);
    const others = C.questions.filter((q) => q.part !== C.valuesPart);
    const qs = shuffle(shuffle(others).slice(0, 15).concat(shuffle(values).slice(0, 5)));
    P.test = { ids: qs.map((q) => q.id), opts: Object.fromEntries(qs.map((q) => [q.id, shuffle(q.options)])), answers: {}, submitted: false };
    save(); render(); window.scrollTo(0, 0);
  },
  testPick: (el) => {
    if (P.test.submitted) return;
    P.test.answers[el.dataset.qid] = P.test.opts[el.dataset.qid][+el.dataset.opt];
    save();
    const scrollY = window.scrollY; render(); window.scrollTo(0, scrollY);
  },
  testSubmit: () => {
    const T = P.test; const qs = T.ids.map(qById);
    T.submitted = true;
    qs.forEach((q) => recordAnswer(q.id, T.answers[q.id] === q.answer));
    const score = qs.filter((q) => T.answers[q.id] === q.answer).length;
    const values = qs.filter((q) => q.part === C.valuesPart && T.answers[q.id] === q.answer).length;
    P.tests.push({ at: Date.now(), score, values, passed: values === 5 && score >= 15 });
    save(); render(); window.scrollTo(0, 0);
  },
  testQuit: () => {
    if (Object.keys(P.test.answers).length && !P.test.submitted && !confirm("Discard this test and your answers?")) return;
    P.test = null; save(); render();
  },
  testNew: () => { P.test = null; save(); ACT.testStart(); },
};

const CHANGE = {
  cardIncludeKnown: (el) => { P.cardIncludeKnown = el.checked; ui.cardsDone.clear(); ui.flipped = false; save(); render(); },
  quizMode: (el) => { ui.quizMode = el.value; render(); },
  material: (el) => { ui.material = el.value; render(); },
};
const INPUT = {
  quizCount: (el) => { ui.quizCount = +el.value; $("#quizCountLbl").textContent = el.value; },
  query: (el) => { ui.query = el.value; renderMaterial(); },
};

const view = $("#view");
view.addEventListener("click", (e) => {
  if (e.target.closest("a[href]")) return; // photo credit links open normally, without flipping the card
  const el = e.target.closest("[data-act]");
  if (el && !el.disabled && ACT[el.dataset.act]) ACT[el.dataset.act](el);
});
view.addEventListener("change", (e) => { const f = CHANGE[e.target.dataset.change]; if (f) f(e.target); });
view.addEventListener("input", (e) => { const f = INPUT[e.target.dataset.input]; if (f) f(e.target); });

// swipe on flashcards: the flipped card follows your finger and tints green (got it) or amber (again)
let touch = null;
const flashEl = () => $("#flash");
function dragCard(dx) {
  const f = flashEl(); if (!f) return;
  f.style.setProperty("--dx", dx + "px");
  f.style.setProperty("--rot", (dx / 24).toFixed(1) + "deg");
  f.classList.toggle("drag-ok", dx > 40);
  f.classList.toggle("drag-again", dx < -40);
}
function resetDrag() { const f = flashEl(); if (f) { f.classList.remove("dragging", "drag-ok", "drag-again"); f.style.removeProperty("--dx"); f.style.removeProperty("--rot"); } }
view.addEventListener("touchstart", (e) => {
  if (e.target.closest("#flash") && ui.flipped) touch = { x: e.touches[0].clientX, y: e.touches[0].clientY, drag: false };
}, { passive: true });
view.addEventListener("touchmove", (e) => {
  if (!touch) return;
  const dx = e.touches[0].clientX - touch.x, dy = e.touches[0].clientY - touch.y;
  if (!touch.drag && Math.abs(dx) > 12 && Math.abs(dx) > Math.abs(dy) * 1.5) { touch.drag = true; flashEl()?.classList.add("dragging"); }
  if (touch.drag) dragCard(dx);
}, { passive: true });
view.addEventListener("touchend", (e) => {
  if (!touch) return;
  const dx = e.changedTouches[0].clientX - touch.x, was = touch.drag; touch = null;
  if (!was) return;
  e.preventDefault(); // a swipe must not also count as a tap that flips the card
  if (Math.abs(dx) < 80) { resetDrag(); return; }
  dx > 0 ? ACT.cardKnown() : ACT.cardAgain();
});
view.addEventListener("touchcancel", () => { touch = null; resetDrag(); });
view.addEventListener("toggle", (e) => { if (e.target.classList?.contains("filters")) ui.filtersOpen = e.target.open; }, true);

// keyboard on flashcards
document.addEventListener("keydown", (e) => {
  if (ui.view !== "cards" || e.target.matches("input, select, textarea") || !$("#flash") || !$("#lightbox").hidden) return;
  if (e.key === " " || e.key === "Enter") { e.preventDefault(); ACT.flip(); }
  else if (e.key === "ArrowRight" && ui.flipped) ACT.cardKnown();
  else if (e.key === "ArrowLeft" && ui.flipped) ACT.cardAgain();
});

$("#lightbox").addEventListener("click", (e) => { if (!e.target.closest("a[href]")) $("#lightbox").hidden = true; });
document.addEventListener("keydown", (e) => { if (e.key === "Escape") $("#lightbox").hidden = true; });

/* ====================================================================== router */
function navigate(v) {
  if (location.hash !== "#" + v) location.hash = v;
  else { ui.view = v; render(); }
}
window.addEventListener("hashchange", () => {
  const v = location.hash.slice(1);
  ui.view = VIEWS[v] ? v : "home";
  ui.flipped = false;
  render();
  window.scrollTo(0, 0);
});
$("#nav").addEventListener("click", (e) => { const b = e.target.closest("button[data-view]"); if (b) navigate(b.dataset.view); });

function render() {
  if (!C || !P) return;
  document.querySelectorAll("#nav button[data-view]").forEach((b) => b.classList.toggle("active", b.dataset.view === ui.view));
  $("#title").textContent = TITLES[ui.view];
  view.innerHTML = VIEWS[ui.view]();
}

/* ====================================================================== boot */
(async function boot() {
  const v = location.hash.slice(1);
  ui.view = VIEWS[v] ? v : "home";
  C = await api(STATIC ? "content.json" : "api/content");
  if (C.lastUpdated) $("#lastUpdated").textContent = ` Questions last updated ${C.lastUpdated}.`;
  if (STATIC) {
    profile = "local";
    $("#profileName").textContent = "💾 Backup";
    $("#profileChip").title = "Back up or restore your progress";
    await loadProgress();
    render();
    return;
  }
  profile = localStorage.getItem("profile");
  if (!profile) { showProfileModal(); return; }
  $("#profileName").textContent = profile;
  await loadProgress();
  render();
})();

/* ====================================================================== helpful / thumbs-up */
(function initLikes() {
  const btn = $("#likeBtn");
  const lbl = $("#likeLbl");
  const cnt = $("#likeCount");
  if (!btn || !LIKES_API_URL) return;
  let liked = false;
  try { liked = localStorage.getItem("citizenship:liked") === "1"; } catch {}
  let count = null;
  let busy = false;

  const paint = () => {
    btn.classList.toggle("liked", liked);
    btn.setAttribute("aria-pressed", liked ? "true" : "false");
    lbl.textContent = liked ? "Thanks!" : "Helpful";
    if (typeof count === "number" && count > 0) {
      cnt.textContent = String(count);
      cnt.hidden = false;
    } else {
      cnt.hidden = true;
    }
  };
  paint();

  fetch(LIKES_API_URL)
    .then((r) => r.ok ? r.json() : null)
    .then((d) => { if (d && typeof d.count === "number") { count = d.count; paint(); } })
    .catch(() => {});

  btn.addEventListener("click", async () => {
    if (busy) return;
    busy = true;
    const next = !liked;
    liked = next;
    if (typeof count === "number") count = Math.max(0, count + (next ? 1 : -1));
    try { localStorage.setItem("citizenship:liked", next ? "1" : "0"); } catch {}
    paint();
    try {
      const r = await fetch(`${LIKES_API_URL}?action=${next ? "like" : "unlike"}`);
      const d = r.ok ? await r.json() : null;
      if (d && typeof d.count === "number") { count = d.count; paint(); }
    } catch {} finally {
      busy = false;
    }
  });
})();
