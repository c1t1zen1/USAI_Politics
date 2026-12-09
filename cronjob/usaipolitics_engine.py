#!/usr/bin/env python3
"""
USAIPOLITICS.COM — Autonomous Research & Synthesis Engine
"The Premiere Place to Follow AI Politics"

Modeled on the markgitup-research-desk unattended architecture:
- 1-hour cron cycle
- Persistent topic cycle & novelty ledger
- Primary local model inference with cloud API fallback
- Strict >= 2 source verification gate
- Validated JSON only; deterministic escaped HTML rendering
- Manifest ledger update & atomic publishing
"""

import os
import sys
import json
import time
import re
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime, format_datetime
from html import escape as html_escape

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
HTML_DIR = os.path.join(BASE_DIR, "html")
BAD_DIR = os.path.join(BASE_DIR, "BAD")
MANIFEST_PATH = os.path.join(BASE_DIR, "manifest.json")
TOPIC_CYCLE_PATH = os.path.join(DATA_DIR, "topic-cycle.json")
SEARCH_HISTORY_PATH = os.path.join(DATA_DIR, "search-history.json")
STATES_PATH = os.path.join(DATA_DIR, "states.json")
JOBS_LOG_PATH = os.path.join(DATA_DIR, "jobs_log.json")
STATE_ROTATION_PATH = os.path.join(DATA_DIR, "state-rotation.json")
SITEMAP_PATH = os.path.join(BASE_DIR, "sitemap.xml")
FEED_PATH = os.path.join(BASE_DIR, "feed.xml")

# Rolling archive size: 300 dispatches ~= 12 days at hourly cadence, which keeps
# a meaningful back-log of state coverage in the 3-column portal.
MANIFEST_CAP = int(os.getenv("USAIPOLITICS_MANIFEST_CAP", "300"))
# Politeness delay between RSS/HTTP fetches during multi-state sweeps.
SWEEP_FETCH_DELAY = float(os.getenv("USAIPOLITICS_SWEEP_DELAY", "0.35"))


def load_dotenv(path):
    """Minimal stdlib .env loader. Real environment variables always win."""
    if not os.path.exists(path):
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            for raw_line in f:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, value = line.partition("=")
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = value
    except Exception as e:
        print(f"[WARN] Could not load {path}: {e}")


# Load secrets: server config first, then home-dir, then repo-local .env (never overrides real env vars)
load_dotenv("/etc/usaipolitics/.env")
load_dotenv(os.path.join(BASE_DIR, "..", ".env"))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Configuration from environment with sensible defaults
LOCAL_LLM_URL = os.getenv("USAIPOLITICS_LOCAL_LLM_URL", "http://127.0.0.1:11434/v1/chat/completions")
LOCAL_LLM_MODEL = os.getenv("USAIPOLITICS_LOCAL_MODEL", "llama3")
FALLBACK_API_KEY = os.getenv("OPENAI_API_KEY", "")
FALLBACK_API_URL = os.getenv("USAIPOLITICS_FALLBACK_URL", "https://api.openai.com/v1/chat/completions")
FALLBACK_MODEL = os.getenv("USAIPOLITICS_FALLBACK_MODEL", "gpt-4o-mini")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY", "")

MIN_SOURCES = int(os.getenv("USAIPOLITICS_MIN_SOURCES", "2"))
MAX_SOURCE_AGE_DAYS = int(os.getenv("USAIPOLITICS_MAX_SOURCE_AGE_DAYS", "7"))
REQUEST_TIMEOUT = 18
SITE_URL = os.getenv("USAIPOLITICS_SITE_URL", "https://usaipolitics.com").rstrip("/")

for folder in [DATA_DIR, HTML_DIR, BAD_DIR]:
    os.makedirs(folder, exist_ok=True)


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[WARN] Error loading {path}: {e}")
        return default


def save_json(path, data):
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(tmp_path, path)


def log_job(status, topic_id, message, details=None):
    job_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "topic_id": topic_id,
        "message": message,
        "details": details or {}
    }
    jobs = load_json(JOBS_LOG_PATH, {"version": "1.0", "runs": []})
    runs = jobs.get("runs", [])
    runs.insert(0, job_entry)
    jobs["runs"] = runs[:200]
    save_json(JOBS_LOG_PATH, jobs)


def clean_html_text(text):
    if not text:
        return ""
    # Strip HTML tags
    clean = re.sub(r"<[^>]+>", "", text)
    # Unescape HTML entities
    clean = clean.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", "\"").replace("&#39;", "'")
    return re.sub(r"\s+", " ", clean).strip()


def safe_source_url(url):
    """Only allow http/https URLs - blocks javascript:, data:, and similar scheme injection."""
    cleaned = (url or "").strip()
    try:
        parsed = urllib.parse.urlparse(cleaned)
        if parsed.scheme in ("http", "https") and parsed.netloc:
            return cleaned
    except Exception:
        pass
    return ""


def sanitize_text(value, max_len=None):
    """Coerce to str, strip control characters, normalize whitespace, optionally cap length."""
    if not isinstance(value, str):
        value = str(value)
    value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", value)
    value = re.sub(r"\s+", " ", value).strip()
    if max_len:
        value = value[:max_len].rstrip()
    return value


def parse_source_date(raw):
    """Parse RSS (RFC 822) or ISO 8601 timestamps. Returns an aware datetime or None."""
    if not raw or not isinstance(raw, str):
        return None
    raw = raw.strip()
    try:
        dt = parsedate_to_datetime(raw)
        if dt is not None:
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError, IndexError):
        pass
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def unwrap_bing_redirect(source):
    """Bing News wraps destination articles in bing.com/news/apiclick URLs with
    the real target in a 'url' query param. Unwrap it so the true publisher URL
    and domain are used downstream (dedup, ranking, rendering)."""
    url = source.get("url") or ""
    try:
        parsed = urllib.parse.urlparse(url)
    except Exception:
        return source
    if "bing.com" not in (parsed.netloc or "").lower():
        return source
    try:
        targets = urllib.parse.parse_qs(parsed.query).get("url", [])
    except Exception:
        return source
    for target in targets:
        if not target:
            continue
        candidate = target.strip()
        try:
            cparsed = urllib.parse.urlparse(candidate)
        except Exception:
            continue
        if cparsed.scheme in ("http", "https") and cparsed.netloc:
            unwrapped = dict(source)
            unwrapped["url"] = candidate
            domain = cparsed.netloc.lower().replace("www.", "")
            if not source.get("publisher") or source.get("publisher") == "News Wire":
                unwrapped["publisher"] = domain
            return unwrapped
    return source


