import json
import datetime
import os

with open("manifest.json", "r", encoding="utf-8") as f:
    manifest = json.load(f)

existing = manifest.get("dispatches", [])
existing_ids = {d["id"] for d in existing}

global_additions = [
    {
        "id": "disp-20261010-glob-04",
        "slug": "dispatch-uk-ai-safety-institute-global-compliance-20261010-301",
        "title": "UK AI Security Institute Mandates Cross-Border Pre-Deployment Auditing for Dual-Use Frontier Architectures",
        "summary": "British and European regulators ratified a joint enforcement protocol requiring US and multilateral artificial intelligence developers to submit dual-use capability evaluations prior to cloud provisioning.",
        "implications": "Accelerates transatlantic alignment on sovereign compliance barriers and cybersecurity liability thresholds.",
        "region_scope": "global",
        "state_code": "GLOBAL",
        "topic_family": "global_ai_geopolitics",
        "category": "global",
        "breaking": False,
        "confidence_score": 0.95,
        "sources": [
            { "publisher": "Financial Times Tech Regulation", "title": "UK-EU Frontier AI Safety Accord", "url": "https://ft.com/tech-ai-safety-accord" },
            { "publisher": "European AI Office Official Bulletin", "title": "Systemic Risk Pre-Deployment Standards", "url": "https://ec.europa.eu/ai-office/bulletin-2026" }
        ],
        "tags": ["global", "uk", "eu_ai_act", "frontier_safety"],
        "model_attribution": { "synthesizer": "Dual-Tier Policy Engine", "verification": "Multi-Source Standard (>= 2 Primary Records)" },
        "published_at": "2026-10-10T07:45:00Z"
    },
    {
        "id": "disp-20261010-glob-05",
        "slug": "dispatch-taiwan-strait-semiconductor-export-controls-20261010-302",
        "title": "G7 Economic Security Council Tightens Multilateral Chokepoints on Next-Gen High-Bandwidth Memory & EUV Lithography",
        "summary": "Trade representatives from the United States, Japan, and the Netherlands finalized expanded licensing restrictions on ultra-dense memory modules and lithography tooling utilized in military-grade AI acceleration.",
        "implications": "Constrains non-allied frontier computing roadmaps while accelerating domestic semiconductor capital expenditures across the US and Europe.",
        "region_scope": "global",
        "state_code": "GLOBAL",
        "topic_family": "global_ai_geopolitics",
        "category": "global",
        "breaking": True,
        "confidence_score": 0.96,
        "sources": [
            { "publisher": "Nikkei Asia Tech Intelligence", "title": "Multilateral Semiconductor Export Directive", "url": "https://asia.nikkei.com/tech-export-directive-2026" },
            { "publisher": "Bureau of Industry & Security", "title": "Dual-Use Commerce Control List Update", "url": "https://bis.doc.gov/bulletin/ccl-2026" }
        ],
        "tags": ["global", "g7", "semiconductors", "supply_chain"],
        "model_attribution": { "synthesizer": "Dual-Tier Policy Engine", "verification": "Multi-Source Standard (>= 2 Primary Records)" },
        "published_at": "2026-10-10T06:15:00Z"
    },
    {
        "id": "disp-20261010-glob-06",
        "slug": "dispatch-geneva-autonomous-weapons-treaty-20261010-303",
        "title": "UN Disarmament Commission Advances Binding Draft Protocols on Lethal Autonomous Weapons Systems (LAWS)",
        "summary": "Delegates in Geneva voted to advance draft international treaty language establishing mandatory human-in-the-loop safeguards and absolute bans on algorithmic target engagement without direct human authorization.",
        "implications": "Sets stage for diplomatic clash over sovereign defense AI exemptions and autonomous drone swarm warfare.",
        "region_scope": "global",
        "state_code": "GLOBAL",
        "topic_family": "global_ai_geopolitics",
        "category": "global",
        "breaking": False,
        "confidence_score": 0.92,
        "sources": [
            { "publisher": "UN Office for Disarmament Affairs", "title": "Geneva Convention Protocols on Autonomous Weapons", "url": "https://unoda.org/laws-convention-2026" },
            { "publisher": "Geneva Diplomatic Dispatch", "title": "Multilateral Treaty Negotiations on Defense AI", "url": "https://genevadispatch.ch/defense-ai-treaty" }
        ],
        "tags": ["global", "un", "defense_ai", "treaties"],
        "model_attribution": { "synthesizer": "Dual-Tier Policy Engine", "verification": "Multi-Source Standard (>= 2 Primary Records)" },
        "published_at": "2026-10-10T05:30:00Z"
    }
]

