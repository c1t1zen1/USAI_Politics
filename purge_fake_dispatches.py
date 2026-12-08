#!/usr/bin/env python3
"""Purge fabricated dispatches: rebuild manifest from real engine HTML pages,
quarantine seeded/fake article files, remove client-side filler function."""
import re, os, json, shutil, datetime

HTML_DIR = "html"

# --- Remove generateStateFallbackArticles function from both files ---
pat = re.compile(r"        function generateStateFallbackArticles\(code, name\) \{.*?\n        \}\n", re.S)
for path in ["index.html", "generate_new_index.py"]:
    src = open(path, encoding="utf-8").read()
    new, n = pat.subn("", src)
    open(path, "w", encoding="utf-8").write(new)
    print(f"{path}: removed {n} function block(s), remaining refs: {len(re.findall('generateStateFallbackArticles', new))}")

# --- Rebuild manifest.json from real engine-produced HTML pages only ---
real_pages = [f for f in os.listdir(HTML_DIR) if re.search(r"-\d{9,}\.html$", f)]
print("real engine pages:", real_pages)

def parse_article(fname):
    htmltxt = open(os.path.join(HTML_DIR, fname), encoding="utf-8").read()
    def g(p, default=""):
        m = re.search(p, htmltxt, re.S)
        return m.group(1).strip() if m else default
    title = g(r"<h1>(.*?)</h1>")
    summary = re.sub(r"<[^>]+>", "", g(r'class="summary-deck">(.*?)</div>'))
    implications = re.sub(r"<[^>]+>", "", g(r'class="implications-box">\s*<p>(.*?)</p>'))
    state = g(r'class="badge-state">(.*?)</span>')
    pub = g(r'<time datetime="([^"]+)"')
    model = g(r"Model:\s*(.*?)<")
    sources = [{"title": t.strip(), "url": u.strip(), "publisher": p.strip()}
               for u, t, p in re.findall(
                r'<a href="([^"]+)"[^>]*>\s*\[\d+\]\s*(.*?)\s*</a>.*?Source:\s*(.*?)\s*&bull;', htmltxt)]
    mstate = re.search(r"\((\w{2})\)\s*$", state) or re.search(r"\((US|GLOBAL)\)", state)
    scode = mstate.group(1) if mstate else "US"
    slug = fname[:-5]
    return {
        "id": "disp-" + slug[-10:],
        "slug": slug,
        "title": title,
        "summary": summary,
        "implications": implications,
        "region_scope": "state" if scode not in ("US", "GLOBAL") else ("global" if scode == "GLOBAL" else "usa"),
        "state_code": scode,
        "topic_family": "",
        "category": "federal" if scode == "US" else "state",
        "is_breaking": False,
        "confidence_score": 0.95,
        "sources": sources,
        "tags": ["AI Politics"],
        "model_attribution": model or "Deterministic Multi-Source Engine",
        "published_at": pub
    }

dispatches = [parse_article(f) for f in sorted(real_pages)]
manifest = {
    "version": "1.0",
    "name": "USAIPOLITICS.COM Dispatch Manifest",
    "tagline": "The Premiere Place to Follow AI Politics",
    "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "stats": {
        "total_dispatches": len(dispatches),
        "verified_sources_count": sum(len(d["sources"]) for d in dispatches),
        "states_covered": sorted({d["state_code"] for d in dispatches})
    },
    "dispatches": dispatches
}
with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)
print("manifest rebuilt:", len(dispatches), "dispatches")

# --- Quarantine fabricated article pages ---
qdir = os.path.join("BAD", "quarantined_articles")
os.makedirs(qdir, exist_ok=True)
moved = 0
for f in os.listdir(HTML_DIR):
    if f.endswith(".html") and not re.search(r"-\d{9,}\.html$", f):
        shutil.move(os.path.join(HTML_DIR, f), os.path.join(qdir, f))
        moved += 1
print("quarantined:", moved)