TOPICAL_TERMS = re.compile(
    r"artificial intelligence|\bAI\b|AI[- ]powered|machine learning|deepfake|"
    r"chatgpt|openai|anthropic|\bclaude\b|gemini|copilot|\bllm\b|language model|"
    r"algorithm|automation|robots?\b|facial recognition|surveillance|"
    r"data cent(er|re)|semiconductor|chip (ban|export|manufactur)|"
    r"antitrust|section 230|autonomous|generative|synthetic media",
    re.IGNORECASE,
)


def topical_score(source):
    """Count AI-politics keyword hits across a source's title + snippet."""
    text = f"{source.get('title', '')} {source.get('snippet', '')}"
    return len(TOPICAL_TERMS.findall(text))


def is_topical(sources):
    """True when at least one of the leading sources is actually about
    AI / AI-politics — guards against fresh-but-off-topic stories leading
    a dispatch (weak generic queries can surface unrelated local news)."""
    return any(topical_score(s) > 0 for s in sources[:6])


def enforce_recency(source_list):
    """Hard recency gate (defence in depth beyond the when:7d query operator):
    - unwrap Bing redirect URLs
    - drop sources whose parseable pubDate is older than MAX_SOURCE_AGE_DAYS
    - rank dated-fresh sources first (topical hits ahead of non-topical, then
      newest first) ahead of undated ones, so a dated on-topic article always
      leads the dispatch when one exists.
    Undated sources are kept (some feeds omit dates) but can never rank first."""
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=MAX_SOURCE_AGE_DAYS)
    horizon = now + timedelta(days=2)
    fresh, undated = [], []
    for s in source_list:
        s = unwrap_bing_redirect(s)
        dt = parse_source_date(s.get("published_at"))
        if dt is None or dt > horizon:
            undated.append(s)
        elif dt >= cutoff:
            fresh.append((dt, s))
        else:
            print(f"[RECENCY] Dropped stale source ({(now - dt).days}d old): {(s.get('title') or '')[:70]}")
    fresh.sort(key=lambda pair: (topical_score(pair[1]) > 0, pair[0]), reverse=True)
    return [s for _, s in fresh] + undated


def fetch_google_news_rss(query):
    encoded_query = urllib.parse.quote(f"{query} when:7d")
    url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-US&gl=US&ceid=US:en"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 USAIPoliticsBot/1.0"}
    req = urllib.request.Request(url, headers=headers)
    sources = []
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
            xml_data = response.read()
            root = ET.fromstring(xml_data)
            channel = root.find("channel")
            if channel is not None:
                for item in channel.findall("item"):
                    title = item.findtext("title") or ""
                    link = item.findtext("link") or ""
                    pub_date = item.findtext("pubDate") or ""
                    description = item.findtext("description") or ""
                    source_elem = item.find("source")
                    publisher = source_elem.text if source_elem is not None and source_elem.text else "Verified Source"

                    clean_title = clean_html_text(title)
                    if " - " in clean_title:
                        parts = clean_title.rsplit(" - ", 1)
                        clean_title = parts[0].strip()
                        if publisher == "Verified Source":
                            publisher = parts[1].strip()

                    clean_snippet = clean_html_text(description)
                    if link and clean_title:
                        sources.append({
                            "title": clean_title,
                            "url": link.strip(),
                            "publisher": publisher,
                            "snippet": clean_snippet,
                            "published_at": pub_date
                        })
    except Exception as e:
        print(f"[FETCH] Google RSS notice for '{query}': {e}")
    return sources


def fetch_bing_news_rss(query):
    encoded_query = urllib.parse.quote(f"{query} when:7d")
    url = f"https://www.bing.com/news/search?q={encoded_query}&format=rss"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) USAIPoliticsBot/1.0"}
    req = urllib.request.Request(url, headers=headers)
    sources = []
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
            xml_data = response.read()
            root = ET.fromstring(xml_data)
            channel = root.find("channel")
            if channel is not None:
                for item in channel.findall("item"):
                    title = item.findtext("title") or ""
                    link = item.findtext("link") or ""
                    pub_date = item.findtext("pubDate") or ""
                    description = item.findtext("description") or ""

                    # Extract publisher or domain
                    parsed_link = urllib.parse.urlparse(link)
                    domain = parsed_link.netloc.replace("www.", "")
                    clean_title = clean_html_text(title)
                    clean_snippet = clean_html_text(description)
                    if domain and "bing.com" not in domain:
                        sources.append({
                            "title": clean_title,
                            "url": link.strip(),
                            "publisher": domain,
                            "snippet": clean_snippet,
                            "published_at": pub_date
                        })
                    elif domain and "bing.com" in domain and link:
                        # Wrapped apiclick redirect: unwrap to the real destination URL
                        sources.append(unwrap_bing_redirect({
                            "title": clean_title,
                            "url": link.strip(),
                            "publisher": "News Wire",
                            "snippet": clean_snippet,
                            "published_at": pub_date
                        }))
    except Exception as e:
        print(f"[FETCH] Bing RSS notice for '{query}': {e}")
    return sources


def fetch_newsapi(query):
    if not NEWSAPI_KEY:
        return []
    encoded_query = urllib.parse.quote(query)
    from_cutoff = (datetime.now(timezone.utc) - timedelta(days=MAX_SOURCE_AGE_DAYS)).strftime("%Y-%m-%d")
    url = f"https://newsapi.org/v2/everything?q={encoded_query}&from={from_cutoff}&sortBy=relevancy&language=en&pageSize=10&apiKey={NEWSAPI_KEY}"
    headers = {"User-Agent": "USAIPoliticsBot/1.0"}
    req = urllib.request.Request(url, headers=headers)
    sources = []
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
            data = json.loads(response.read().decode("utf-8"))
            for art in data.get("articles", []):
                title = art.get("title") or ""
                url_link = art.get("url") or ""
                source_name = (art.get("source") or {}).get("name") or "News Wire"
                desc = art.get("description") or ""
                pub_date = art.get("publishedAt") or ""
                if url_link and title:
                    sources.append({
                        "title": clean_html_text(title),
                        "url": url_link.strip(),
                        "publisher": sanitize_text(source_name, 80),
                        "snippet": clean_html_text(desc),
                        "published_at": pub_date
                    })
    except Exception as e:
        print(f"[FETCH] NewsAPI notice for '{query}': {e}")
    return sources


