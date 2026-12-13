"""Assemble the public GitHub Pages preview. Never copy backend or ops files."""
from pathlib import Path
import json
import re
import shutil
import sys

ROOT_FILES = (
    "index.html", "sponsor.html", "manifest.json", "feed.xml", "sitemap.xml",
    "favicon.ico", "favicon.svg", "apple-touch-icon.png", "site.webmanifest",
    "icon-192.png", "icon-512.png", "og-image.png", "us.svg",
)
DATA_FILES = ("data/states.json", "data/topic-cycle.json")
SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")

def build(src, out):
    if out.exists():
        raise ValueError("Use an empty, new output directory")
    articles = sorted((src / "html").glob("*.html"))
    allowed = [Path(p) for p in (*ROOT_FILES, *DATA_FILES)]
    allowed += [p.relative_to(src) for p in articles if SLUG.fullmatch(p.stem)]
    manifest = json.loads((src / "manifest.json").read_text(encoding="utf-8"))
    article_names = {p.stem for p in allowed if p.parent == Path("html")}
    dispatches = manifest["dispatches"]
    if not dispatches or any(r.get("slug") not in article_names for r in dispatches):
        raise ValueError("The dispatch ledger references a missing article")
    for path in allowed:
        f = src / path
        if f.is_symlink() or any((src / d).is_symlink() for d in path.parents) or not f.is_file():
            raise ValueError(f"Not a regular input: {path}")
    homepage = (src / "index.html").read_text(encoding="utf-8")
    # Pages is static: keep the layout but never claim that an address was sent.
    old = ("Pro Access Authorized. Intelligence credentials dispatched to ", "Enrolled in daily briefing.")
    if any(homepage.count(label) != 1 for label in old):
        raise ValueError("Recheck how the staging newsletter is presented")
    homepage = homepage.replace(old[0] + '" + input.value', 'Staging preview: no email was sent."')
    homepage = homepage.replace(old[1], "Staging preview: no signup was recorded.")
    if any(label in homepage for label in old):
        raise ValueError("The staging newsletter could display a false success")
    homepage, count = re.subn(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, follow">', homepage)
    if count != 1:
        raise ValueError("Expected exactly one homepage robots directive")
    webmanifest = json.loads((src / "site.webmanifest").read_text(encoding="utf-8"))
    webmanifest["start_url"] = "./"
    for icon in webmanifest["icons"]:
        name = icon["src"].lstrip("/")
        if name not in ROOT_FILES:
            raise ValueError("Web manifest references an undeclared icon")
        icon["src"] = name
    out.mkdir(parents=True)
    for path in allowed:
        dest = out / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / path, dest)
    (out / "index.html").write_text(homepage, encoding="utf-8")
    (out / "site.webmanifest").write_text(json.dumps(webmanifest, indent=2) + "\n", encoding="utf-8")
    (out / ".nojekyll").touch()
    print(f"Packaged {len(allowed)+1} static files and validated {len(dispatches)} dispatches.")

if __name__ == "__main__":
    build(Path.cwd(), Path(sys.argv[1]))
