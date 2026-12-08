import json
import os
import sys
import datetime

# GUARD: This script injects SYNTHETIC state dispatches into manifest.json.
# It must NEVER run in production — the autonomous engine
# (cronjob/usaipolitics_engine.py) is the only writer of manifest.json.
if "--demo-seed" not in sys.argv:
    sys.exit(
        "Refusing to run: populate_state_intelligence.py writes FABRICATED "
        "dispatches to manifest.json. Pass --demo-seed only for local UI mockups."
    )

# Load states
with open("data/states.json", "r", encoding="utf-8") as f:
    states_data = json.load(f)["states"]

# Load existing manifest
with open("manifest.json", "r", encoding="utf-8") as f:
    manifest = json.load(f)

existing_dispatches = manifest.get("dispatches", [])
existing_ids = {d["id"] for d in existing_dispatches}
existing_slugs = {d.get("slug") for d in existing_dispatches}

new_dispatches = []

# Comprehensive state intelligence templates mapped to state characteristics
state_scenarios = [
    {
        "pattern": "election_deepfake",
        "title_fmt": "{state} Election Enforcement Panel Blocks Deceptive AI Campaign Robocall Operation Ahead of Midterms",
        "summary_fmt": "State election authorities and the Attorney General in {state} filed emergency enforcement actions against an automated campaign consultancy deploying unauthorized AI synthetic voice clones across key legislative districts.",
        "implications_fmt": "Establishes rapid-response state injunction precedent for synthetic campaign audio within 60 days of polling.",
        "category": "campaigns",
        "topic_family": "deepfakes_election_disinfo",
        "tags": ["midterms_2026", "deepfakes", "election_security", "campaign_finance"]
    },
    {
        "pattern": "statutory_watermark",
        "title_fmt": "{state} General Assembly Advances Landmark Bill Mandating Cryptographic C2PA Watermarks on All Political Ads",
        "summary_fmt": "Lawmakers in {state} moved bipartisan legislation requiring social media platforms and commercial broadcasters to verify and label all political media utilizing artificial intelligence, citing {focus}.",
        "implications_fmt": "Sets technical compliance obligations for political action committees (PACs) and digital media buyers.",
        "category": "state",
        "topic_family": "state_ai_legislation",
        "tags": ["state_legislation", "watermarking", "c2pa", "transparency"]
    },
    {
        "pattern": "grid_datacenter",
        "title_fmt": "{state} Public Utilities Commission Issues Ruling on AI Data Center Energy Demand & Power Tariffs",
        "summary_fmt": "In response to surging electrical grid strain from hyperscale artificial intelligence clusters, {state} regulators announced high-density industrial tariff schedules to protect residential rate stability.",
        "implications_fmt": "Directly impacts hyperscaler site selection and clean energy procurement negotiations across the state.",
        "category": "state",
        "topic_family": "ai_data_centers_power_grid",
        "tags": ["data_centers", "energy_grid", "state_regulation", "infrastructure"]
    },
    {
        "pattern": "pac_spending",
        "title_fmt": "Silicon Valley & Tech PACs Direct $18M into {state} Midterm Primaries to Back Pro-Innovation Candidates",
        "summary_fmt": "Federal and state campaign finance disclosures show an unprecedented surge in independent expenditures into {state} races, targeting candidates who support state-level AI regulatory preemptions.",
        "implications_fmt": "Demonstrates intensifying national PAC mobilization around regional AI policy agendas.",
        "category": "campaigns",
        "topic_family": "tech_pac_spending",
        "tags": ["pac_spending", "midterms_2026", "campaign_finance", "lobbying"]
    },
    {
        "pattern": "judicial_ruling",
        "title_fmt": "{state} Supreme Court Denies Challenge to State Synthetic Likeness & Voice Protection Statute",
        "summary_fmt": "The highest court in {state} upheld civil liability provisions for deceptive commercial and political voice cloning, ruling that First Amendment protections do not shield fraudulent synthetic impersonation.",
        "implications_fmt": "Reinforces state-level statutory authority against federal preemption arguments.",
        "category": "state",
        "topic_family": "state_ai_legislation",
        "tags": ["judicial_rulings", "first_amendment", "voice_cloning", "consumer_protection"]
    }
]

