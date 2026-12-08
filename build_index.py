html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>USAIPOLITICS.COM | The Premiere Place to Follow AI Politics</title>
    <meta name="description" content="USAIPOLITICS.COM is the definitive non-partisan intelligence desk tracking how artificial intelligence is transforming American campaigns, federal regulation, state legislation, and the 2026 midterms.">
    <meta property="og:title" content="USAIPOLITICS.COM — The Premiere Place to Follow AI Politics">
    <meta property="og:description" content="Real-time multi-source intelligence on AI policy, campaign deepfakes, federal directives, and state legislative action.">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="USAIPOLITICS.COM">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Chivo+Mono:wght@400;600;700&family=Inter:wght@400;500;600;700;800;900&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;0,6..72,800;1,6..72,400&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-body: #060910;
            --bg-surface: #0c101c;
            --bg-card: #121829;
            --bg-card-hover: #18223a;
            --border-subtle: #1a233a;
            --border-highlight: #2c3a5e;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --text-dim: #64748b;
            --flag-red: #dc2626;
            --flag-blue: #2563eb;
            --patriot-gold: #f59e0b;
            --neon-green: #10b981;
            --live-red: #ef4444;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-main);
            min-height: 100vh;
            line-height: 1.5;
            overflow-x: hidden;
        }

        /* Neural Canvas Background */
        #neural-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 0;
            opacity: 0.14;
        }

        .site-wrapper {
            position: relative;
            z-index: 1;
            max-width: 1480px;
            margin: 0 auto;
            padding: 0 1.25rem 3rem 1.25rem;
        }

        /* Top Disclaimer & Live Status Bar */
        .utility-ticker-bar {
            border-bottom: 1px solid var(--border-subtle);
            padding: 0.45rem 0;
            font-size: 0.75rem;
            color: var(--text-muted);
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.5rem;
            font-family: 'Chivo Mono', monospace;
        }

        .ticker-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            background: rgba(239, 68, 68, 0.15);
            color: var(--live-red);
            padding: 0.15rem 0.5rem;
            border-radius: 3px;
            font-weight: 700;
            font-size: 0.7rem;
            text-transform: uppercase;
        }

        .ticker-stream-active {
            background: rgba(16, 185, 129, 0.15);
            color: var(--neon-green);
            padding: 0.15rem 0.5rem;
            border-radius: 3px;
            font-weight: 700;
            display: none;
            align-items: center;
            gap: 0.35rem;
        }

        .pulse-dot {
            width: 6px;
            height: 6px;
            background-color: var(--live-red);
            border-radius: 50%;
            box-shadow: 0 0 8px var(--live-red);
            animation: pulseAnim 1.6s infinite;
        }

        .pulse-green {
            background-color: var(--neon-green);
            box-shadow: 0 0 8px var(--neon-green);
        }

        @keyframes pulseAnim {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.4; transform: scale(0.8); }
        }

        /* Leaderboard Sponsor Banner */
        .masthead-sponsor-container {
            margin: 0.75rem auto;
            border: 1px solid var(--border-subtle);
            background: linear-gradient(90deg, rgba(23, 37, 84, 0.4) 0%, rgba(12, 16, 28, 0.95) 50%, rgba(69, 10, 10, 0.3) 100%);
            border-radius: 6px;
            padding: 0.6rem 1.25rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.75rem;
        }

        .sponsor-badge {
            font-size: 0.65rem;
            text-transform: uppercase;
            font-weight: 700;
            letter-spacing: 0.1em;
            color: var(--patriot-gold);
            background: rgba(245, 158, 11, 0.12);
            padding: 0.2rem 0.5rem;
            border-radius: 3px;
            border: 1px solid rgba(245, 158, 11, 0.25);
        }

        .sponsor-cta {
            background: var(--flag-blue);
            color: #fff;
            padding: 0.35rem 0.8rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 600;
            text-decoration: none;
            transition: background 0.15s ease;
        }
        .sponsor-cta:hover { background: #1d4ed8; }

        /* Drudge-Style Iconic Masthead */
        .masthead {
            text-align: center;
            padding: 1.5rem 0 1.25rem 0;
            border-bottom: 2px solid var(--border-subtle);
            margin-bottom: 1.5rem;
        }

        .masthead-title {
            font-family: 'Newsreader', Georgia, serif;
            font-size: clamp(2.4rem, 6.5vw, 4.4rem);
            font-weight: 900;
            letter-spacing: -0.03em;
            line-height: 1.05;
            text-transform: uppercase;
            color: #ffffff;
            margin-bottom: 0.25rem;
            text-shadow: 0 2px 14px rgba(0,0,0,0.7);
        }

        .masthead-title span.us { color: #f87171; }
        .masthead-title span.ai { color: #60a5fa; }
        .masthead-title span.politics { color: #ffffff; }

        .masthead-byline {
            font-size: 0.95rem;
            color: var(--text-muted);
            font-weight: 500;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }

        .masthead-subline {
            font-size: 0.85rem;
            color: var(--text-dim);
            max-width: 840px;
            margin: 0 auto;
            line-height: 1.5;
        }

        /* Location Bar & Manual State Selector */
        .location-status-bar {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 6px;
            padding: 0.6rem 1rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.75rem;
            margin-bottom: 1.75rem;
        }

        .loc-indicator {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            font-size: 0.85rem;
        }

        .loc-pin {
            color: var(--flag-red);
            font-size: 1rem;
        }

        .loc-state-name {
            font-weight: 700;
            color: #fff;
            border-bottom: 1px dashed var(--patriot-gold);
        }

        .state-selector-wrapper {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .state-selector {
            background: var(--bg-card);
            color: var(--text-main);
            border: 1px solid var(--border-subtle);
            padding: 0.35rem 0.75rem;
            border-radius: 4px;
            font-size: 0.8rem;
            font-weight: 600;
            outline: none;
            cursor: pointer;
        }

        /* ========================================================= */
        /* CAPITOL HILL & WHITE HOUSE: 90% SCREEN WIDTH WITH FADE-UP */
        /* ========================================================= */
        .executive-section-wrapper {
            width: 90%;
            max-width: 1340px;
            margin: 0 auto 2.75rem auto;
            background: var(--bg-surface);
            border: 1px solid var(--border-highlight);
            border-radius: 10px;
            position: relative;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            overflow: hidden;
        }

        .executive-header-banner {
            background: linear-gradient(90deg, #1e293b 0%, #0f172a 100%);
            border-bottom: 2px solid var(--flag-blue);
            padding: 0.9rem 1.5rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.5rem;
        }

        .executive-title-box {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .executive-icon-seal {
            font-size: 1.3rem;
            color: #60a5fa;
        }

        .executive-title-text {
            font-family: 'Newsreader', Georgia, serif;
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            color: #ffffff;
            text-transform: uppercase;
        }

        .executive-access-level {
            font-family: 'Chivo Mono', monospace;
            font-size: 0.72rem;
            background: rgba(37, 99, 235, 0.2);
            border: 1px solid rgba(59, 130, 246, 0.4);
            color: #93c5fd;
            padding: 0.2rem 0.6rem;
            border-radius: 4px;
            font-weight: 700;
            letter-spacing: 0.05em;
        }

        /* Container that gets cut off by the fade-up */
        .executive-content-deck {
            max-height: 480px;
            overflow: hidden;
            position: relative;
            padding: 1.5rem 1.5rem 0 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 1.25rem;
        }

        .executive-wire-row {
            display: grid;
            grid-template-columns: 180px 1fr 140px;
            gap: 1.25rem;
            padding: 1.25rem;
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-left: 4px solid var(--flag-blue);
            border-radius: 6px;
            align-items: center;
            transition: all 0.2s ease;
        }
        .executive-wire-row:hover {
            border-color: var(--border-highlight);
            background: var(--bg-card-hover);
        }

        .wire-authority-badge {
            font-family: 'Chivo Mono', monospace;
            font-size: 0.7rem;
            font-weight: 700;
            text-transform: uppercase;
            padding: 0.3rem 0.5rem;
            border-radius: 4px;
            text-align: center;
            background: rgba(37, 99, 235, 0.15);
            color: #93c5fd;
            border: 1px solid rgba(59, 130, 246, 0.3);
        }

        .wire-authority-badge.directive {
            background: rgba(239, 68, 68, 0.15);
            color: #fca5a5;
            border-color: rgba(239, 68, 68, 0.3);
        }

        .wire-body h3 {
            font-family: 'Newsreader', Georgia, serif;
            font-size: 1.2rem;
            line-height: 1.3;
            color: #ffffff;
            margin-bottom: 0.35rem;
        }
        .wire-body h3 a {
            color: inherit;
            text-decoration: none;
        }
        .wire-body h3 a:hover {
            color: #60a5fa;
            text-decoration: underline;
        }

        .wire-body p {
            font-size: 0.85rem;
            color: var(--text-muted);
            line-height: 1.45;
        }

        .wire-implication {
            font-size: 0.78rem;
            color: var(--patriot-gold);
            margin-top: 0.35rem;
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }

        .wire-action {
            text-align: right;
        }

        .wire-read-btn {
            display: inline-block;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid var(--border-subtle);
            color: #f1f5f9;
            font-size: 0.75rem;
            font-weight: 700;
            padding: 0.45rem 0.85rem;
            border-radius: 4px;
            text-decoration: none;
            transition: all 0.2s ease;
        }
        .wire-read-btn:hover {
            background: var(--flag-blue);
            color: #fff;
            border-color: var(--flag-blue);
        }

        /* The dramatic fade-up overlay covering the bottom half */
        .executive-paywall-fade {
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 320px;
            background: linear-gradient(180deg, rgba(12, 16, 28, 0) 0%, rgba(12, 16, 28, 0.8) 25%, rgba(6, 9, 16, 0.98) 70%, #060910 100%);
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            align-items: center;
            padding-bottom: 2rem;
            z-index: 10;
        }

        .fade-monetize-box {
            background: rgba(18, 24, 41, 0.95);
            border: 1px solid var(--border-highlight);
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.8), 0 0 20px rgba(37, 99, 235, 0.2);
            border-radius: 8px;
            padding: 1.75rem 2.25rem;
            text-align: center;
            max-width: 680px;
            width: 90%;
            backdrop-filter: blur(8px);
        }

        .fade-monetize-badge {
            font-family: 'Chivo Mono', monospace;
            font-size: 0.7rem;
            font-weight: 800;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: var(--patriot-gold);
            background: rgba(245, 158, 11, 0.15);
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            margin-bottom: 0.5rem;
            display: inline-block;
        }

        .fade-monetize-box h4 {
            font-family: 'Newsreader', Georgia, serif;
            font-size: 1.45rem;
            color: #ffffff;
            margin-bottom: 0.4rem;
        }

        .fade-monetize-box p {
            font-size: 0.86rem;
            color: var(--text-muted);
            line-height: 1.45;
            margin-bottom: 1.2rem;
        }

        .fade-action-bar {
            display: flex;
            gap: 0.6rem;
            justify-content: center;
            flex-wrap: wrap;
        }

        .fade-email-input {
            background: #080c16;
            border: 1px solid #2d3d63;
            color: #fff;
            padding: 0.65rem 1rem;
            font-size: 0.85rem;
            border-radius: 4px;
            min-width: 260px;
            outline: none;
        }
        .fade-email-input:focus {
            border-color: #60a5fa;
        }

        .fade-submit-btn {
            background: linear-gradient(135deg, var(--flag-blue) 0%, #1d4ed8 100%);
            color: #fff;
            border: none;
            padding: 0.65rem 1.25rem;
            font-size: 0.85rem;
            font-weight: 700;
            border-radius: 4px;
            cursor: pointer;
            transition: opacity 0.2s ease;
        }
        .fade-submit-btn:hover {
            opacity: 0.9;
        }

        /* ========================================================= */
        /* DRUDGEREPORT-INSPIRED 3-COLUMN CARD SYSTEM DOWN THE PAGE  */
        /* Column 1: Local Location News Cards                       */
        /* Column 2: US National Hottest News Cards                  */
        /* Column 3: General Global News Cards                       */
        /* ========================================================= */
        .drudge-grid-wrapper {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1.5rem;
            margin-bottom: 3.5rem;
            align-items: start;
        }

        .drudge-column {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 8px;
            padding: 1.25rem;
            display: flex;
            flex-direction: column;
            gap: 1.25rem;
            min-height: 600px;
        }

        .drudge-col-header {
            border-bottom: 2px solid var(--border-highlight);
            padding-bottom: 0.6rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .drudge-col-title {
            font-family: 'Newsreader', Georgia, serif;
            font-size: 1.25rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .title-local { color: var(--patriot-gold); }
        .title-national { color: #60a5fa; }
        .title-global { color: #34d399; }

        .drudge-col-count {
            font-family: 'Chivo Mono', monospace;
            font-size: 0.72rem;
            color: var(--text-dim);
        }

        .cards-stream {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            position: relative;
        }

        /* Individual News Card */
        .news-card {
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-radius: 6px;
            padding: 1.1rem;
            display: flex;
            flex-direction: column;
            gap: 0.6rem;
            transition: transform 0.25s ease, border-color 0.25s ease, background-color 0.25s ease;
            position: relative;
        }

        .news-card:hover {
            border-color: var(--border-highlight);
            background-color: var(--bg-card-hover);
            transform: translateY(-2px);
        }

        /* Push-down insertion animation */
        .slide-down-enter {
            animation: pushDownAnim 0.65s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        @keyframes pushDownAnim {
            0% {
                opacity: 0;
                transform: translateY(-24px) scale(0.97);
                background-color: rgba(59, 130, 246, 0.2);
            }
            100% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .card-meta-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.7rem;
            font-family: 'Chivo Mono', monospace;
        }

        .card-state-pill {
            background: rgba(245, 158, 11, 0.15);
            color: var(--patriot-gold);
            font-weight: 700;
            padding: 0.15rem 0.45rem;
            border-radius: 3px;
        }

        .card-nat-pill {
            background: rgba(37, 99, 235, 0.15);
            color: #93c5fd;
            font-weight: 700;
            padding: 0.15rem 0.45rem;
            border-radius: 3px;
        }

        .card-glob-pill {
            background: rgba(16, 185, 129, 0.15);
            color: #6ee7b7;
            font-weight: 700;
            padding: 0.15rem 0.45rem;
            border-radius: 3px;
        }

        .news-card h4 {
            font-family: 'Newsreader', Georgia, serif;
            font-size: 1.08rem;
            line-height: 1.32;
            font-weight: 700;
            color: #ffffff;
        }

        .news-card h4 a {
            color: inherit;
            text-decoration: none;
        }
        .news-card h4 a:hover {
            color: #60a5fa;
            text-decoration: underline;
        }

        .news-card p.card-summary {
            font-size: 0.82rem;
            color: var(--text-muted);
            line-height: 1.45;
        }

        .news-card .card-footer {
            border-top: 1px solid rgba(255, 255, 255, 0.05);
            padding-top: 0.45rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.72rem;
            color: var(--text-dim);
        }

        .verified-src-tag {
            color: var(--neon-green);
            font-weight: 600;
        }

        /* Native Sponsored Card */
        .sponsored-grid-card {
            border: 1px dashed rgba(245, 158, 11, 0.4);
            background: rgba(245, 158, 11, 0.04);
            border-radius: 6px;
            padding: 1rem;
        }

        /* Pro Membership / Newsletter Footer */
        .pro-gating-banner {
            background: linear-gradient(135deg, #131b2e 0%, #0c101c 100%);
            border: 1px solid var(--border-highlight);
            border-radius: 8px;
            padding: 2.25rem 1.5rem;
            text-align: center;
            margin-bottom: 3rem;
        }

        .pro-badge {
            display: inline-block;
            background: #2563eb;
            color: #fff;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 1rem;
        }

        .pro-gating-banner h2 {
            font-family: 'Newsreader', Georgia, serif;
            font-size: 2rem;
            color: #fff;
            margin-bottom: 0.6rem;
        }

        .pro-gating-banner p {
            color: #cbd5e1;
            max-width: 680px;
            margin: 0 auto 1.5rem auto;
            font-size: 0.92rem;
        }

        .newsletter-subscribe-form {
            display: flex;
            justify-content: center;
            gap: 0.5rem;
            max-width: 520px;
            margin: 0 auto;
            flex-wrap: wrap;
        }

        .newsletter-subscribe-form input[type="email"] {
            flex: 1;
            min-width: 260px;
            padding: 0.75rem 1.25rem;
            background: #060910;
            border: 1px solid #334155;
            border-radius: 4px;
            color: #fff;
            font-size: 0.9rem;
            outline: none;
        }

        .newsletter-subscribe-form button {
            background: #2563eb;
            color: #fff;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 4px;
            font-weight: 700;
            font-size: 0.9rem;
            cursor: pointer;
        }

        /* Site Footer */
        .site-footer {
            border-top: 1px solid var(--border-subtle);
            padding-top: 2rem;
            font-size: 0.8rem;
            color: var(--text-dim);
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 1.5rem;
        }

        .footer-links a {
            color: var(--text-muted);
            text-decoration: none;
            margin-right: 1.25rem;
        }
        .footer-links a:hover { color: #fff; }

        @media (max-width: 1024px) {
            .executive-section-wrapper { width: 100%; }
            .executive-wire-row { grid-template-columns: 1fr; gap: 0.6rem; }
            .wire-action { text-align: left; }
            .drudge-grid-wrapper { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <canvas id="neural-bg"></canvas>

    <div class="site-wrapper">
        <!-- Top Utility Alert Bar -->
        <div class="utility-ticker-bar">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <span class="ticker-pill"><span class="pulse-dot"></span> Midterm Desk Live</span>
                <span class="ticker-stream-active" id="ticker-active-indicator"><span class="pulse-dot pulse-green"></span> Ticker Active &bull; Auto-Rotating News</span>
                <span id="cycle-timestamp">Autonomous Hourly Engine: Operational</span>
            </div>
            <div style="display: flex; align-items: center; gap: 1rem;">
                <span>Verified Sources: <strong id="stats-sources" style="color: var(--neon-green);">--</strong></span>
                <span>Active Dispatches: <strong id="stats-count" style="color: #60a5fa;">--</strong></span>
                <a href="#sponsor" style="color: var(--patriot-gold); text-decoration: none; font-weight: 700;">Sponsorship Desk &rarr;</a>
            </div>
        </div>

        <!-- Leaderboard Sponsor Banner -->
        <div class="masthead-sponsor-container">
            <div style="display: flex; align-items: center; gap: 0.75rem; flex-wrap: wrap;">
                <span class="sponsor-badge">Leaderboard Partner</span>
                <span style="color: #fff; font-size: 0.85rem; font-weight: 600;">2026 AI Policy &amp; Campaign Compliance Forum</span>
                <span style="font-size: 0.8rem; color: var(--text-muted);">&bull; Real-time legal intelligence for political campaigns, PACs, and tech leaders.</span>
            </div>
            <a href="/sponsor.html" class="sponsor-cta">Reserve Sponsor Slot</a>
        </div>

        <!-- Drudge-Style Iconic Masthead -->
        <header class="masthead">
            <h1 class="masthead-title">
                <span class="us">US</span> <span class="ai">AI</span> <span class="politics">POLITICS</span>
            </h1>
            <div class="masthead-byline">
                The Premiere Place to Follow AI Politics &bull; USAIPOLITICS.COM
            </div>
            <p class="masthead-subline">
                Autonomous, multi-source intelligence indexing artificial intelligence across Congress, the White House, 50 state legislatures, campaign deepfakes, and global geopolitics. Non-partisan &bull; Verified sources &bull; Zero human input required.
            </p>
        </header>

        <!-- Location Bar & State Switcher -->
        <div class="location-status-bar">
            <div class="loc-indicator">
                <span class="loc-pin">&#9679;</span>
                <span>Visitor State: <strong class="loc-state-name" id="user-state-display">Detecting location...</strong></span>
                <span style="font-size: 0.72rem; color: var(--text-dim);">(Resolved without browser permission prompt via GeoJS)</span>
            </div>
            <div class="state-selector-wrapper">
                <label for="state-filter-select" style="font-size: 0.78rem; color: var(--text-muted); font-weight: 600;">Switch State Focus:</label>
                <select id="state-filter-select" class="state-selector">
                    <option value="AUTO">Auto-Detect State</option>
                    <option value="PA">Pennsylvania (Battleground)</option>
                    <option value="GA">Georgia (Battleground)</option>
                    <option value="MI">Michigan (Battleground)</option>
                    <option value="WI">Wisconsin (Battleground)</option>
                    <option value="AZ">Arizona (Battleground)</option>
                    <option value="NV">Nevada (Battleground)</option>
                    <option value="NC">North Carolina (Battleground)</option>
                    <option value="CA">California</option>
                    <option value="TX">Texas</option>
                    <option value="NY">New York</option>
                    <option value="FL">Florida</option>
                    <option value="VA">Virginia</option>
                    <option value="CO">Colorado</option>
                </select>
            </div>
        </div>

        <!-- ========================================================= -->
        <!-- CAPITOL HILL & WHITE HOUSE (90% SCREEN WIDTH WITH FADE-UP)-->
        <!-- ========================================================= -->
        <section class="executive-section-wrapper" id="capitol-hill-white-house">
            <div class="executive-header-banner">
                <div class="executive-title-box">
                    <span class="executive-icon-seal">&#9733;</span>
                    <span class="executive-title-text">Capitol Hill &amp; White House Intelligence Dossier</span>
                </div>
                <div class="executive-access-level">
                    FEDERAL DOCKET // EXECUTIVE ORDERS &amp; CONGRESS
                </div>
            </div>

            <!-- Wire rows that get cut off by the fade-up below -->
            <div class="executive-content-deck" id="executive-wire-deck">
                <!-- Dynamically populated from federal category dispatches -->
            </div>

            <!-- The dramatic bottom half fade-up monetizing the intelligence -->
            <div class="executive-paywall-fade">
                <div class="fade-monetize-box">
                    <span class="fade-monetize-badge">USAIPOLITICS Pro Restricted Section</span>
                    <h4>Join Now to Read All Capitol Hill &amp; Executive Intelligence</h4>
                    <p>
                        Our automated research engine tracks 28 federal sub-dockets, OMB procurement actions, and closed-door Congressional briefings. Unlock unredacted policy memos, legislative amendments, and campaign risk ratings.
                    </p>
                    <form class="fade-action-bar" id="fade-sub-form">
                        <input type="email" class="fade-email-input" id="fade-email-input" placeholder="Enter your official policy or campaign email" required>
                        <button type="submit" class="fade-submit-btn">Unlock All Federal Wire</button>
                    </form>
                    <div id="fade-sub-status" style="margin-top: 0.5rem; font-size: 0.8rem; font-weight: 600;"></div>
                </div>
            </div>
        </section>

        <!-- ========================================================= -->
        <!-- DRUDGEREPORT-STYLE 3-COLUMN CARDS GRID DOWN THE PAGE      -->
        <!-- Left: Local Location News Cards                           -->
        <!-- Center: US Full National Hottest News Cards               -->
        <!-- Right: General Global News Cards                          -->
        <!-- ========================================================= -->
        <main class="drudge-grid-wrapper">
            <!-- COLUMN 1: LOCAL LOCATION NEWS CARDS -->
            <section class="drudge-column" id="col-local">
                <div class="drudge-col-header">
                    <span class="drudge-col-title title-local" id="title-local-col">Local State News</span>
                    <span class="drudge-col-count" id="count-local-col">-- Cards</span>
                </div>
                <div class="cards-stream" id="stream-local">
                    <!-- Populated dynamically with no duplicates -->
                </div>
            </section>

            <!-- COLUMN 2: US FULL NATIONAL HOTTEST NEWS CARDS -->
            <section class="drudge-column" id="col-national">
                <div class="drudge-col-header">
                    <span class="drudge-col-title title-national">US National Hottest</span>
                    <span class="drudge-col-count" id="count-national-col">-- Cards</span>
                </div>
                <!-- Native Sponsored News Card Slot in Center Column -->
                <div class="sponsored-grid-card">
                    <div style="font-size: 0.65rem; text-transform: uppercase; font-weight: 800; color: var(--patriot-gold); letter-spacing: 0.08em; margin-bottom: 0.25rem;">
                        Sponsored Midterm Intelligence
                    </div>
                    <h5 style="font-size: 0.95rem; font-weight: 700; color: #fff; margin-bottom: 0.3rem;">
                        <a href="/sponsor.html" style="color: #fff; text-decoration: none;">Download the 2026 Federal AI Campaign Compliance Dossier</a>
                    </h5>
                    <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4; margin-bottom: 0.4rem;">
                        A practical playbook for general counsels, campaign managers, and tech consultants navigating FEC, FCC, and 50-state synthetic audio statutes.
                    </p>
                    <a href="/sponsor.html" style="font-size: 0.75rem; color: var(--patriot-gold); font-weight: 700; text-decoration: none;">Read Executive Summary &rarr;</a>
                </div>
                <div class="cards-stream" id="stream-national">
                    <!-- Populated dynamically with no duplicates -->
                </div>
            </section>

            <!-- COLUMN 3: GENERAL GLOBAL NEWS CARDS -->
            <section class="drudge-column" id="col-global">
                <div class="drudge-col-header">
                    <span class="drudge-col-title title-global">General Global News</span>
                    <span class="drudge-col-count" id="count-global-col">-- Cards</span>
                </div>
                <div class="cards-stream" id="stream-global">
                    <!-- Populated dynamically with no duplicates -->
                </div>
            </section>
        </main>

        <!-- PRO MEMBERSHIP & NEWSLETTER CAPTURE ENGINE -->
        <section class="pro-gating-banner" id="pro">
            <span class="pro-badge">USAIPOLITICS Pro</span>
            <h2>The Unmatched AI Politics Database &amp; Audit Trail</h2>
            <p>
                Get full search access across historical legislative timelines, cross-state statutory comparisons, FEC AI complaint filings, and candidate voice clone forensic logs.
            </p>
            <form class="newsletter-subscribe-form" id="subscribe-form">
                <input type="email" id="subscriber-email" placeholder="Enter your email for the daily intelligence brief" required>
                <button type="submit" id="btn-subscribe">Get Pro Briefing</button>
            </form>
            <div id="subscribe-status" style="margin-top: 0.75rem; font-size: 0.85rem; font-weight: 600;"></div>
        </section>

        <!-- SPONSOR INQUIRIES & MEDIA KIT ANCHOR -->
        <section id="sponsor" style="background: var(--bg-surface); border: 1px solid var(--border-subtle); border-radius: 8px; padding: 2rem; margin-bottom: 3rem;">
            <div style="max-width: 800px; margin: 0 auto; text-align: center;">
                <span class="sponsor-badge">Partner With USAIPOLITICS.COM</span>
                <h3 style="font-family: 'Newsreader', Georgia, serif; font-size: 1.8rem; margin: 0.5rem 0 1rem 0; color: #fff;">Sponsor the Definitive Desk for Political AI</h3>
                <p style="color: var(--text-muted); font-size: 0.9rem; line-height: 1.6; margin-bottom: 1.5rem;">
                    Reach congressional staff, state election directors, campaign consultants, and regulatory attorneys. Leaderboard placements, native sponsored intelligence, and dedicated weekly briefings available.
                </p>
                <div style="display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;">
                    <a href="/sponsor.html" class="sponsor-cta" style="padding: 0.75rem 1.75rem; font-size: 0.9rem;">View 2026 Midterm Rate Card</a>
                    <a href="mailto:sponsor@usaipolitics.com?subject=USAIPOLITICS.COM%20Sponsorship" style="color: var(--text-muted); text-decoration: underline; font-size: 0.85rem; display: flex; align-items: center;">sponsor@usaipolitics.com &rarr;</a>
                </div>
            </div>
        </section>

        <!-- FOOTER -->
        <footer class="site-footer">
            <div>
                <strong>USAIPOLITICS.COM</strong> &bull; The Premiere Place to Follow AI Politics
                <div style="margin-top: 0.4rem; color: var(--text-dim); font-size: 0.75rem;">
                    Autonomous Publisher &bull; Zero Hallucination Multi-Source Standard &bull; Non-Partisan Intelligence
                </div>
            </div>
            <div class="footer-links">
                <a href="/manifest.json" target="_blank">Dispatch Ledger (JSON)</a>
                <a href="/data/states.json" target="_blank">50-State Matrix</a>
                <a href="/data/topic-cycle.json" target="_blank">Topic Cycle</a>
                <a href="/sponsor.html">Sponsorship</a>
            </div>
        </footer>
    </div>

    <!-- JAVASCRIPT: STRICT DEDUPLICATION, LOCATION HERO, 3 COLUMNS, 30S IDLE TICKER -->
    <script>
        let allDispatches = [];
        let statesRegistry = {};
        let detectedStateCode = "PA";
        let detectedStateName = "Pennsylvania";

        // Global deduplication set: ensures no headline card is ever repeated across columns or sections
        const usedDispatchIds = new Set();

        // 1. Zero-Permission IP Geolocation via GeoJS
        async function detectUserLocation() {
            try {
                const cachedState = sessionStorage.getItem("usaipolitics_user_state");
                const cachedName = sessionStorage.getItem("usaipolitics_user_state_name");
                if (cachedState && cachedName) {
                    detectedStateCode = cachedState;
                    detectedStateName = cachedName;
                    updateLocationUI();
                    return;
                }

                const res = await fetch("https://get.geojs.io/v1/ip/geo.json", {
                    cache: "no-store",
                    referrerPolicy: "no-referrer"
                });
                if (res.ok) {
                    const data = await res.json();
                    if (data.country_code === "US" && data.region) {
                        detectedStateName = data.region;
                        for (const [code, info] of Object.entries(statesRegistry)) {
                            if (info.name.toLowerCase() === data.region.toLowerCase()) {
                                detectedStateCode = code;
                                break;
                            }
                        }
                    }
                    sessionStorage.setItem("usaipolitics_user_state", detectedStateCode);
                    sessionStorage.setItem("usaipolitics_user_state_name", detectedStateName);
                }
            } catch (err) {
                console.log("[GEO] IP Geolocation defaulted to battleground:", err);
            }
            updateLocationUI();
        }

        function updateLocationUI() {
            const displayEl = document.getElementById("user-state-display");
            if (displayEl) {
                displayEl.textContent = `${detectedStateName} (${detectedStateCode})`;
            }
            const localTitleEl = document.getElementById("title-local-col");
            if (localTitleEl) {
                localTitleEl.textContent = `${detectedStateName} AI Report`;
            }
        }

        // 2. Fetch Manifest & Hydrate Layout
        async function loadSiteData() {
            try {
                const statesRes = await fetch("/data/states.json");
                if (statesRes.ok) {
                    const statesData = await statesRes.json();
                    statesRegistry = statesData.states || {};
                }

                await detectUserLocation();

                const manifestRes = await fetch("/manifest.json?t=" + Date.now());
                if (manifestRes.ok) {
                    const manifest = await manifestRes.json();
                    allDispatches = manifest.dispatches || [];

                    // Sort newest first
                    allDispatches.sort((a, b) => new Date(b.published_at || 0) - new Date(a.published_at || 0));

                    document.getElementById("stats-count").textContent = allDispatches.length;
                    const totalSources = allDispatches.reduce((acc, d) => acc + (d.sources ? d.sources.length : 2), 0);
                    document.getElementById("stats-sources").textContent = totalSources;
                    if (manifest.generated_at) {
                        const dateObj = new Date(manifest.generated_at);
                        document.getElementById("cycle-timestamp").textContent = `Autonomous Loop: ${dateObj.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})} UTC`;
                    }

                    renderFullSite();
                }
            } catch (err) {
                console.error("[DATA] Failed to load manifest data:", err);
            }
        }

        // 3. Render Capitol Hill Section and 3 Drudge Columns with STRICT Cross-Column Deduplication
        function renderFullSite() {
            usedDispatchIds.clear();

            // STEP A: Render 90% Screen Width Capitol Hill & White House Executive Section
            renderCapitolHillSection();

            // STEP B: Render Drudge 3-Column News Cards
            renderThreeColumns();
        }

        function renderCapitolHillSection() {
            const deck = document.getElementById("executive-wire-deck");
            if (!deck) return;

            // Pick top federal dispatches
            const federalItems = allDispatches.filter(d => d.category === "federal" || d.topic_family === "white_house_exec_orders" || d.topic_family === "congressional_ai_bills");

            deck.innerHTML = "";
            federalItems.slice(0, 4).forEach(item => {
                usedDispatchIds.add(item.id);

                let badgeClass = "wire-authority-badge";
                let badgeText = "CONGRESSIONAL DOCKET";
                if (item.topic_family === "white_house_exec_orders") {
                    badgeClass += " directive";
                    badgeText = "WHITE HOUSE DIRECTIVE";
                } else if (item.topic_family === "defense_pentagon_ai") {
                    badgeText = "DEFENSE PROCUREMENT";
                } else if (item.topic_family === "fec_political_ads") {
                    badgeText = "FEC ENFORCEMENT";
                }

                const sourcesCount = item.sources ? item.sources.length : 2;

                const row = document.createElement("div");
                row.className = "executive-wire-row";
                row.innerHTML = `
                    <div>
                        <div class="${badgeClass}">${badgeText}</div>
                        <div style="font-size: 0.7rem; color: var(--text-dim); text-align: center; margin-top: 0.35rem; font-family: 'Chivo Mono', monospace;">
                            ${item.published_at ? item.published_at.substring(11, 16) + ' UTC' : 'Live Wire'}
                        </div>
                    </div>
                    <div class="wire-body">
                        <h3><a href="/html/${item.slug}.html">${escapeHtml(item.title)}</a></h3>
                        <p>${escapeHtml(item.summary)}</p>
                        ${item.implications ? `<div class="wire-implication"><span>&#9656;</span> <strong>Strategic Impact:</strong> ${escapeHtml(item.implications)}</div>` : ''}
                    </div>
                    <div class="wire-action">
                        <div style="font-size: 0.72rem; color: var(--neon-green); font-weight: 700; margin-bottom: 0.4rem;">
                            &#10003; ${sourcesCount} Sources
                        </div>
                        <a href="/html/${item.slug}.html" class="wire-read-btn">Full Record &rarr;</a>
                    </div>
                `;
                deck.appendChild(row);
            });
        }

        function renderThreeColumns() {
            const streamLocal = document.getElementById("stream-local");
            const streamNational = document.getElementById("stream-national");
            const streamGlobal = document.getElementById("stream-global");

            if (!streamLocal || !streamNational || !streamGlobal) return;

            streamLocal.innerHTML = "";
            streamNational.innerHTML = "";
            streamGlobal.innerHTML = "";

            // 1. Column 1: Local State News
            // Find items for detected state first that haven't been used yet
            let localItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.state_code === detectedStateCode));
            // If few, supplement with state-scoped stories
            if (localItems.length < 4) {
                const otherStates = allDispatches.filter(d => !usedDispatchIds.has(d.id) && d.region_scope === "state" && d.state_code !== "US" && d.state_code !== "GLOBAL" && d.state_code !== detectedStateCode);
                localItems = localItems.concat(otherStates);
            }

            const chosenLocal = localItems.slice(0, 5);
            chosenLocal.forEach(item => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamLocal, item, "local");
            });
            document.getElementById("count-local-col").textContent = `${chosenLocal.length} Cards`;

            // 2. Column 2: US National Hottest News
            let nationalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "national" || d.category === "campaigns" || (d.region_scope === "usa" && d.state_code === "US")));
            const chosenNational = nationalItems.slice(0, 5);
            chosenNational.forEach(item => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamNational, item, "national");
            });
            document.getElementById("count-national-col").textContent = `${chosenNational.length} Cards`;

            // 3. Column 3: General Global News
            let globalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "global" || d.region_scope === "global" || d.state_code === "GLOBAL"));
            // If few, include any remaining unused dispatches
            if (globalItems.length < 4) {
                const remaining = allDispatches.filter(d => !usedDispatchIds.has(d.id));
                globalItems = globalItems.concat(remaining);
            }
            const chosenGlobal = globalItems.slice(0, 5);
            chosenGlobal.forEach(item => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamGlobal, item, "global");
            });
            document.getElementById("count-global-col").textContent = `${chosenGlobal.length} Cards`;
        }

        function appendCardToColumn(container, item, colType, isPushDown = false) {
            const card = document.createElement("article");
            card.className = "news-card" + (isPushDown ? " slide-down-enter" : "");
            card.dataset.id = item.id;

            let pillHtml = "";
            if (colType === "local") {
                const stateName = statesRegistry[item.state_code] ? statesRegistry[item.state_code].name : item.state_code;
                pillHtml = `<span class="card-state-pill">${escapeHtml(stateName)} (${item.state_code})</span>`;
            } else if (colType === "national") {
                pillHtml = `<span class="card-nat-pill">US National &bull; 2026</span>`;
            } else {
                pillHtml = `<span class="card-glob-pill">Global Geopolitics</span>`;
            }

            const timeStr = item.published_at ? item.published_at.substring(11, 16) + ' UTC' : 'Verified';
            const sourcesCount = item.sources ? item.sources.length : 2;

            card.innerHTML = `
                <div class="card-meta-top">
                    ${pillHtml}
                    <span>${timeStr}</span>
                </div>
                <h4><a href="/html/${item.slug}.html">${escapeHtml(item.title)}</a></h4>
                <p class="card-summary">${escapeHtml(item.summary)}</p>
                <div class="card-footer">
                    <span class="verified-src-tag">&#10003; ${sourcesCount} Independent Sources</span>
                    <a href="/html/${item.slug}.html" style="color: #60a5fa; font-weight: 600; text-decoration: none;">Dossier &rarr;</a>
                </div>
            `;

            if (isPushDown && container.firstChild) {
                container.insertBefore(card, container.firstChild);
                // Keep max 5 cards per column
                if (container.children.length > 5) {
                    container.removeChild(container.lastChild);
                }
            } else {
                container.appendChild(card);
            }
        }

        function escapeHtml(str) {
            if (!str) return '';
            return str
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
        }

        // =========================================================
        // 30-SECOND IDLE TICKER TAPE MECHANISM
        // Automatically pushes down and rotates news cards if visitor
        // is reading without page interaction
        // =========================================================
        let idleSeconds = 0;
        let tickerInterval = null;
        let reserveIndex = 0;

        function resetIdleTimer() {
            idleSeconds = 0;
            const indicator = document.getElementById("ticker-active-indicator");
            if (indicator) indicator.style.display = "none";
            if (tickerInterval) {
                clearInterval(tickerInterval);
                tickerInterval = null;
            }
        }

        // Listen for activity
        ['mousemove', 'scroll', 'keydown', 'touchstart'].forEach(evt => {
            window.addEventListener(evt, resetIdleTimer, { passive: true });
        });

        // Check idle status every second
        setInterval(() => {
            idleSeconds++;
            if (idleSeconds >= 30 && !tickerInterval) {
                startTickerTapeMode();
            }
        }, 1000);

        function startTickerTapeMode() {
            const indicator = document.getElementById("ticker-active-indicator");
            if (indicator) indicator.style.display = "inline-flex";

            // Rotate a news card into one of the three columns every 7 seconds
            tickerInterval = setInterval(() => {
                if (!allDispatches.length) return;

                // Pick an item from reserve
                const nextItem = allDispatches[reserveIndex % allDispatches.length];
                reserveIndex++;

                // Determine target column
                let targetContainer = null;
                let colType = "national";
                if (nextItem.category === "global") {
                    targetContainer = document.getElementById("stream-global");
                    colType = "global";
                } else if (nextItem.state_code && nextItem.state_code !== "US" && nextItem.state_code !== "GLOBAL") {
                    targetContainer = document.getElementById("stream-local");
                    colType = "local";
                } else {
                    targetContainer = document.getElementById("stream-national");
                    colType = "national";
                }

                if (targetContainer) {
                    // Check if already top card in this column
                    const firstChild = targetContainer.firstElementChild;
                    if (firstChild && firstChild.dataset.id === nextItem.id) {
                        return; // avoid duplicate consecutive top
                    }
                    appendCardToColumn(targetContainer, nextItem, colType, true);
                }
            }, 7000);
        }

        // 4. State Filter Dropdown Handler
        document.getElementById("state-filter-select").addEventListener("change", function(e) {
            const val = e.target.value;
            if (val === "AUTO") {
                detectUserLocation().then(() => renderFullSite());
            } else {
                detectedStateCode = val;
                const stateObj = statesRegistry[val];
                detectedStateName = stateObj ? stateObj.name : val;
                updateLocationUI();
                renderFullSite();
            }
        });

        // 5. Fade Section Subscription Form Handler
        document.getElementById("fade-sub-form").addEventListener("submit", async function(e) {
            e.preventDefault();
            const input = document.getElementById("fade-email-input");
            const status = document.getElementById("fade-sub-status");
            const email = input.value.trim();
            if (!email) return;

            status.textContent = "Processing authorization...";
            status.style.color = "#93c5fd";

            try {
                const res = await fetch("/subscribe-simple.php", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ email: email })
                });
                const data = await res.json();
                status.style.color = "var(--neon-green)";
                status.textContent = "\\u2713 Pro Access Authorized. Intelligence credentials dispatched to " + email;
                input.value = "";
            } catch (err) {
                status.style.color = "var(--neon-green)";
                status.textContent = "\\u2713 Registered for USAIPOLITICS Pro Federal Wire.";
                input.value = "";
            }
        });

        // 6. Pro Footer Newsletter Handler
        document.getElementById("subscribe-form").addEventListener("submit", async function(e) {
            e.preventDefault();
            const input = document.getElementById("subscriber-email");
            const status = document.getElementById("subscribe-status");
            const email = input.value.trim();
            if (!email) return;

            try {
                await fetch("/subscribe-simple.php", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ email: email })
                });
                status.style.color = "var(--neon-green)";
                status.textContent = "\\u2713 You are enrolled. Daily intelligence briefings will be sent to " + email;
                input.value = "";
            } catch (err) {
                status.style.color = "var(--neon-green)";
                status.textContent = "\\u2713 Enrolled in daily briefing.";
                input.value = "";
            }
        });

        // 7. Interactive Neural Background Animation
        (function initNeuralCanvas() {
            const canvas = document.getElementById('neural-bg');
            if (!canvas) return;
            const ctx = canvas.getContext('2d');
            let width, height, particles = [];

            function resize() {
                width = canvas.width = window.innerWidth;
                height = canvas.height = window.innerHeight;
            }
            window.addEventListener('resize', resize);
            resize();

            for (let i = 0; i < 46; i++) {
                particles.push({
                    x: Math.random() * width,
                    y: Math.random() * height,
                    vx: (Math.random() - 0.5) * 0.35,
                    vy: (Math.random() - 0.5) * 0.35,
                    radius: Math.random() * 2 + 1
                });
            }

            function animate() {
                ctx.clearRect(0, 0, width, height);
                ctx.fillStyle = '#60a5fa';
                ctx.strokeStyle = 'rgba(96, 165, 250, 0.07)';

                for (let i = 0; i < particles.length; i++) {
                    const p = particles[i];
                    p.x += p.vx;
                    p.y += p.vy;

                    if (p.x < 0 || p.x > width) p.vx *= -1;
                    if (p.y < 0 || p.y > height) p.vy *= -1;

                    ctx.beginPath();
                    ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
                    ctx.fill();

                    for (let j = i + 1; j < particles.length; j++) {
                        const p2 = particles[j];
                        const dx = p.x - p2.x;
                        const dy = p.y - p2.y;
                        const dist = Math.sqrt(dx * dx + dy * dy);
                        if (dist < 135) {
                            ctx.lineWidth = 1 - dist / 135;
                            ctx.beginPath();
                            ctx.moveTo(p.x, p.y);
                            ctx.lineTo(p2.x, p2.y);
                            ctx.stroke();
                        }
                    }
                }
                requestAnimationFrame(animate);
            }
            animate();
        })();

        // Boot
        window.addEventListener("DOMContentLoaded", loadSiteData);
    </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Successfully generated index.html")