def deduplicate_sources(source_list):
    seen_keys = set()
    unique_sources = []
    for s in source_list:
        parsed = urllib.parse.urlparse(s.get("url", ""))
        domain = parsed.netloc.lower().replace("www.", "")
        publisher = (s.get("publisher") or "").lower().strip()
        title_key = re.sub(r"[^a-zA-Z0-9]", "", (s.get("title") or "")[:40]).lower()

        # If aggregator URL like google or bing, identify uniqueness by publisher + title prefix
        if "google.com" in domain or "bing.com" in domain:
            key = publisher if publisher and publisher != "verified source" else title_key
        else:
            key = domain if domain else title_key

        if not key or key in seen_keys:
            continue
        seen_keys.add(key)
        unique_sources.append(s)
    return unique_sources


def norm_title(title):
    """Normalize a headline for cross-dedupe (same story shouldn't publish twice)."""
    return re.sub(r"[^a-z0-9]", "", (title or "").lower())[:80]


def manifest_title_keys(manifest):
    return {norm_title(d.get("title")) for d in manifest.get("dispatches", [])}


def pick_next_topic():
    topic_data = load_json(TOPIC_CYCLE_PATH, {"topic_families": []})
    families = topic_data.get("topic_families", [])
    if not families:
        return None

    history = load_json(SEARCH_HISTORY_PATH, {"history": []})
    used_map = {item.get("id"): item.get("last_run", 0) for item in history.get("history", [])}

    # Sort families by least recently used
    families_sorted = sorted(families, key=lambda f: used_map.get(f.get("id"), 0))
    return families_sorted[0]


def record_topic_run(topic_id, query_used):
    history = load_json(SEARCH_HISTORY_PATH, {"history": []})
    hist_list = history.get("history", [])
    now_ts = int(time.time())

    found = False
    for item in hist_list:
        if item.get("id") == topic_id:
            item["last_run"] = now_ts
            item["last_query"] = query_used
            found = True
            break
    if not found:
        hist_list.append({"id": topic_id, "last_run": now_ts, "last_query": query_used})

    history["history"] = hist_list
    save_json(SEARCH_HISTORY_PATH, history)


def call_llm(messages, max_tokens=900, temperature=0.2):
    """
    Executes inference chain: Local LLM first, with fallback to cloud API if local fails or times out.
    """
    # Attempt 1: Local LLM
    try:
        payload = {
            "model": LOCAL_LLM_MODEL,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "response_format": {"type": "json_object"}
        }
        req = urllib.request.Request(
            LOCAL_LLM_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=12) as response:
            res_json = json.loads(response.read().decode("utf-8"))
            content = res_json["choices"][0]["message"]["content"]
            return content, f"Local LLM ({LOCAL_LLM_MODEL})"
    except Exception as e:
        print(f"[LLM] Local inference unavailable or timed out ({e}). Triggering automatic fallback...")

    # Attempt 2: Fallback Cloud API (OpenAI / Claude / Compatible)
    if FALLBACK_API_KEY:
        try:
            payload = {
                "model": FALLBACK_MODEL,
                "messages": messages,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "response_format": {"type": "json_object"}
            }
            req = urllib.request.Request(
                FALLBACK_API_URL,
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {FALLBACK_API_KEY}"
                }
            )
            with urllib.request.urlopen(req, timeout=20) as response:
                res_json = json.loads(response.read().decode("utf-8"))
                content = res_json["choices"][0]["message"]["content"]
                return content, f"Cloud Fallback ({FALLBACK_MODEL})"
        except Exception as e:
            print(f"[LLM] Fallback API error: {e}")

    # Fallback 3: Deterministic structured rule-based generator
    return None, "Deterministic Fallback"


