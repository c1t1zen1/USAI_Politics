#!/usr/bin/env python3
"""Regression tests for the engine's hard recency gate (no network required):
parse_source_date, unwrap_bing_redirect, enforce_recency. Run: python test_recency_gate.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "cronjob"))
import usaipolitics_engine as e

# --- parse_source_date ---
d = e.parse_source_date("Tue, 22 Oct 2002 12:00:00 GMT")
assert d is not None and d.year == 2002, d
assert e.parse_source_date("2026-10-12T02:00:00Z") is not None
assert e.parse_source_date("2026-10-12T02:00:00+00:00") is not None
assert e.parse_source_date("hello world") is None
assert e.parse_source_date("") is None
assert e.parse_source_date(None) is None

# --- unwrap_bing_redirect: real apiclick URL observed in the live manifest ---
wrapped = {
    "title": "FTC, DOJ reverse merger review plans",
    "url": "http://www.bing.com/news/apiclick.aspx?ref=FexRss&aid=&tid=6acc3f22e14a45d89f3d7bca3f9df4a3&url=https%3a%2f%2fwww.cnet.com%2ftech%2fservices-and-software%2fftc-doj-reverse-merger-review-plans%2f&c=17000254772100792584&mkt=en-us",
    "publisher": "News Wire",
    "snippet": "",
    "published_at": "",
}
un = e.unwrap_bing_redirect(wrapped)
assert un["url"] == "https://www.cnet.com/tech/services-and-software/ftc-doj-reverse-merger-review-plans/", un["url"]
assert un["publisher"] == "cnet.com", un["publisher"]
plain = {"title": "t", "url": "https://example.com/a", "publisher": "Example", "snippet": "", "published_at": ""}
assert e.unwrap_bing_redirect(plain) is plain
no_target = e.unwrap_bing_redirect({"url": "https://www.bing.com/news/x", "publisher": "News Wire"})
assert no_target["url"].startswith("https://www.bing.com")

# --- enforce_recency ---
now = e.datetime.now(e.timezone.utc)
stale = {"title": "stale 2002", "url": "https://a.example/x", "publisher": "A", "snippet": "", "published_at": "Tue, 22 Oct 2002 12:00:00 GMT"}
fresh2 = {"title": "fresh 2h", "url": "https://b.example/y", "publisher": "B", "snippet": "", "published_at": (now - e.timedelta(hours=2)).strftime("%a, %d %b %Y %H:%M:%S GMT")}
fresh6d = {"title": "fresh 6d", "url": "https://c.example/z", "publisher": "C", "snippet": "", "published_at": (now - e.timedelta(days=6)).isoformat()}
undated = {"title": "undated", "url": "https://d.example/w", "publisher": "D", "snippet": "", "published_at": ""}
future = {"title": "future", "url": "https://f.example/v", "publisher": "F", "snippet": "", "published_at": (now + e.timedelta(days=30)).isoformat()}
out = e.enforce_recency([stale, fresh6d, fresh2, undated, future])
titles = [s["title"] for s in out]
assert titles == ["fresh 2h", "fresh 6d", "undated", "future"], titles

# --- retired midterm-cycle coverage is dropped regardless of freshness ---
retired = [
    {"title": "What the Blue Wave Means for AI Policy", "url": "https://r.example/1", "publisher": "R", "snippet": "", "published_at": now.isoformat()},
    {"title": "Final 2026 midterm election results", "url": "https://r.example/2", "publisher": "R", "snippet": "", "published_at": now.isoformat()},
    {"title": "AI ads flooded the Pennsylvania Senate race", "url": "https://r.example/3", "publisher": "R", "snippet": "", "published_at": now.isoformat()},
]
keep = {"title": "Texas lawmakers file election deepfake bill", "url": "https://k.example/1", "publisher": "K", "snippet": "", "published_at": now.isoformat()}
out = e.enforce_recency(retired + [keep])
assert [s["title"] for s in out] == [keep["title"]], out

print("ALL RECENCY GATE TESTS PASSED")