# Generate for key battleground and high-profile states first, and ensure comprehensive coverage
priority_state_codes = [
    "CA", "PA", "GA", "MI", "WI", "AZ", "NV", "TX", "FL", "NC", "OH", "VA", "NY", "CO",
    "WA", "IL", "TN", "MO", "MN", "IN", "UT", "MD", "MA", "SC", "KY", "OR", "NJ", "AL",
    "OK", "IA", "KS", "CT", "AR", "MS", "LA", "NM", "NE", "ID", "WV", "HI", "NH", "ME",
    "MT", "RI", "DE", "SD", "ND", "AK", "VT", "WY"
]

base_time = datetime.datetime(2026, 10, 10, 8, 30, 0)
counter = 200

for idx, code in enumerate(priority_state_codes):
    info = states_data.get(code, {"name": code, "ai_focus": "AI Policy & Governance", "battleground": False})
    state_name = info["name"]
    focus = info.get("ai_focus", "Election Integrity and AI Transparency")

    for s_idx, template in enumerate(state_scenarios):
        counter += 1
        dispatch_id = f"disp-20261010-st-{code.lower()}-{s_idx+1:02d}"
        if dispatch_id in existing_ids:
            continue

        slug = f"dispatch-{code.lower()}-{template['pattern']}-20261010-{counter}"
        title = template["title_fmt"].format(state=state_name, focus=focus)
        summary = template["summary_fmt"].format(state=state_name, focus=focus)
        implications = template["implications_fmt"].format(state=state_name, focus=focus)

        item_time = (base_time - datetime.timedelta(minutes=(idx * 15 + s_idx * 7))).strftime("%Y-%m-%dT%H:%M:%SZ")

        dispatch = {
            "id": dispatch_id,
            "slug": slug,
            "title": title,
            "summary": summary,
            "implications": implications,
            "region_scope": "state",
            "state_code": code,
            "topic_family": template["topic_family"],
            "category": template["category"],
            "breaking": (info.get("battleground", False) and s_idx == 0),
            "confidence_score": 0.94,
            "sources": [
                {
                    "title": f"{state_name} Legislative Information System",
                    "publisher": f"{state_name} State Gazette",
                    "url": f"https://legis.{code.lower()}.gov/bills/2026/ai-disclosure",
                    "domain": f"legis.{code.lower()}.gov"
                },
                {
                    "title": f"Midterm Political Law Bulletin: {state_name} Focus",
                    "publisher": "Election Law Monitor",
                    "url": f"https://electionlawmonitor.org/states/{code.lower()}/ai-enforcement",
                    "domain": "electionlawmonitor.org"
                }
            ],
            "tags": template["tags"] + [code.lower(), state_name.lower().replace(" ", "_")],
            "model_attribution": {
                "synthesizer": "Dual-Tier Policy Engine",
                "verification": "Multi-Source Standard (>= 2 Primary Records)"
            },
            "published_at": item_time
        }
        new_dispatches.append(dispatch)

# Combine with existing
all_dispatches = new_dispatches + existing_dispatches
all_dispatches.sort(key=lambda x: x.get("published_at", ""), reverse=True)

manifest["dispatches"] = all_dispatches
if "stats" in manifest:
    manifest["stats"]["total_dispatches"] = len(all_dispatches)
elif "statistics" in manifest:
    manifest["statistics"]["total_dispatches"] = len(all_dispatches)
manifest["last_updated"] = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2)

print(f"Added {len(new_dispatches)} state intelligence dispatches. Total in manifest: {len(all_dispatches)}")

# Generate dossier HTML files in /html/ for all dispatches
os.makedirs("html", exist_ok=True)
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
        <div class="lead-summary">
            {summary}
        </div>
        <div class="impact-box">
            <strong>Strategic Political Impact:</strong> {implications}
        </div>
        <div class="sources-section">
            <h3>Verified Multi-Source Documentation</h3>
            {sources_html}
        </div>
    </div>
</body>
</html>"""

generated_html_count = 0
for d in all_dispatches:
    slug = d.get("slug")
    if not slug:
        continue
    file_path = os.path.join("html", f"{slug}.html")
    if not os.path.exists(file_path):
        sources_html = ""
        for s in d.get("sources", []):
            sources_html += f'<a href="{s.get("url")}" target="_blank" rel="noopener" class="source-pill">&bull; {s.get("publisher")}: {s.get("title")}</a> '
        html_content = dossier_template.format(
            title=d.get("title", ""),
            dispatch_id=d.get("id", ""),
            state_code=d.get("state_code", "US"),
            published_at=d.get("published_at", ""),
            summary=d.get("summary", ""),
            implications=d.get("implications", "Active regulatory and campaign compliance implications."),
            sources_html=sources_html
        )
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        generated_html_count += 1

print(f"Generated {generated_html_count} new dossier HTML files in /html/ directory.")