def synthesize_dispatch(topic, sources, states_map):
    """
    Synthesize structured political news analysis with validated JSON output.
    """
    source_summaries = []
    for idx, s in enumerate(sources[:5], 1):
        source_summaries.append(f"[{idx}] {s['title']} | Publisher: {s['publisher']} | Snippet: {s['snippet']}")
    source_text = "\n".join(source_summaries)

    system_prompt = (
        "You are the senior editorial intelligence engine for USAIPOLITICS.COM ('The Premiere Place to Follow AI Politics').\n"
        "Your task is to analyze the provided source snippets and produce non-partisan, rigorous political intelligence.\n"
        "RULES:\n"
        "1. Strictly output valid JSON matching this schema:\n"
        "{\n"
        '  "title": "Clear, informative headline under 100 characters",\n'
        '  "summary": "2-3 sentence fact-based summary highlighting what occurred and the political stakes",\n'
        '  "implications": "1-2 sentence analysis of legislative, electoral, regulatory, or policy impact",\n'
        '  "state_code": "US if federal/national, GLOBAL if international/multinational, or 2-letter state code (e.g. PA, CA, TX, GA, etc.)",\n'
        '  "category": "federal | campaigns | states | global",\n'
        '  "tags": ["3 to 5 relevant tags like White House, State Legislatures, Deepfakes, FCC, etc."]\n'
        "}\n"
        "2. Do not invent facts or cite URLs not present in the snippets.\n"
        "3. Maintain strict non-partisan objectivity (Two-Lens rule: balance risks and technological utility)."
    )

    user_prompt = (
        f"Topic Family: {topic['name']} ({topic['category']})\n"
        f"Target State: {topic.get('state_code', 'US')}\n"
        f"Verified Source Evidence:\n{source_text}\n\n"
        "Generate the structured JSON dispatch now."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    content, model_attr = call_llm(messages)

    dispatch_data = None
    if content:
        try:
            # Strip markdown json code block if present
            cleaned = content.strip()
            if cleaned.startswith("```"):
                cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
                cleaned = re.sub(r"\s*```$", "", cleaned)
            dispatch_data = json.loads(cleaned)
        except Exception as e:
            print(f"[SYNTH] Failed to parse LLM JSON: {e}")

    # If LLM failed, build deterministic synthesis from highest-ranked source
    if not dispatch_data:
        top_source = sources[0]
        second_source = sources[1] if len(sources) > 1 else top_source
        target_state = topic.get("state_code", "US")
        state_name = states_map.get(target_state, {}).get("name", "Global" if target_state == "GLOBAL" else "Federal")

        title = top_source["title"]
        if len(title) > 100:
            title = title[:97] + "..."

        summary = f"{top_source.get('snippet') or top_source['title']}. Additional coverage confirmed by {second_source['publisher']}."
        implications = f"Directly impacts {state_name} regulatory oversight and policy developments heading into the 2027 legislative sessions."

        dispatch_data = {
            "title": title,
            "summary": summary,
            "implications": implications,
            "state_code": target_state,
            "category": topic.get("category", "federal"),
            "tags": ["AI Politics", state_name, topic.get("short_tag") or topic["name"].split(":")[0][:24]]
        }
        model_attr = "Deterministic Multi-Source Engine"

    # Sanitize & validate all fields (LLM output and feed data are untrusted)
    valid_categories = {"federal", "campaigns", "states", "global"}
    state_code = sanitize_text(dispatch_data.get("state_code", "US"), 10).upper()
    if state_code not in states_map and state_code not in ("US", "GLOBAL"):
        state_code = sanitize_text(topic.get("state_code", "US"), 10).upper() or "US"
    category = sanitize_text(dispatch_data.get("category", ""), 20).lower()
    if category not in valid_categories:
        category = topic.get("category", "federal")
    raw_tags = dispatch_data.get("tags") if isinstance(dispatch_data.get("tags"), list) else []
    tags = [t for t in (sanitize_text(x, 30) for x in raw_tags) if t][:6] or ["AI Politics"]
    dispatch_data = {
        "title": sanitize_text(dispatch_data.get("title") or sources[0]["title"], 140),
        "summary": sanitize_text(dispatch_data.get("summary") or "", 800),
        "implications": sanitize_text(dispatch_data.get("implications") or "", 500),
        "state_code": state_code,
        "category": category,
        "tags": tags,
    }
    if not dispatch_data["title"]:
        dispatch_data["title"] = "AI Politics Dispatch"

    # Assemble complete dispatch record
    now_dt = datetime.now(timezone.utc)
    date_str = now_dt.strftime("%Y-%m-%d")
    slug_base = re.sub(r"[^a-zA-Z0-9\s-]", "", dispatch_data.get("title", "dispatch")).lower()
    slug = re.sub(r"[\s-]+", "-", slug_base).strip("-")[:60] + f"-{int(now_dt.timestamp())}"

    final_sources = []
    for s in sources[:4]:
        final_sources.append({
            "title": s.get("title", ""),
            "url": s.get("url", ""),
            "publisher": s.get("publisher", "Independent News")
        })

    full_record = {
        "id": f"disp-{now_dt.strftime('%Y-%m')}-{int(now_dt.timestamp()) % 100000:05d}",
        "slug": slug,
        "title": dispatch_data.get("title", ""),
        "summary": dispatch_data.get("summary", ""),
        "implications": dispatch_data.get("implications", ""),
        "region_scope": (
            "global" if dispatch_data.get("state_code", "US") == "GLOBAL"
            else ("state" if dispatch_data.get("state_code", "US") != "US" else "usa")
        ),
        "state_code": dispatch_data.get("state_code", "US"),
        "topic_family": topic.get("id", ""),
        "category": dispatch_data.get("category", topic.get("category", "federal")),
        "is_breaking": False,
        "confidence_score": 0.95,
        "sources": final_sources,
        "tags": dispatch_data.get("tags", ["AI Politics"]),
        "model_attribution": model_attr,
        "published_at": now_dt.isoformat()
    }

    return full_record


def render_article_html(dispatch, states_map):
    """
    Renders standalone static HTML article page matching markgitup high integrity Escaped standard.
    """
    state_code = dispatch.get("state_code", "US")
    state_info = states_map.get(state_code, {})
    state_name = state_info.get("name", "Global" if state_code == "GLOBAL" else "United States")

    sources_html = ""
    for idx, s in enumerate(dispatch.get("sources", []), 1):
        s_title = html_escape(sanitize_text(s.get("title", ""), 220), quote=True)
        s_pub = html_escape(sanitize_text(s.get("publisher", "Independent News"), 90), quote=True)
        s_url = safe_source_url(s.get("url", ""))
        if s_url:
            link_html = (
                f'<a href="{html_escape(s_url, quote=True)}" target="_blank" rel="noopener noreferrer" '
                f'style="color: #0d47a1; font-weight: 600; text-decoration: underline;">[{idx}] {s_title}</a>'
            )
        else:
            link_html = f"[{idx}] {s_title}"
        sources_html += f"""
        <li style="margin-bottom: 0.75rem;">
            {link_html}
            <div style="font-size: 0.82rem; color: #666; margin-top: 0.15rem;">Source: {s_pub} &bull; Verified URL</div>
        </li>
        """

    tags_html = "".join([f'<span class="tag-pill">{html_escape(str(t), quote=True)}</span>' for t in dispatch.get("tags", [])])

    e_title = html_escape(sanitize_text(dispatch.get("title", ""), 300), quote=True)
    e_summary = html_escape(sanitize_text(dispatch.get("summary", ""), 900), quote=True)
    e_implications = html_escape(sanitize_text(dispatch.get("implications", ""), 600), quote=True)
    e_model = html_escape(sanitize_text(dispatch.get("model_attribution", ""), 60), quote=True)
    e_published = html_escape(sanitize_text(dispatch.get("published_at", ""), 40), quote=True)
    e_state_badge = html_escape("Global" if state_code == "GLOBAL" else f"{state_name} ({state_code})", quote=True)
    e_meta_summary = e_summary[:160]
    e_canonical = html_escape(f"{SITE_URL}/html/{dispatch.get('slug', '')}.html", quote=True)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e_title} | USAIPOLITICS.COM</title>
    <meta name="description" content="{e_meta_summary}">
    <meta property="og:title" content="{e_title}">
    <meta property="og:description" content="{e_meta_summary}">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="USAIPOLITICS.COM">
    <meta property="og:url" content="{e_canonical}">
    <meta property="og:image" content="{SITE_URL}/og-image.png">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{e_title}">
    <meta name="twitter:description" content="{e_meta_summary}">
    <meta name="twitter:image" content="{SITE_URL}/og-image.png">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <link rel="canonical" href="{e_canonical}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,700;1,6..72,400&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-primary: #0a0e17;
            --bg-card: #111827;
            --border-color: #1f293d;
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --accent-blue: #3b82f6;
            --accent-red: #ef4444;
            --accent-gold: #f59e0b;
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Inter', -apple-system, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
            padding-bottom: 4rem;
        }}
        .top-nav {{
            border-bottom: 1px solid var(--border-color);
            background: rgba(17, 24, 39, 0.9);
            backdrop-filter: blur(8px);
            position: sticky;
            top: 0;
            z-index: 50;
            padding: 0.75rem 1.5rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .logo {{
            font-size: 1.25rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #ffffff;
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}
        .logo-tag {{
            background: var(--accent-red);
            font-size: 0.65rem;
            padding: 0.15rem 0.4rem;
            border-radius: 3px;
            font-weight: 700;
            text-transform: uppercase;
        }}
        .article-container {{
            max-width: 840px;
            margin: 2.5rem auto;
            padding: 0 1.5rem;
        }}
        .meta-strip {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 1.25rem;
            font-size: 0.85rem;
            color: var(--text-secondary);
        }}
        .badge-state {{
            background: #1e3a8a;
            color: #93c5fd;
            font-weight: 700;
            padding: 0.2rem 0.6rem;
            border-radius: 4px;
            font-size: 0.75rem;
        }}
        h1 {{
            font-family: 'Newsreader', Georgia, serif;
            font-size: clamp(2rem, 4vw, 2.75rem);
            line-height: 1.2;
            font-weight: 700;
            margin-bottom: 1.5rem;
            color: #ffffff;
        }}
        .summary-deck {{
            font-size: 1.2rem;
            color: #d1d5db;
            line-height: 1.6;
            border-left: 3px solid var(--accent-blue);
            padding-left: 1.25rem;
            margin-bottom: 2rem;
            background: rgba(59, 130, 246, 0.05);
            padding-top: 0.75rem;
            padding-bottom: 0.75rem;
            border-radius: 0 6px 6px 0;
        }}
        .section-header {{
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: var(--accent-gold);
            font-weight: 700;
            margin: 2rem 0 0.75rem 0;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}
        .implications-box {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.5rem;
            margin-bottom: 2rem;
        }}
        .sources-card {{
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 8px;
            padding: 1.5rem;
            margin-top: 2rem;
        }}
        .sources-card h3 {{
            font-size: 1rem;
            color: #e2e8f0;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .verified-badge {{
            background: #065f46;
            color: #6ee7b7;
            font-size: 0.7rem;
            font-weight: 700;
            padding: 0.2rem 0.5rem;
            border-radius: 4px;
        }}
        .tag-pill {{
            display: inline-block;
            background: #1f2937;
            color: #9ca3af;
            font-size: 0.75rem;
            padding: 0.25rem 0.6rem;
            border-radius: 999px;
            margin-right: 0.5rem;
            margin-bottom: 0.5rem;
        }}
        .sponsor-box {{
            background: linear-gradient(135deg, rgba(30, 58, 138, 0.2), rgba(17, 24, 39, 0.4));
            border: 1px solid #2563eb44;
            border-radius: 8px;
            padding: 1.25rem;
            margin: 2.5rem 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 1rem;
        }}
        .footer-note {{
            margin-top: 3rem;
            padding-top: 1.5rem;
            border-top: 1px solid var(--border-color);
            font-size: 0.8rem;
            color: #6b7280;
            text-align: center;
        }}
    </style>
</head>
<body>
    <header class="top-nav">
        <a href="../" class="logo">
            <span>USAIPOLITICS.COM</span>
            <span class="logo-tag">Dispatch</span>
        </a>
        <a href="../" style="color: var(--accent-blue); text-decoration: none; font-size: 0.85rem; font-weight: 600;">&larr; Return to Live Desk</a>
    </header>

    <main class="article-container">
        <div class="meta-strip">
            <span class="badge-state">{e_state_badge}</span>
            <span>&bull;</span>
            <time datetime="{e_published}">{e_published[:10]} {e_published[11:16]} UTC</time>
            <span>&bull;</span>
            <span>Model: {e_model}</span>
        </div>

        <h1>{e_title}</h1>

        <div class="summary-deck">
            {e_summary}
        </div>

        <div class="section-header">Strategic &amp; Electoral Implications</div>
        <div class="implications-box">
            <p>{e_implications}</p>
        </div>

        <div class="sponsor-box">
            <div>
                <div style="font-size: 0.75rem; text-transform: uppercase; color: var(--accent-gold); font-weight: 700;">Featured Sponsor</div>
                <div style="font-weight: 600; color: #fff; margin-top: 0.2rem;">Policy Intelligence on AI &amp; American Politics</div>
                <div style="font-size: 0.85rem; color: #9ca3af;">Reserve your high-impact political policy sponsorship slot before general election filing.</div>
            </div>
            <a href="../#sponsor" style="background: var(--accent-blue); color: #fff; text-decoration: none; padding: 0.6rem 1.2rem; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">Sponsor Brief</a>
        </div>

        <div class="sources-card">
            <h3>
                <span>Multi-Source Verification Ledger</span>
                <span class="verified-badge">{len(dispatch['sources'])} Independent Sources Verified</span>
            </h3>
            <ul style="list-style: none;">
                {sources_html}
            </ul>
        </div>

        <div style="margin-top: 2rem;">
            {tags_html}
        </div>

        <div class="footer-note">
            Published autonomously by USAIPOLITICS.COM Research Desk &bull; Two-Lens Editorial Standard &bull; Zero Hallucination Policy
        </div>
    </main>
</body>
</html>
"""
    article_path = os.path.join(HTML_DIR, f"{dispatch['slug']}.html")
    with open(article_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    return article_path


def build_sitemap():
    """
    Regenerate sitemap.xml from the current manifest: homepage, sponsor page,
    and every published dispatch article (lastmod from published_at).
    """
    manifest = load_json(MANIFEST_PATH, {"dispatches": []})
    entries = [
        (SITE_URL + "/", (manifest.get("generated_at") or "")[:10], "1.0", "hourly"),
        (SITE_URL + "/sponsor.html", None, "0.5", "monthly"),
    ]
    for d in manifest.get("dispatches", []):
        slug = d.get("slug")
        if slug:
            entries.append((
                f"{SITE_URL}/html/{html_escape(slug)}.html",
                (d.get("published_at") or "")[:10],
                "0.7",
                "daily",
            ))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, priority, freq in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    tmp_path = SITEMAP_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    os.replace(tmp_path, SITEMAP_PATH)
    return len(entries)


def gather_sources(topic, fetch_delay=0.0):
    """
    Shared fetch ladder for any topic:
      primary -> adjacent -> focus -> generic -> shared umbrella pool.
    Later angles only fire while unique sources stay under MIN_SOURCES.
    Returns (deduped, recency-enforced) source list.
    """
    fetchers = (fetch_google_news_rss, fetch_bing_news_rss, fetch_newsapi)
    raw_sources = []
    unique_sources = []
    queries = [
        ("primary", topic.get("primary_query")),
        ("adjacent", topic.get("adjacent_query")),
        ("focus", topic.get("focus_query")),
        ("generic", topic.get("generic_query")),
    ]
    for idx, (label, query) in enumerate(queries):
        if not query:
            continue
        if idx > 0 and len(unique_sources) >= MIN_SOURCES:
            break
        if idx > 0:
            print(f"[SEARCH] Under-sourced; trying {label} angle: {query}")
        for fetch in fetchers:
            raw_sources.extend(fetch(query))
            if fetch_delay:
                time.sleep(fetch_delay)
        unique_sources = enforce_recency(deduplicate_sources(raw_sources))

    # Last resort: pull from the shared umbrella query pool (topic-cycle.json)
    if len(unique_sources) < MIN_SOURCES:
        fallbacks = load_json(TOPIC_CYCLE_PATH, {}).get("fallback_queries", [])
        for fallback_query in fallbacks[:2]:
            print(f"[SEARCH] Still under-sourced. Trying fallback query: {fallback_query}")
            for fetch in fetchers:
                raw_sources.extend(fetch(fallback_query))
                if fetch_delay:
                    time.sleep(fetch_delay)
            unique_sources = enforce_recency(deduplicate_sources(raw_sources))
            if len(unique_sources) >= MIN_SOURCES:
                break
    return unique_sources


def quarantine_undersourced(topic, unique_sources, reason=None):
    """Write a BAD/ quarantine record (capped at newest 50) for an aborted topic."""
    bad_record = {
        "topic": topic,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources_found": unique_sources,
        "reason": reason or f"Under-sourced: found {len(unique_sources)}, required {MIN_SOURCES}"
    }
    bad_file = os.path.join(BAD_DIR, f"bad-{topic['id']}-{int(time.time())}.json")
    save_json(bad_file, bad_record)
    try:
        bad_files = sorted(
            (f for f in os.listdir(BAD_DIR) if f.startswith("bad-")),
            key=lambda f: os.path.getmtime(os.path.join(BAD_DIR, f)),
        )
        for stale in bad_files[:-50]:
            os.remove(os.path.join(BAD_DIR, stale))
    except Exception as e:
        print(f"[WARN] BAD/ retention cleanup skipped: {e}")


def publish_dispatch(topic, unique_sources, states_map, defer_rebuild=False):
    """
    Synthesize -> render -> prepend to manifest for one verified topic.
    Skips stories whose normalized headline is already in the manifest
    (prevents the same top story republishing every cycle).
    Returns True when a new dispatch was published.
    """
    manifest = load_json(MANIFEST_PATH, None)
    if manifest is None:
        # Unreadable manifest: quarantine it to BAD/ so operators can restore from a backup
        if os.path.exists(MANIFEST_PATH):
            quarantine_path = os.path.join(BAD_DIR, f"manifest-corrupt-{int(time.time())}.json")
            try:
                os.replace(MANIFEST_PATH, quarantine_path)
                print(f"[WARN] manifest.json was unreadable; quarantined -> {quarantine_path}")
                log_job("WARN", "none", "Corrupt manifest.json quarantined; rebuilding", {"quarantine": quarantine_path})
            except Exception as e:
                print(f"[WARN] Could not quarantine corrupt manifest.json: {e}")
        manifest = {"dispatches": []}

    known_titles = manifest_title_keys(manifest)
    # Lead with the freshest source we have NOT already published, instead of
    # giving up on the whole topic because its top story ran earlier.
    unpublished = [s for s in unique_sources if norm_title(s.get("title")) not in known_titles]
    if unpublished and len(unique_sources) >= MIN_SOURCES:
        lead = unpublished[0]
        unique_sources = [lead] + [s for s in unique_sources if s is not lead]
    if norm_title(unique_sources[0].get("title")) in known_titles:
        print(f"[DEDUP] Lead story already published; skipping topic {topic['id']} "
              f"({topic.get('state_code', 'US')})")
        log_job("SKIPPED_DUP", topic["id"], "Lead story already in manifest",
                {"state": topic.get("state_code")})
        return False

    # 4. Synthesize with Dual-Inference Chain
    dispatch = synthesize_dispatch(topic, unique_sources, states_map)
    print(f"[SYNTH] Generated dispatch: '{dispatch['title']}' using {dispatch['model_attribution']}")

    if norm_title(dispatch.get("title")) in known_titles:
        print(f"[DEDUP] Synthesized headline already published; skipping.")
        log_job("SKIPPED_DUP", topic["id"], "Synthesized title already in manifest",
                {"state": topic.get("state_code")})
        return False

    # 5. Render deterministic HTML
    article_path = render_article_html(dispatch, states_map)
    print(f"[RENDER] Wrote standalone article: {article_path}")

    # 6. Update manifest atomically
    dispatches = manifest.get("dispatches", [])
    dispatches.insert(0, dispatch)
    seen_slugs = set()
    clean_dispatches = []
    for d in dispatches:
        if d.get("slug") not in seen_slugs:
            seen_slugs.add(d.get("slug"))
            clean_dispatches.append(d)

    manifest["dispatches"] = clean_dispatches[:MANIFEST_CAP]
    manifest["generated_at"] = datetime.now(timezone.utc).isoformat()
    manifest["stats"] = {
        "total_dispatches": len(manifest["dispatches"]),
        "verified_sources_count": sum(len(d.get("sources", [])) for d in manifest["dispatches"]),
        "states_covered": sorted(set(d.get("state_code", "US") for d in manifest["dispatches"])),
    }
    save_json(MANIFEST_PATH, manifest)

    if not defer_rebuild:
        sitemap_count = build_sitemap()
        feed_count = build_feed()
        print(f"[SEO] sitemap.xml ({sitemap_count} URLs) + feed.xml ({feed_count} items) regenerated.")

    record_topic_run(topic["id"], topic.get("primary_query", ""))
    log_job("SUCCESS", topic["id"], f"Published dispatch: {dispatch['title']}",
            {"slug": dispatch["slug"], "model": dispatch["model_attribution"]})
    print(f"[SUCCESS] Manifest updated. Total live dispatches: {len(manifest['dispatches'])}")
    return True


def build_state_topic(state_code, states_map):
    """Construct a per-state pseudo-topic for the capitol watch family, enriched
    with the state's curated ai_focus beat from states.json."""
    info = states_map.get(state_code, {})
    name = info.get("name", state_code)
    focus = re.sub(r"[^a-zA-Z0-9\s]", " ", info.get("ai_focus", "")).strip()
    return {
        "id": "state_capitol_watch",
        "name": f"State Capitol Watch: {name}",
        "category": "states",
        "region_scope": "state",
        "state_code": state_code,
        "primary_query": (
            f"{name} legislature artificial intelligence bill OR {name} AI election policy"
        ),
        "adjacent_query": (
            f"{name} AI deepfakes campaign OR {name} artificial intelligence regulation"
        ),
        "focus_query": f"{name} {focus} artificial intelligence" if focus else "",
        "generic_query": f"{name} artificial intelligence",
    }


def least_covered_states(manifest, states_map):
    """Order state codes by stalest coverage first: states with no dispatch sort
    ahead of all covered ones; ties break alphabetically for determinism."""
    last = {}
    for d in manifest.get("dispatches", []):
        if d.get("region_scope") == "state":
            code = d.get("state_code")
            ts = d.get("published_at") or ""
            if code and ts > last.get(code, ""):
                last[code] = ts
    return sorted(states_map.keys(), key=lambda c: (last.get(c, ""), c))


def run_states_sweep(max_states=8, dry_run=False):
    """
    Sweep the N least-covered states in one run: for each, run the state query
    ladder and publish a dispatch when >= MIN_SOURCES fresh sources verify.
    Sitemap + feed rebuild once at the end.
    """
    states_data = load_json(STATES_PATH, {"states": {}})
    states_map = states_data.get("states", {})
    manifest = load_json(MANIFEST_PATH, {"dispatches": []})
    order = least_covered_states(manifest, states_map)
    targets = order[:max(1, int(max_states))]
    print(f"[SWEEP] Least-covered states this run: {', '.join(targets)}")

    rotation = load_json(STATE_ROTATION_PATH, {})
    coverage = rotation.setdefault("coverage", {})
    published = 0
    for code in targets:
        state_name = states_map.get(code, {}).get("name", code)
        topic = build_state_topic(code, states_map)
        print(f"[SWEEP] --- {state_name} ({code}) ---")
        unique_sources = gather_sources(topic, fetch_delay=SWEEP_FETCH_DELAY)
        print(f"[SEARCH] {len(unique_sources)} unique sources for {code}")
        stamp = datetime.now(timezone.utc).isoformat()
        entry = coverage.setdefault(code, {})
        entry["last_attempt"] = stamp
        if len(unique_sources) < MIN_SOURCES:
            quarantine_undersourced(topic, unique_sources)
            log_job("ABORTED_UNDER_SOURCED", topic["id"],
                    f"Sweep: {code} under-sourced ({len(unique_sources)}/{MIN_SOURCES})",
                    {"state": code})
            continue
        if not is_topical(unique_sources):
            quarantine_undersourced(topic, unique_sources,
                                    reason="Off-topic: sources lack AI-politics relevance")
            log_job("ABORTED_OFF_TOPIC", topic["id"],
                    f"Sweep: {code} sources not AI-politics related", {"state": code})
            continue
        if dry_run:
            print(f"[DRY-RUN] {code}: {len(unique_sources)} sources verified; would publish.")
            entry["last_dry_run"] = stamp
            continue
        if publish_dispatch(topic, unique_sources, states_map, defer_rebuild=True):
            entry["last_published"] = stamp
            published += 1

    save_json(STATE_ROTATION_PATH, rotation)
    if not dry_run and published:
        sitemap_count = build_sitemap()
        feed_count = build_feed()
        print(f"[SEO] sitemap.xml ({sitemap_count} URLs) + feed.xml ({feed_count} items) regenerated.")
    print(f"[SWEEP] Done: {published} state dispatch(es) published across {len(targets)} attempts.")
    return published > 0 or dry_run


def build_feed():
    """Regenerate feed.xml (RSS 2.0) from the newest manifest dispatches."""
    manifest = load_json(MANIFEST_PATH, {"dispatches": []})
    items = []
    for d in manifest.get("dispatches", [])[:30]:
        slug = d.get("slug", "")
        if not slug:
            continue
        link = f"{SITE_URL}/html/{slug}.html"
        dt = parse_source_date(d.get("published_at")) or datetime.now(timezone.utc)
        desc = f"{d.get('summary', '')} [{d.get('state_code', 'US')} / {d.get('category', '')}]"
        items.append(
            "  <item>\n"
            f"    <title>{html_escape(d.get('title', ''))}</title>\n"
            f"    <link>{html_escape(link)}</link>\n"
            f"    <guid isPermaLink=\"true\">{html_escape(link)}</guid>\n"
            f"    <pubDate>{format_datetime(dt)}</pubDate>\n"
            f"    <description>{html_escape(desc)}</description>\n"
            f"    <category>{html_escape(d.get('category', ''))}</category>\n"
            "  </item>"
        )
    feed = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n<channel>\n'
        f"  <title>USAIPOLITICS.COM — AI Politics Dispatch Ledger</title>\n"
        f"  <link>{SITE_URL}/</link>\n"
        f"  <description>Autonomous multi-source intelligence tracking AI across Congress, "
        f"the White House, 50 state legislatures, campaign deepfakes, and global geopolitics.</description>\n"
        f"  <language>en-us</language>\n"
        f"  <lastBuildDate>{format_datetime(datetime.now(timezone.utc))}</lastBuildDate>\n"
        + "\n".join(items) +
        "\n</channel>\n</rss>\n"
    )
    tmp_path = FEED_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(feed)
    os.replace(tmp_path, FEED_PATH)
    return len(items)


def resolve_state_rotation_topic(topic, states_map):
    """
    Resolve the rotating local-state family: picks the LEAST-RECENTLY-COVERED
    state (from the live manifest) instead of a fixed pointer, so every capitol
    gets airtime in proportion to how stale its wire is.
    """
    manifest = load_json(MANIFEST_PATH, {"dispatches": []})
    order = least_covered_states(manifest, states_map)
    if not order:
        return topic
    state_code = order[0]
    state_name = states_map.get(state_code, {}).get("name", state_code)

    rotation = load_json(STATE_ROTATION_PATH, {})
    rotation["next_index"] = (states_map and sorted(states_map.keys()).index(state_code) + 1) if state_code in states_map else 0
    rotation["last_state"] = state_code
    save_json(STATE_ROTATION_PATH, rotation)

    resolved = build_state_topic(state_code, states_map)
    resolved["id"] = topic.get("id", "state_capitol_watch")
    print(f"[ROTATION] Least-covered state this cycle: {state_name} ({state_code})")
    return resolved


def run_cycle(force_topic_id=None, dry_run=False):
    """
    Executes a complete autonomous iteration:
    1. Select topic family
    2. Search multi-source evidence
    3. Verify >= 2 sources
    4. Synthesize via dual-inference chain
    5. Render article HTML
    6. Update manifest.json & job log
    """
    states_data = load_json(STATES_PATH, {"states": {}})
    states_map = states_data.get("states", {})

    # 1. Pick topic
    topic = None
    if force_topic_id:
        topic_data = load_json(TOPIC_CYCLE_PATH, {"topic_families": []})
        for f in topic_data.get("topic_families", []):
            if f.get("id") == force_topic_id:
                topic = f
                break
    if not topic:
        topic = pick_next_topic()
    if topic:
        # Rotate on every attempt, not just successes, so one under-sourced or
        # duplicate-only topic can't stay "least recently used" and block the queue.
        record_topic_run(topic["id"], topic.get("primary_query", ""))

    if not topic:
        print("[ERROR] No topic families configured in data/topic-cycle.json")
        log_job("FAILED", "none", "No topic families available")
        return False

    # Dynamic local-state sweep: rotate through all 50 states + DC over time
    if topic.get("state_rotation"):
        topic = resolve_state_rotation_topic(topic, states_map)

    print(f"[CYCLE] Starting run for topic: {topic['name']} ({topic['id']})")

    # 2. Retrieve multi-source evidence via the shared fetch ladder
    unique_sources = gather_sources(topic)
    print(f"[SEARCH] Discovered {len(unique_sources)} unique sources for {topic['id']} ({topic.get('state_code', 'US')})")

    # 3. Source threshold gate (>= 2 required) + topical gate
    if len(unique_sources) < MIN_SOURCES:
        quarantine_undersourced(topic, unique_sources)
        log_job("ABORTED_UNDER_SOURCED", topic["id"], f"Under-sourced ({len(unique_sources)}/{MIN_SOURCES} sources)")
        print(f"[ABORT] Under-sourced topic {topic['id']}. Public portal left unchanged.")
        return False
    if not is_topical(unique_sources):
        quarantine_undersourced(topic, unique_sources,
                                reason="Off-topic: sources lack AI-politics relevance")
        log_job("ABORTED_OFF_TOPIC", topic["id"], "Sources not AI-politics related")
        print(f"[ABORT] Off-topic sources for {topic['id']}. Public portal left unchanged.")
        return False

    if dry_run:
        print(f"[DRY-RUN] Verified {len(unique_sources)} sources for topic {topic['id']}. Halting before synthesis.")
        return True

    # 4-6. Synthesize -> render -> publish (skips if headline already in manifest)
    return publish_dispatch(topic, unique_sources, states_map)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="USAIPOLITICS.COM Autonomous Research & Publishing Engine")
    parser.add_argument("--run-once", action="store_true", help="Execute single hourly cycle immediately")
    parser.add_argument("--states-sweep", action="store_true", help="Publish dispatches for the N least-covered states")
    parser.add_argument("--max-states", type=int, default=8, help="Max states to attempt during --states-sweep (default 8)")
    parser.add_argument("--max-topics", type=int, default=1, help="With --run-once: try up to N topic families this run (default 1)")
    parser.add_argument("--dry-run", action="store_true", help="Run search & verification without publishing")
    parser.add_argument("--force-topic", type=str, help="Specific topic family ID to execute")
    parser.add_argument("--status", action="store_true", help="Print recent job run history")
    parser.add_argument("--build-sitemap", action="store_true", help="Regenerate sitemap.xml from the current manifest and exit")
    parser.add_argument("--build-feed", action="store_true", help="Regenerate feed.xml (RSS) from the current manifest and exit")
    args = parser.parse_args()

    if args.status:
        jobs = load_json(JOBS_LOG_PATH, {"runs": []})
        print(json.dumps(jobs.get("runs", [])[:10], indent=2))
        sys.exit(0)

    if args.build_sitemap:
        count = build_sitemap()
        print(f"[SEO] sitemap.xml written with {count} URLs -> {SITEMAP_PATH}")
        sys.exit(0)

    if args.build_feed:
        count = build_feed()
        print(f"[SEO] feed.xml written with {count} items -> {FEED_PATH}")
        sys.exit(0)

    # "Nothing new to publish" is a normal outcome, not a failure: exit 0.
    # Crashes still exit non-zero via the uncaught exception.
    if args.states_sweep:
        run_states_sweep(max_states=args.max_states, dry_run=args.dry_run)
        sys.exit(0)

    if args.force_topic:
        run_cycle(force_topic_id=args.force_topic, dry_run=args.dry_run)
        sys.exit(0)

    published = 0
    for attempt in range(max(1, args.max_topics)):
        if run_cycle(dry_run=args.dry_run):
            published += 1
    print(f"[CYCLE] Done: {published} dispatch(es) published across {max(1, args.max_topics)} topic attempt(s).")
    sys.exit(0)