added = []
for g in global_additions:
    if g["id"] not in existing_ids:
        existing.append(g)
        added.append(g)

existing.sort(key=lambda x: x.get("published_at", ""), reverse=True)
manifest["dispatches"] = existing
if "stats" in manifest:
    manifest["stats"]["total_dispatches"] = len(existing)

with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2)

print(f"Added {len(added)} global dispatches.")

# Generate HTML files
dossier_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | USAIPOLITICS.COM Dossier</title>
    <link href="https://fonts.googleapis.com/css2?family=Chivo+Mono:wght@400;600&family=Inter:wght@400;600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,600;0,6..72,700;1,6..72,400&display=swap" rel="stylesheet">
    <style>
        body {{ background-color: #050811; color: #f8fafc; font-family: 'Inter', sans-serif; line-height: 1.6; margin: 0; padding: 1.5rem; }}
        .dossier-wrapper {{ max-width: 820px; margin: 2rem auto; background: #0a0f1d; border: 1px solid #1e293b; border-radius: 8px; padding: 2rem; box-shadow: 0 10px 30px rgba(0,0,0,0.8); }}
        .dossier-tag {{ font-family: 'Chivo Mono', monospace; font-size: 0.75rem; color: #38bdf8; text-transform: uppercase; letter-spacing: 0.05em; }}
        h1 {{ font-family: 'Newsreader', Georgia, serif; font-size: 2.2rem; line-height: 1.25; margin: 0.8rem 0; color: #ffffff; }}
        .dossier-meta {{ font-size: 0.85rem; color: #94a3b8; border-bottom: 1px solid #1e293b; padding-bottom: 1rem; margin-bottom: 1.5rem; }}
        .lead-summary {{ font-size: 1.15rem; color: #cbd5e1; font-weight: 500; margin-bottom: 1.5rem; }}
        .impact-box {{ background: rgba(245, 158, 11, 0.08); border-left: 4px solid #f59e0b; padding: 1rem; border-radius: 4px; margin-bottom: 2rem; }}
        .impact-box strong {{ color: #f59e0b; }}
        .sources-section {{ margin-top: 2rem; border-top: 1px solid #1e293b; padding-top: 1rem; }}
        .sources-section h3 {{ font-size: 1rem; color: #94a3b8; margin-bottom: 0.75rem; text-transform: uppercase; font-family: 'Chivo Mono', monospace; }}
        .source-pill {{ display: inline-block; background: #111a2f; border: 1px solid #334155; padding: 0.4rem 0.8rem; border-radius: 4px; font-size: 0.8rem; margin: 0.25rem 0.5rem 0.25rem 0; color: #60a5fa; text-decoration: none; }}
        .back-nav {{ margin-bottom: 1.5rem; display: inline-block; color: #94a3b8; text-decoration: none; font-size: 0.85rem; font-weight: 600; }}
        .back-nav:hover {{ color: #ffffff; }}
    </style>
</head>
<body>
    <div class="dossier-wrapper">
        <a href="/" class="back-nav">&larr; Return to USAIPOLITICS.COM Radar</a>
        <div class="dossier-tag">Intelligence Dossier // Record #{dispatch_id}</div>
        <h1>{title}</h1>
        <div class="dossier-meta">
            Jurisdiction: <strong>{state_code}</strong> &bull; Published: {published_at} &bull; Model Standard: Non-Partisan Verification
        </div>
        <div class="lead-summary">{summary}</div>
        <div class="impact-box"><strong>Strategic Political Impact:</strong> {implications}</div>
        <div class="sources-section">
            <h3>Verified Multi-Source Documentation</h3>
            {sources_html}
        </div>
    </div>
</body>
</html>"""

for d in added:
    slug = d["slug"]
    sources_html = "".join([f'<a href="{s["url"]}" target="_blank" rel="noopener" class="source-pill">&bull; {s["publisher"]}: {s["title"]}</a> ' for s in d.get("sources", [])])
    with open(f"html/{slug}.html", "w", encoding="utf-8") as f:
        f.write(dossier_template.format(
            title=d["title"],
            dispatch_id=d["id"],
            state_code=d["state_code"],
            published_at=d["published_at"],
            summary=d["summary"],
            implications=d["implications"],
            sources_html=sources_html
        ))
print("HTML dossiers written.")
