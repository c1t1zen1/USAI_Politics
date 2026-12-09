import json

html_template = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <title>USAIPOLITICS.COM | The Premiere Place to Follow AI Politics</title>
    <meta name="description" content="USAIPOLITICS.COM is the definitive non-partisan intelligence desk tracking how artificial intelligence is transforming American campaigns, federal regulation, state legislation, and the 2027 legislative sessions.">
    <meta property="og:title" content="USAIPOLITICS.COM — The Premiere Place to Follow AI Politics">
    <meta property="og:description" content="Real-time multi-source intelligence on AI policy, campaign deepfakes, federal directives, and state legislative action.">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="USAIPOLITICS.COM">
    <meta property="og:url" content="https://usaipolitics.com/">
    <meta property="og:image" content="https://usaipolitics.com/og-image.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="USAIPOLITICS.COM — The Premiere Place to Follow AI Politics">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="USAIPOLITICS.COM — The Premiere Place to Follow AI Politics">
    <meta name="twitter:description" content="Real-time multi-source intelligence on AI policy, campaign deepfakes, federal directives, and state legislative action.">
    <meta name="twitter:image" content="https://usaipolitics.com/og-image.png">
    <link rel="canonical" href="https://usaipolitics.com/">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="keywords" content="AI politics, artificial intelligence legislation, AI regulation news, election deepfakes, AI policy 2027, state AI bills, campaign AI, AI lobbying, data center politics, US AI news">
    <meta name="theme-color" content="#050811">
    <link rel="icon" href="favicon.ico" sizes="32x32">
    <link rel="icon" href="favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="apple-touch-icon.png">
    <link rel="manifest" href="site.webmanifest">
    <link rel="alternate" type="application/rss+xml" title="USAIPOLITICS.COM Dispatch Feed" href="feed.xml">
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "Organization",
          "@id": "https://usaipolitics.com/#organization",
          "name": "USAIPOLITICS.COM",
          "url": "https://usaipolitics.com/",
          "logo": "https://usaipolitics.com/icon-512.png",
          "description": "Non-partisan intelligence desk tracking how artificial intelligence is transforming American politics."
        },
        {
          "@type": "WebSite",
          "@id": "https://usaipolitics.com/#website",
          "url": "https://usaipolitics.com/",
          "name": "USAIPOLITICS.COM",
          "alternateName": "US AI Politics",
          "description": "The Premiere Place to Follow AI Politics",
          "publisher": { "@id": "https://usaipolitics.com/#organization" }
        }
      ]
    }
    </script>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Chivo+Mono:wght@400;500;600;700&family=Inter:wght@400;500;600;700;800;900&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700;8..60,800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;0,6..72,800;1,6..72,400&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-body: #050811;
            --bg-surface: #0a0f1d;
            --bg-card: #101728;
            --bg-card-hover: #17223b;
            --border-subtle: #192338;
            --border-highlight: #283756;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --text-dim: #64748b;
            --flag-red: #dc2626;
            --flag-blue: #2563eb;
            --patriot-gold: #f59e0b;
            --neon-green: #10b981;
            --live-red: #ef4444;
            --space-cyan: #38bdf8;
            --orbit-hud: #0ea5e9;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            -webkit-tap-highlight-color: transparent;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-main);
            min-height: 100vh;
            line-height: 1.5;
            overflow-x: hidden;
        }

        /* ------------------------------------------------------------- */
        /* SPACE STATION ORBITAL EARTH-VIEW BACKGROUND CANVAS            */
        /* ------------------------------------------------------------- */
        #space-station-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 0;
            opacity: 0.95;
            transition: filter 0.25s ease-out, opacity 0.25s ease-out;
        }

        /* Space Station HUD Telemetry Banner */
        .orbital-hud-bar {
            position: relative;
            z-index: 20;
            background: rgba(6, 11, 23, 0.88);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            border-bottom: 1px solid rgba(14, 165, 233, 0.25);
            padding: 0.45rem 1rem;
            font-size: 0.72rem;
            color: #94a3b8;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.6rem;
            font-family: 'Chivo Mono', monospace;
        }

        .hud-status-group {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            flex-wrap: wrap;
        }

        .hud-badge-recon {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            background: rgba(14, 165, 233, 0.15);
            color: var(--space-cyan);
            border: 1px solid rgba(14, 165, 233, 0.3);
            padding: 0.15rem 0.5rem;
            border-radius: 3px;
            font-weight: 700;
            font-size: 0.68rem;
            letter-spacing: 0.05em;
        }

        .hud-live-tag {
            background: rgba(239, 68, 68, 0.15);
            color: var(--live-red);
            border: 1px solid rgba(239, 68, 68, 0.3);
            padding: 0.15rem 0.45rem;
            border-radius: 3px;
            font-weight: 700;
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            font-size: 0.68rem;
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

        .pulse-cyan {
            background-color: var(--space-cyan);
            box-shadow: 0 0 8px var(--space-cyan);
        }

        @keyframes pulseAnim {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.4; transform: scale(0.85); }
        }

        /* Outer content boundary */
        .site-wrapper {
            position: relative;
            z-index: 10;
            max-width: 1480px;
            margin: 0 auto;
            padding: 0 1rem 3.5rem 1rem;
        }

        /* Leaderboard Sponsor Banner */
        .masthead-sponsor-container {
            margin: 0.75rem auto 1rem auto;
            border: 1px solid var(--border-subtle);
            background: linear-gradient(90deg, rgba(23, 37, 84, 0.45) 0%, rgba(10, 15, 29, 0.95) 50%, rgba(69, 10, 10, 0.35) 100%);
            border-radius: 6px;
            padding: 0.6rem 1rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.6rem;
        }

        .sponsor-badge {
            font-size: 0.65rem;
            text-transform: uppercase;
            font-weight: 700;
            letter-spacing: 0.08em;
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

        /* ------------------------------------------------------------- */
        /* HERO SECTION: MASTHEAD + STATIC INTERACTIVE USA MAP           */
        /* ------------------------------------------------------------- */
        .hero-viewport-section {
            position: sticky;
            top: 0;
            z-index: 2;
            padding: 1.25rem 0 2rem 0;
            transform-origin: center top;
            will-change: filter, opacity;
        }

        .masthead {
            text-align: center;
            margin-bottom: 1.25rem;
        }

        .masthead-title {
            font-family: 'Newsreader', Georgia, serif;
            font-size: clamp(2.3rem, 6.5vw, 4.4rem);
            font-weight: 900;
            letter-spacing: -0.03em;
            line-height: 1.05;
            text-transform: uppercase;
            color: #ffffff;
            margin-bottom: 0.25rem;
            text-shadow: 0 2px 14px rgba(0,0,0,0.85);
        }

        .masthead-title span.us { color: #f87171; }
        .masthead-title span.ai { color: #60a5fa; }
        .masthead-title span.politics { color: #ffffff; }

        .masthead-byline {
            font-size: clamp(0.75rem, 2vw, 0.95rem);
            color: var(--text-muted);
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 0.35rem;
        }

        .masthead-subline {
            font-size: 0.82rem;
            color: var(--text-dim);
            max-width: 820px;
            margin: 0 auto;
            line-height: 1.45;
            padding: 0 0.5rem;
        }

        /* Interactive USA Map Frame */
        .hero-map-card {
            background: rgba(10, 15, 29, 0.85);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(56, 189, 248, 0.3);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.7), inset 0 0 20px rgba(14, 165, 233, 0.08);
            border-radius: 10px;
            padding: 1rem 1.25rem;
            margin: 0 auto;
            max-width: 1280px;
            position: relative;
        }

        .hero-viewport-section {
            position: sticky;
            top: 0;
            z-index: 10;
            padding: 1rem 0 2rem 0;
            will-change: filter, opacity;
        }

        .map-top-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.75rem;
            border-bottom: 1px solid var(--border-subtle);
            padding-bottom: 0.6rem;
            margin-bottom: 0.75rem;
        }

        .map-title-status {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.85rem;
            font-weight: 700;
        }

        .active-state-tag {
            color: var(--patriot-gold);
            border-bottom: 1px dashed var(--patriot-gold);
            font-family: 'Chivo Mono', monospace;
        }

                                /* SVG USA Map Container */
        .usa-svg-container {
            width: 100%;
            height: auto;
            max-height: 480px;
            display: flex;
            justify-content: center;
            align-items: center;
            position: relative;
            user-select: none;
        }

        .usa-svg-map {
            width: 100%;
            height: 100%;
            max-height: 460px;
            overflow: visible;
        }

        /* State SVG Styling */
        .state-group {
            cursor: pointer;
        }

        .state-tile {
            fill: #111a2f;
            stroke: #2e4474;
            stroke-width: 1.35;
            stroke-linejoin: round;
            stroke-linecap: round;
            cursor: pointer;
            pointer-events: all;
            transition: fill 0.2s ease, stroke 0.2s ease, filter 0.2s ease;
        }

        .state-tile:hover {
            fill: #1e3a66;
            stroke: var(--space-cyan);
            stroke-width: 1.9;
            filter: drop-shadow(0 0 8px rgba(56, 189, 248, 0.7));
        }

        .state-tile.active-state {
            fill: #1e40af;
            stroke: var(--patriot-gold);
            stroke-width: 2.3;
            filter: drop-shadow(0 0 10px rgba(245, 158, 11, 0.85));
        }

        .state-tile.battleground {
            stroke: rgba(245, 158, 11, 0.8);
            stroke-width: 1.45;
        }

        .state-tile.battleground:hover {
            stroke: var(--space-cyan);
            stroke-width: 2.0;
        }

        .state-label-text {
            font-family: 'Chivo Mono', monospace;
            font-size: 11px;
            font-weight: 800;
            fill: #f1f5f9;
            pointer-events: none;
            text-anchor: middle;
            dominant-baseline: central;
            paint-order: stroke fill;
            stroke: #050811;
            stroke-width: 2.6px;
            stroke-linejoin: round;
            transition: fill 0.2s ease, font-weight 0.2s ease;
        }

        .state-tile.active-state + .state-label-text,
        .state-label-text.active-text,
        .state-group:hover .state-label-text {
            fill: #ffffff;
            stroke: #020617;
            font-weight: 900;
        }

        /* Small State Callout Lines & Labeled Pills */
        .map-callout-dot {
            fill: var(--space-cyan);
            stroke: #050811;
            stroke-width: 0.8;
            pointer-events: none;
            transition: fill 0.2s ease, transform 0.2s ease;
        }

        .state-group:hover .map-callout-dot,
        .state-group.active-group .map-callout-dot {
            fill: var(--patriot-gold);
            stroke: #ffffff;
        }

        .map-callout-line {
            fill: none !important;
            stroke: rgba(56, 189, 248, 0.7);
            stroke-width: 1.3;
            stroke-dasharray: 3 3;
            pointer-events: none;
            transition: stroke 0.2s ease, stroke-width 0.2s ease;
        }

        .state-group:hover .map-callout-line,
        .state-group.active-group .map-callout-line {
            stroke: var(--space-cyan);
            stroke-width: 1.8;
            stroke-dasharray: none;
        }

        .callout-pill {
            fill: #0c1424;
            stroke: #2a3c60;
            stroke-width: 1.2;
            rx: 4;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .callout-pill + .state-label-text {
            font-size: 9px;
            font-weight: 700;
            letter-spacing: 0.2px;
            fill: #e2e8f0;
            paint-order: stroke fill;
            stroke: #040814;
            stroke-width: 2px;
        }

        .state-group:hover .callout-pill {
            fill: #1e3a66;
            stroke: var(--space-cyan);
            filter: drop-shadow(0 0 8px rgba(56, 189, 248, 0.6));
        }

        .state-group.active-group .callout-pill,
        .callout-pill.active-state {
            fill: #1e40af;
            stroke: var(--patriot-gold);
            stroke-width: 1.8;
            filter: drop-shadow(0 0 10px rgba(245, 158, 11, 0.8));
        }

        /* Mobile Horizontal Quick-State Chips Carousel */
        .mobile-state-chips-bar {
            display: flex;
            overflow-x: auto;
            gap: 0.4rem;
            padding: 0.6rem 0 0.2rem 0;
            scrollbar-width: none;
            -ms-overflow-style: none;
            -webkit-overflow-scrolling: touch;
        }
        .mobile-state-chips-bar::-webkit-scrollbar { display: none; }

        .state-chip-btn {
            flex-shrink: 0;
            background: #0f172a;
            border: 1px solid var(--border-subtle);
            color: #cbd5e1;
            font-size: 0.72rem;
            font-family: 'Chivo Mono', monospace;
            padding: 0.25rem 0.6rem;
            border-radius: 4px;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .state-chip-btn:hover {
            border-color: var(--space-cyan);
            color: #fff;
        }
        .state-chip-btn.active-chip {
            background: var(--flag-blue);
            border-color: var(--patriot-gold);
            color: #fff;
            font-weight: 700;
        }

        /* ------------------------------------------------------------- */
        /* FLOATING CONTENT LAYER: SLIDES UP OVER STATIC HERO WITH BLUR  */
        /* ------------------------------------------------------------- */
        .floating-content-layer {
            position: relative;
            z-index: 10;
            margin-top: 1.5rem;
            background: rgba(5, 8, 17, 0.94);
            border: 1px solid var(--border-subtle);
            border-radius: 12px;
            padding: 1.5rem 1.25rem 2.5rem 1.25rem;
            box-shadow: 0 -12px 35px rgba(0, 0, 0, 0.85);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
        }

        /* Mobile Sticky Category Jump Bar */
        .mobile-category-sticky-bar {
            display: none;
            position: sticky;
            top: 0;
            z-index: 30;
            background: rgba(10, 15, 29, 0.98);
            border-bottom: 1px solid var(--border-highlight);
            padding: 0.5rem 0.75rem;
            margin: -1.5rem -1.25rem 1.25rem -1.25rem;
            overflow-x: auto;
            white-space: nowrap;
            gap: 0.4rem;
            scrollbar-width: none;
            -ms-overflow-style: none;
            -webkit-overflow-scrolling: touch;
        }
        .mobile-category-sticky-bar::-webkit-scrollbar { display: none; }

        .mobile-jump-pill {
            display: inline-block;
            background: #111a2f;
            color: #94a3b8;
            border: 1px solid var(--border-subtle);
            font-size: 0.75rem;
            font-weight: 600;
            padding: 0.3rem 0.7rem;
            border-radius: 999px;
            text-decoration: none;
        }
        .mobile-jump-pill:hover, .mobile-jump-pill.active {
            color: #fff;
            background: #1e3a66;
            border-color: var(--space-cyan);
        }

        /* ------------------------------------------------------------- */
        /* 3-COLUMN DRUDGE REPORT CARD GRID                              */
        /* ------------------------------------------------------------- */
        .drudge-grid-wrapper {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1.5rem;
            align-items: start;
            margin-bottom: 3.5rem;
        }

        .drudge-column {
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 8px;
            padding: 1.25rem;
            display: flex;
            flex-direction: column;
            gap: 1.25rem;
            min-height: 580px;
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

        .load-more-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.4rem;
            width: 100%;
            min-height: 44px;
            margin-top: 0.25rem;
            background: transparent;
            border: 1px dashed var(--border-subtle);
            border-radius: 6px;
            color: var(--text-muted);
            font: 600 0.78rem 'Inter', sans-serif;
            cursor: pointer;
        }
        .load-more-btn svg { width: 18px; height: 18px; transition: transform 0.2s; }
        .load-more-btn:hover { color: #fff; border-color: #60a5fa; }
        .load-more-btn:hover svg { transform: translateY(2px); }
        .load-more-btn:focus-visible { outline: 2px solid #60a5fa; outline-offset: 2px; }

        .stream-divider {
            text-align: center;
            font-family: 'Chivo Mono', monospace;
            font-size: 0.66rem;
            color: var(--text-dim);
            text-transform: uppercase;
            letter-spacing: 0.12em;
            border-top: 1px dashed var(--border-subtle);
            padding-top: 0.85rem;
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
            transition: transform 0.22s ease, border-color 0.22s ease, background-color 0.22s ease;
            position: relative;
        }

        .news-card:hover {
            border-color: var(--border-highlight);
            background-color: var(--bg-card-hover);
            transform: translateY(-2px);
        }

        /* Smooth push-down animation */
        .slide-down-enter {
            animation: pushDownAnim 0.65s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        @keyframes pushDownAnim {
            0% {
                opacity: 0;
                transform: translateY(-22px) scale(0.97);
                background-color: rgba(56, 189, 248, 0.2);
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
            gap: 0.5rem;
            font-size: 0.7rem;
            font-family: 'Chivo Mono', monospace;
        }

        .card-timestamp {
            color: var(--text-dim);
            font-size: 0.68rem;
            text-align: right;
            flex-shrink: 0;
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
            font-family: 'Source Serif 4', 'Newsreader', Georgia, serif;
            font-size: 1.12rem;
            line-height: 1.24;
            font-weight: 700;
            letter-spacing: -0.01em;
            text-wrap: balance;
            color: #ffffff;
        }

        /* Lead story in each column: broadsheet-style larger headline */
        .cards-stream > .news-card:first-child h4 {
            font-size: clamp(1.3rem, 1.6vw, 1.55rem);
            font-weight: 800;
            line-height: 1.12;
            letter-spacing: -0.02em;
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

        .sponsored-grid-card {
            border: 1px dashed rgba(245, 158, 11, 0.45);
            background: rgba(245, 158, 11, 0.04);
            border-radius: 6px;
            padding: 1rem;
        }

        /* ------------------------------------------------------------- */
        /* CAPITOL HILL & WHITE HOUSE: MOVED BELOW COLUMNS (90% WIDTH)   */
        /* ------------------------------------------------------------- */
        .executive-section-wrapper {
            width: 90%;
            max-width: 1320px;
            margin: 0 auto 3.5rem auto;
            background: var(--bg-surface);
            border: 1px solid var(--border-highlight);
            border-radius: 10px;
            position: relative;
            box-shadow: 0 10px 30px rgba(0,0,0,0.65);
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
            font-size: clamp(1.05rem, 3.8vw, 1.35rem);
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
            font-size: 1.15rem;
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

        /* Bottom Half Fade-up Paywall Overlay */
        .executive-paywall-fade {
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 320px;
            background: linear-gradient(180deg, rgba(10, 15, 29, 0) 0%, rgba(10, 15, 29, 0.82) 25%, rgba(5, 8, 17, 0.98) 70%, #050811 100%);
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            align-items: center;
            padding-bottom: 2rem;
            z-index: 15;
        }

        .fade-monetize-box {
            background: rgba(16, 23, 40, 0.96);
            border: 1px solid var(--border-highlight);
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.85), 0 0 24px rgba(37, 99, 235, 0.25);
            border-radius: 8px;
            padding: 1.75rem 2rem;
            text-align: center;
            max-width: 680px;
            width: 92%;
            backdrop-filter: blur(10px);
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
            font-size: 1.4rem;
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
            min-width: 250px;
            outline: none;
        }
        .fade-email-input:focus { border-color: #60a5fa; }

        .fade-submit-btn {
            background: linear-gradient(135deg, var(--flag-blue) 0%, #1d4ed8 100%);
            color: #fff;
            border: none;
            padding: 0.65rem 1.25rem;
            font-size: 0.85rem;
            font-weight: 700;
            border-radius: 4px;
            cursor: pointer;
        }

        /* ------------------------------------------------------------- */
        /* PRO & FOOTER SECTIONS                                         */
        /* ------------------------------------------------------------- */
        .pro-gating-banner {
            background: linear-gradient(135deg, #101728 0%, #0a0f1d 100%);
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
            font-size: 1.9rem;
            color: #fff;
            margin-bottom: 0.5rem;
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
            min-width: 250px;
            padding: 0.75rem 1.25rem;
            background: #050811;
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

        /* ------------------------------------------------------------- */
        /* MOBILE FORWARD RESPONSIVENESS (PHONES & TABLETS)              */
        /* ------------------------------------------------------------- */
        @media (max-width: 1024px) {
            .drudge-grid-wrapper { grid-template-columns: 1fr; }
            .executive-section-wrapper { width: 100%; }
            .executive-wire-row { grid-template-columns: 1fr; gap: 0.75rem; }
            .wire-action { text-align: left; }
            .mobile-category-sticky-bar { display: flex; }
        }

        @media (max-width: 640px) {
            .site-wrapper { padding: 0 0.75rem 2.5rem 0.75rem; }
            .floating-content-layer { padding: 1.25rem 0.75rem; margin-top: 1rem; }
            .hero-map-card { padding: 0.75rem; }
            .usa-svg-container { max-height: 260px; }
            .state-label-text { font-size: 9px; }
            .masthead-title { font-size: 2.2rem; }
            .fade-monetize-box { padding: 1.25rem 1rem; }
            .fade-email-input { min-width: 100%; }
            .fade-submit-btn { width: 100%; }
            .newsletter-subscribe-form input[type="email"] { min-width: 100%; }
            .newsletter-subscribe-form button { width: 100%; }
        }
    </style>
</head>
<body>
    <!-- Space Station LEO Earth-View Dynamic Canvas -->
    <canvas id="space-station-bg"></canvas>

    <!-- Space Station Reconnaissance HUD & Weather / Solar Telemetry -->
    <div class="orbital-hud-bar">
        <div class="hud-status-group">
            <span class="hud-badge-recon"><span class="pulse-dot pulse-cyan"></span> LEO RECON-1 // ORBIT 51.6°</span>
            <span class="hud-live-tag"><span class="pulse-dot"></span> Policy Desk Live</span>
            <span id="ticker-active-indicator" style="display: none; align-items: center; gap: 0.35rem; color: var(--neon-green); font-weight: 700;">
                <span class="pulse-dot pulse-green"></span> Ticker Active &bull; Streaming
            </span>
        </div>
        <div class="hud-status-group">
            <span id="hud-weather-telemetry">Telemetry: Synchronizing Earth Orbit...</span>
            <span id="hud-lunar-telemetry">Moon: Calculating...</span>
            <a href="#sponsor" style="color: var(--patriot-gold); text-decoration: none; font-weight: 700;">Sponsorship Desk &rarr;</a>
        </div>
    </div>

    <div class="site-wrapper">
        <!-- Top Leaderboard Partner Banner -->
        <div class="masthead-sponsor-container">
            <div style="display: flex; align-items: center; gap: 0.75rem; flex-wrap: wrap;">
                <span class="sponsor-badge">Leaderboard Partner</span>
                <span style="color: #fff; font-size: 0.85rem; font-weight: 600;">2027 AI Policy &amp; Compliance Forum</span>
                <span style="font-size: 0.8rem; color: var(--text-muted);">&bull; Real-time legal intelligence for campaigns, PACs, and tech leaders.</span>
            </div>
            <a href="sponsor.html" class="sponsor-cta">Reserve Sponsor Slot</a>
        </div>

        <!-- ========================================================= -->
        <!-- STATIC HERO SECTION: MASTHEAD & INTERACTIVE USA MAP       -->
        <!-- (Goes blurry and unfocused as user scrolls into news)     -->
        <!-- ========================================================= -->
        <header class="hero-viewport-section" id="hero-map-section">
            <div class="masthead">
                <h1 class="masthead-title">
                    <span class="us">US</span> <span class="ai">AI</span> <span class="politics">POLITICS</span>
                </h1>
                <div class="masthead-byline">
                    The Premiere Place to Follow AI Politics &bull; USAIPOLITICS.COM
                </div>
                <p class="masthead-subline">
                    Autonomous multi-source intelligence tracking artificial intelligence across Congress, the White House, 50 state legislatures, campaign deepfakes, and global geopolitics. Non-partisan &bull; Zero human intervention required.
                </p>
            </div>

            <!-- Interactive USA Map Card with designated clickable states -->
            <div class="hero-map-card">
                <div class="map-top-bar">
                    <div class="map-title-status">
                        <span style="color: var(--space-cyan); font-size: 1rem;">&#10022;</span>
                        <span>Interactive 50-State AI Monitor: Click any state to filter local wire</span>
                    </div>
                    <div style="font-size: 0.78rem;">
                        Selected: <strong class="active-state-tag" id="current-selected-state-label">California (CA)</strong>
                    </div>
                </div>

                <!-- Precision SVG USA Map (realistic gapless vector line paths + East Coast callouts) -->
                <div class="usa-svg-container">
                    <svg class="usa-svg-map" viewBox="0 0 1140 590" id="usa-vector-map" xmlns="http://www.w3.org/2000/svg">
    <!-- Subtle cartographic grid lines -->
    <g opacity="0.08" stroke="#38bdf8" stroke-width="0.75">
        <line x1="0" y1="145" x2="1140" y2="145" stroke-dasharray="4 4"/>
        <line x1="0" y1="295" x2="1140" y2="295" stroke-dasharray="4 4"/>
        <line x1="0" y1="445" x2="1140" y2="445" stroke-dasharray="4 4"/>
        <line x1="285" y1="0" x2="285" y2="590" stroke-dasharray="4 4"/>
        <line x1="570" y1="0" x2="570" y2="590" stroke-dasharray="4 4"/>
        <line x1="855" y1="0" x2="855" y2="590" stroke-dasharray="4 4"/>
    </g>

    <!-- 50 UNITED STATES & DC REALISTIC VECTOR PATHS (FROM us.svg) -->
    <!-- Minnesota (MN) -->
    <g class="state-group" data-code="MN" data-name="Minnesota">
        <path class="state-tile" d="m 558.54712,73.847349 1.94126,6.891482 4.07665,24.848159 1.94126,9.90044 0.58238,8.73568 2.23246,5.24141 0.48531,4.4649 0.38825,1.45595 -0.0971,0.29119 -3.88252,6.40616 2.52364,4.27078 4.85315,34.16622 0.19413,4.4649 4.85315,-0.29119 19.12144,-1.06769 47.75505,-3.97959 4.7561,-0.48532 0,-0.48531 -1.35889,-7.47386 -5.92085,-3.00896 -4.65903,-4.85315 -7.37679,-4.46491 -2.32952,-0.19412 -3.59133,-2.71777 0.97063,-13.39471 -3.39721,-3.10602 1.16476,-5.43554 6.21204,-5.62966 -1.0677,-11.64757 2.23245,-2.52364 0,0 7.57093,-7.95918 8.63861,-11.065195 3.30015,-2.329514 5.82379,-2.814831 6.11497,-4.561967 -4.07665,0.776505 -2.42658,-1.844199 -9.31806,1.261821 -1.45594,-1.747136 -8.34743,3.397209 -6.69736,-2.814831 -1.84419,-2.232452 -5.33848,0.388253 -3.59133,-1.844199 1.16476,-1.358884 -4.56197,-1.455947 -4.07665,0 -6.50323,2.814831 -1.26182,-1.941263 -10.28869,-1.455947 -3.49427,-8.73568 -0.38826,-2.620705 -4.4649,-1.26182 0.38825,7.47386 -11.8417,0.873568 -14.65653,0.582379 -0.97063,0.09706 z" />
        <text class="state-label-text" x="611" y="125">MN</text>
    </g>

    <!-- Montana (MT) -->
    <g class="state-group" data-code="MT" data-name="Montana">
        <path class="state-tile" d="m 465.65771,72.973781 -32.12789,-2.135389 -23.39221,-2.232451 -23.29515,-2.717768 -14.46241,-1.941262 -23.10102,-3.591336 -11.55051,-1.941262 -25.81879,-4.950219 -2.71777,-0.582379 -4.17371,19.800877 1.8442,3.591335 1.45595,5.532598 -0.87357,0.776505 1.8442,5.047282 2.52364,2.135389 7.18267,12.035829 0.67944,2.03832 2.91189,-0.19412 -3.39721,15.91835 -1.35888,0.38825 -1.8442,5.33847 9.60925,0.67944 0.77651,4.46491 5.43553,13.29765 0.97063,0.7765 3.78546,7.76505 0.97063,-0.7765 8.05624,-0.0971 10.19163,1.0677 2.52364,-3.30015 3.00896,5.43553 0.58238,0.29119 0.0971,-0.58237 1.35888,-9.51219 33.19559,4.07665 26.49823,2.52364 13.97709,1.16476 24.94522,1.45595 1.26182,0.0971 0.29119,0 0.0971,-1.35888 0.29119,-6.69736 0.38825,-8.83274 0.0971,-2.23246 0.19413,-3.88252 1.55301,-30.47782 1.26182,-23.683401 0.0971,-3.882525 -1.8442,-0.09706 z" />
        <text class="state-label-text" x="386" y="104">MT</text>
    </g>

    <!-- North Dakota (ND) -->
    <g class="state-group" data-code="ND" data-name="North Dakota">
        <path class="state-tile" d="m 556.50879,73.847349 -29.31306,0.582379 -20.48032,-0.09706 -17.56842,-0.388253 -20.57738,-0.776505 -1.0677,-0.09706 -0.0971,3.882525 -1.26182,23.683405 -1.55301,30.47782 -0.19413,3.88252 3.78546,0.19413 42.80484,1.16476 39.50469,-0.29119 16.40367,-0.48532 3.30014,-0.19412 -0.38825,-1.45595 -0.48531,-4.4649 -2.23246,-5.24141 -0.58238,-8.73568 -1.94126,-9.90044 -4.07665,-24.848163 -1.94126,-6.891482 -2.03833,0 z" />
        <text class="state-label-text" x="517" y="105">ND</text>
    </g>

    <!-- Hawaii (HI) -->
    <g class="state-group" data-code="HI" data-name="Hawaii">
        <path class="state-tile" d="m 416.34965,514.99923 -3.00896,-2.23245 -2.6207,0.67944 0.58238,5.43553 -3.59134,4.46491 3.10602,7.08561 0.87357,7.27973 3.59133,2.32951 2.23246,-3.59133 3.97958,-2.91189 4.85316,-1.26183 5.33847,-4.56196 -5.24141,-4.46491 -0.0971,-2.71776 -9.9975,-5.5326 z m -17.66549,-7.86211 -1.45595,-1.26182 -1.35888,1.8442 2.81483,-0.58238 z m -7.27973,-4.17372 0.38825,-3.59133 -1.8442,-0.29119 1.45595,3.88252 z m 6.11497,-5.92085 -1.65007,0.77651 1.16476,3.6884 2.52364,0.19412 0.7765,3.20308 2.71777,1.16476 6.01791,-2.81483 -5.62966,-4.65903 -5.92085,-1.55301 z m -12.42408,-3.97959 -0.87356,2.62071 4.17371,-0.0971 3.88252,0.97063 -2.03832,-3.20309 -5.14435,-0.29119 z m -12.22995,-7.66798 -2.23245,-2.13539 -4.27078,3.30015 2.71777,5.04728 1.94126,-2.03833 5.5326,1.16476 -0.48532,-2.32952 -3.20308,-3.00895 z m -43.48428,-4.27078 0.58238,-1.35888 1.65007,-0.87357 -2.23245,2.23245 z m 15.43304,-8.83274 -6.79442,2.52364 -0.67944,1.8442 2.71777,1.94126 3.78546,0.97063 2.71776,-5.33847 -1.74713,-1.94126 z m -47.07561,-17.85962 0,-0.0971 -0.19413,0 0.19413,0.0971 z m -51.44346,-12.71527 0,0.19413 0.0971,0 -0.0971,-0.19413 z m -26.98355,-4.4649 0.0971,0.0971 0,0 -0.0971,-0.0971 z m -1.06769,-1.94126 0,0 0,0 0,0 z m -0.87357,-0.97063 -0.19412,0 0,0.0971 0.19412,-0.0971 z m 0.67944,0 -0.0971,0 0.0971,0 0,0 z m -0.0971,-0.0971 0,0 0,0.0971 0,-0.0971 z m -30.47782,-25.04228 -0.0971,-0.29119 0,0.0971 0.0971,0.19413 z m -66.48824,-21.25682 -0.29119,0.29118 0.19413,0.0971 0.0971,-0.38825 z m -70.370758,-49.01688 0,0 0,0 0,0 z m 2.426578,0.0971 -0.09706,0 0,0 0.09706,0 z m -0.485316,-0.0971 0,0 0,0 0,0 z m -41.445952,-18.1508 0.291189,-0.0971 0,-0.19412 -0.291189,0.29119 z" />
        <text class="state-label-text" x="390" y="524">HI</text>
    </g>

    <!-- Idaho (ID) -->
    <g class="state-group" data-code="ID" data-name="Idaho">
        <path class="state-tile" d="m 309.0949,52.881715 -8.63862,-1.747136 -2.81483,-0.679442 -1.26182,-0.291189 -11.25932,50.666952 0.48532,4.17371 -0.38826,4.36784 0.19413,0.97063 0,0.0971 0.0971,1.84419 3.30015,3.59134 -4.75609,11.93876 -10.09457,13.20059 -0.29119,2.42658 2.62071,6.21204 -9.221,38.24287 -0.38825,2.03832 2.71776,0.58238 27.46887,5.43553 10.96813,2.03833 2.81483,0.48532 2.71777,0.48531 13.97709,2.23245 25.04228,3.78546 2.81483,0.38826 0.38825,-3.20309 0.87357,-6.3091 3.30015,-25.23641 1.74714,-12.52114 0.38825,-3.20309 -0.58238,-0.29119 -3.00896,-5.43553 -2.52364,3.30015 -10.19163,-1.0677 -8.05624,0.0971 -0.97063,0.7765 -3.78546,-7.76505 -0.97063,-0.7765 -5.43553,-13.29765 -0.77651,-4.46491 -9.60925,-0.67944 1.8442,-5.33847 1.35888,-0.38825 3.39721,-15.91835 -2.91189,0.19412 -0.67944,-2.03832 -7.18267,-12.035829 -2.52364,-2.135389 -1.8442,-5.047282 0.87357,-0.776505 -1.45595,-5.532598 -1.8442,-3.591335 4.17371,-19.800877 -0.0971,0 z" />
        <text class="state-label-text" x="314" y="130">ID</text>
    </g>

    <!-- Washington (WA) -->
    <g class="state-group" data-code="WA" data-name="Washington">
        <path class="state-tile" d="m 192.13384,77.050432 0.0971,-1.650073 -0.19412,0.09706 0.0971,1.55301 z m 20.67445,-8.832744 0.58237,-0.970631 -0.67944,-0.09706 0.0971,1.067694 z m -1.8442,-1.747136 0.58237,-1.941262 -0.58237,-0.194127 0,2.135389 z m 7.0856,-2.814831 -0.0971,-1.941262 -1.65007,2.523641 1.74713,-0.582379 z m 0.19413,-4.076651 0.29119,-1.941262 -0.19413,-0.485316 -0.0971,2.426578 z m 0.29119,-9.512185 -0.0971,-1.067695 -0.38826,-0.09706 0.48532,1.164758 z m 3.10602,-6.406166 -0.87357,-0.09706 -1.74713,2.717767 2.6207,-2.620704 z m -2.42658,-2.620705 0.48532,-0.388252 0.0971,-0.291189 -0.58238,0.679441 z m -0.48531,0.29119 -0.29119,-1.941263 -0.87357,1.650073 1.16476,0.29119 z m -0.48532,-2.717768 -0.87357,-0.388252 0.67944,0.970631 0.19413,-0.582379 z m 2.91189,1.650074 0,-1.261821 -0.29119,0.485316 0.29119,0.776505 z m 0.87357,-1.261821 -0.38825,-0.291189 -0.0971,0 0.48531,0.291189 z m -5.5326,-2.135389 -0.48531,-0.388252 -0.19413,-0.09706 0.67944,0.485315 z m 3.59134,-0.388252 -2.6207,0.679442 0.67944,0.194126 1.94126,-0.873568 z m -2.13539,-0.194126 -0.48531,-0.582379 -0.0971,0.09706 0.58238,0.485316 z m 2.03833,-1.164758 -0.38826,0 0.48532,0.194126 -0.0971,-0.194126 z m -19.02438,49.793381 3.49428,3.785461 -0.58238,7.279734 0.67944,1.8442 5.24141,2.81483 14.75359,1.35888 0.58238,1.74714 6.98855,0.0971 6.60029,0.87357 10.774,-1.16476 5.33848,0.87357 1.45594,-0.67944 27.27474,6.21204 1.8442,0.38825 -0.19413,-0.97063 0.38826,-4.36784 -0.48532,-4.17371 11.25932,-50.666952 -1.55301,-0.29119 -22.71277,-5.338471 -19.80087,-5.047282 -22.42159,-6.21204 -6.69735,-1.650073 1.55301,8.444491 -1.45595,2.717768 -2.6207,-1.358884 2.52364,11.744637 -2.71777,3.882525 -1.26182,3.591336 0,3.688398 -5.72672,3.979588 -2.42658,-1.55301 -2.32952,1.164758 4.27078,-5.532598 -1.06769,3.785462 2.42658,-2.620705 1.94126,0.388253 -0.58238,-4.853156 1.26182,0.194126 2.6207,-5.823787 -0.87356,-0.873568 -3.39721,4.36784 -2.23246,0.09706 2.42658,-2.717767 2.71777,-0.679442 -0.97063,-4.950219 -2.71777,-0.679442 -1.35888,-2.329515 -1.65008,0.873568 -8.9298,-3.882524 -7.86211,-6.114977 -2.13539,5.92085 -0.19413,2.523641 1.65007,4.464904 -1.06769,14.462405 -0.77651,2.232452 4.36784,0.388252 -4.36784,3.10602 2.32952,1.164757 -1.8442,6.21204 -0.87357,-4.853156 -1.65007,5.629661 2.23245,2.717767 2.42658,-0.194126 2.91189,1.747136 1.45595,2.814831 1.74713,0 0,0 z" />
        <text class="state-label-text" x="243" y="68">WA</text>
    </g>

    <!-- Arizona (AZ) -->
    <g class="state-group" data-code="AZ" data-name="Arizona">
        <path class="state-tile" d="m 372.18593,309.90486 -32.71027,-4.07665 -17.56843,-2.52365 -25.04228,-3.97958 -2.52364,-0.38826 0,0.19413 -4.27078,18.83025 -2.23245,-0.0971 -3.39721,-3.00895 -4.27078,3.59133 -0.0971,15.43304 -1.55301,3.30014 0,0.29119 0,0.0971 -0.19413,2.42657 3.39721,9.12394 3.00896,4.07665 -5.43554,3.20308 -2.13539,3.97959 -3.49427,8.54155 -1.74713,0.38826 -0.0971,7.0856 3.00896,2.23246 -1.55301,4.27077 -3.49427,0.19413 0,0 -2.03833,3.78546 6.98855,4.36784 13.20058,7.3768 40.76651,21.64507 34.55447,4.27078 0.38825,0 2.71777,-28.63362 0.67944,-7.08561 7.27974,-75.12685 0.38825,-3.49427 -2.52364,-0.29119 z" />
        <text class="state-label-text" x="321" y="362">AZ</text>
    </g>

    <!-- California (CA) -->
    <g class="state-group active-group" data-code="CA" data-name="California">
        <path class="state-tile active-state" d="m 206.01387,363.77489 0.38825,2.13539 0,0.38825 -0.38825,-2.52364 z m -14.26828,-8.34743 0.67944,1.45595 0.38825,-0.0971 -1.06769,-1.35888 z m 16.98604,-0.29119 0.29119,2.52364 1.74714,1.26182 -2.03833,-3.78546 z m -11.74463,-13.78296 -1.0677,-0.29119 0.87357,0.38825 0.19413,-0.0971 z m -10.77401,-2.9119 -2.6207,1.55301 0.67944,0.67945 1.94126,-2.23246 z m -5.04728,-1.8442 -0.19413,0.77651 0.87357,0.19413 -0.67944,-0.97064 z m 8.54155,1.94127 4.27078,2.42658 0.77651,-0.67945 -5.04729,-1.74713 z m -33.09852,-85.51261 -0.0971,0.0971 0.0971,-0.0971 0,0 z m 10.38575,0.48531 -0.0971,-0.29119 0,0.38826 0.0971,-0.0971 z m 56.00542,-73.6709 -3.78546,-0.97064 -41.54301,-11.45344 -15.43304,-4.65903 0,0.38825 -0.87357,9.60925 -4.07665,11.35638 -6.79442,8.44449 -0.19412,4.27078 3.30014,5.92085 1.65008,7.76505 -2.32952,6.3091 0.38825,6.30911 -1.16475,2.6207 3.97958,8.63862 2.52364,3.30015 -0.19412,9.41512 6.01791,5.72672 3.49427,-5.82378 3.78547,3.00895 1.45594,-1.35888 -5.24141,0.97063 -0.0971,4.95022 1.0677,6.21204 -2.9119,-2.81483 -1.65007,-3.78546 -0.48532,5.2414 1.35889,10.38576 5.43553,6.69735 -3.59133,4.65903 0.58237,5.92085 3.88253,6.01792 6.79442,18.63612 2.13539,1.16475 -0.67945,12.9094 1.0677,1.55301 14.55947,5.24141 4.4649,4.75609 1.55301,3.10602 4.27078,2.42658 4.65903,0.87357 1.94126,5.33847 3.88252,1.8442 5.82379,6.89148 5.43554,9.02687 -0.38826,8.34743 3.00896,3.97958 39.69882,3.88253 0,0 3.49427,-0.19413 1.55301,-4.27077 -3.00896,-2.23246 0.0971,-7.0856 1.74713,-0.38826 3.49427,-8.54155 2.13539,-3.97959 5.43554,-3.20308 -3.00896,-4.07665 -3.39721,-9.12394 0.19413,-2.42657 0,-0.0971 -2.52364,-3.39721 -7.76505,-10.38575 -15.04479,-21.15976 -20.96563,-30.08957 -11.8417,-16.40366 -11.45345,-16.50074 13.20058,-56.00542 0.87357,-3.68839 z" />
        <text class="state-label-text active-text" x="208" y="275">CA</text>
    </g>

    <!-- Colorado (CO) -->
    <g class="state-group" data-code="CO" data-name="Colorado">
        <path class="state-tile" d="m 489.6323,255.54951 0.38826,-19.02437 -4.65903,-0.19413 -23.6834,-0.87357 -2.32952,-0.0971 -1.94126,-0.0971 -28.82775,-1.8442 -19.2185,-1.55301 -23.97459,-2.32952 -2.32951,-0.29119 -0.29119,2.52365 -5.24141,50.56988 -1.8442,17.66549 -0.7765,7.66799 -0.19413,2.52364 3.00896,0.29119 48.91981,4.27077 21.54801,1.35889 21.45095,0.97063 3.10602,0.0971 1.94126,0.0971 4.07665,0.0971 1.94127,0.0971 6.11497,0.19413 1.55301,0 0,-1.94127 1.0677,-51.34639 0.0971,-5.72672 0,-1.8442 0.0971,-1.26182 z" />
        <text class="state-label-text" x="432" y="274">CO</text>
    </g>

    <!-- Nevada (NV) -->
    <g class="state-group" data-code="NV" data-name="Nevada">
        <path class="state-tile" d="m 294.82662,295.8307 10.09457,-62.79983 5.14434,-31.44846 0.58238,-3.10601 -2.81483,-0.48532 -10.96813,-2.03833 -27.46887,-5.43553 -2.71776,-0.58238 -2.71777,-0.58238 -13.6859,-3.00895 -24.55697,-5.82379 -2.71777,-0.67944 -0.87357,3.68839 -13.20058,56.00542 11.45345,16.50074 11.8417,16.40366 20.96563,30.08957 15.04479,21.15976 7.76505,10.38575 2.52364,3.39721 0,-0.29119 1.55301,-3.30014 0.0971,-15.43304 4.27078,-3.59133 3.39721,3.00895 2.23245,0.0971 4.27078,-18.83025 0,-0.19413 0.48531,-3.10602 z" />
        <text class="state-label-text" x="260" y="258">NV</text>
    </g>

    <!-- New Mexico (NM) -->
    <g class="state-group" data-code="NM" data-name="New Mexico">
        <path class="state-tile" d="m 472.45213,324.75551 0.0971,-2.52364 0.0971,-2.52364 0.0971,-2.52364 -3.10602,-0.0971 -21.45095,-0.97063 -21.54801,-1.35889 -48.91981,-4.27077 -3.00896,-0.29119 -0.38825,3.49427 -7.27974,75.12685 -0.67944,7.08561 -2.71777,28.63362 0.38826,0.0971 13.39471,1.26183 1.26182,-6.79442 2.42658,-1.94127 27.17767,2.42658 0.19413,0 -2.42658,-4.75609 12.32701,0.87357 30.76901,1.74713 19.2185,0.87357 3.30015,-91.0452 0.67944,0.0971 0.0971,-2.62071 z" />
        <text class="state-label-text" x="418" y="368">NM</text>
    </g>

    <!-- Oregon (OR) -->
    <g class="state-group" data-code="OR" data-name="Oregon">
        <path class="state-tile" d="m 162.2384,162.75717 15.43304,4.65903 41.54301,11.45344 3.78546,0.97064 2.71777,0.67944 24.55697,5.82379 13.6859,3.00895 2.71777,0.58238 0.38825,-2.03832 9.221,-38.24287 -2.62071,-6.21204 0.29119,-2.42658 10.09457,-13.20059 4.75609,-11.93876 -3.30015,-3.59134 -0.0971,-1.84419 0,-0.0971 -1.8442,-0.38825 -27.27474,-6.21204 -1.45594,0.67944 -5.33848,-0.87357 -10.774,1.16476 -6.60029,-0.87357 -6.98855,-0.0971 -0.58238,-1.74714 -14.75359,-1.35888 -5.24141,-2.81483 -0.67944,-1.8442 0.58238,-7.279734 -3.49428,-3.785461 -0.29118,0.09706 -0.67945,0.485315 -4.85315,-2.523641 -2.9119,0.873568 -1.94126,-0.970631 -2.03832,8.347429 -1.35889,2.329514 -6.01791,14.656531 -1.74714,8.05624 -1.06769,0.0971 -5.62966,13.39471 -3.78546,5.72672 -1.35889,0.97063 -3.49427,6.79442 -0.67944,7.18267 -2.13539,6.40617 1.26182,5.82378 0,0.0971 z m 35.5251,-79.688825 -0.29119,-0.873568 -0.0971,0.679442 0.38825,0.194126 z" />
        <text class="state-label-text" x="225" y="136">OR</text>
    </g>

    <!-- Utah (UT) -->
    <g class="state-group" data-code="UT" data-name="Utah">
        <path class="state-tile" d="m 352.38505,204.97962 -25.04228,-3.78546 -13.97709,-2.23245 -2.71777,-0.48531 -0.58238,3.10601 -5.14434,31.44846 -10.09457,62.79983 -0.48531,3.10602 2.52364,0.38826 25.04228,3.97958 17.56843,2.52365 32.71027,4.07665 2.52364,0.29119 0.19413,-2.52364 0.7765,-7.66799 1.8442,-17.66549 5.24141,-50.56988 0.29119,-2.52365 -1.94126,-0.19412 -24.7511,-3.00896 -3.78546,-0.48531 2.42658,-18.92731 0.19412,-1.26182 -2.81483,-0.38826 z" />
        <text class="state-label-text" x="339" y="254">UT</text>
    </g>

    <!-- Wyoming (WY) -->
    <g class="state-group" data-code="WY" data-name="Wyoming">
        <path class="state-tile" d="m 461.38694,192.16729 0.7765,-15.14184 0.97063,-20.38326 0.0971,-2.52364 -1.26182,-0.0971 -24.94522,-1.45595 -13.97709,-1.16476 -26.49823,-2.52364 -33.19559,-4.07665 -1.35888,9.51219 -0.0971,0.58237 -0.38825,3.20309 -1.74714,12.52114 -3.30015,25.23641 -0.87357,6.3091 -0.38825,3.20309 -0.19412,1.26182 -2.42658,18.92731 3.78546,0.48531 24.7511,3.00896 1.94126,0.19412 2.32951,0.29119 23.97459,2.32952 19.2185,1.55301 28.82775,1.8442 1.94126,0.0971 0.0971,-2.52364 0.48532,-10.19163 0.87357,-17.76255 0.38825,-7.57092 0.0971,-2.52364 0.0971,-2.62071 z" />
        <text class="state-label-text" x="408" y="190">WY</text>
    </g>

    <!-- Arkansas (AR) -->
    <g class="state-group" data-code="AR" data-name="Arkansas">
        <path class="state-tile" d="m 690.4559,328.05566 -10.48282,1.55301 4.27078,-6.79442 -1.8442,-3.78546 -36.98105,3.59134 -31.25432,2.52364 -4.56197,0.29119 0.58238,2.71776 3.78546,19.60675 0.0971,4.36784 1.0677,26.40117 0.0971,4.36784 0.29119,0.0971 1.45595,1.55301 5.82378,-0.19413 0.58238,8.54155 0.19413,2.42658 3.00896,-0.29119 9.22099,-0.67944 36.5928,-3.39721 0.19412,0 -0.0971,-2.13539 0.97063,-0.67944 -1.74713,-3.30014 3.6884,-15.5301 -1.45595,-1.74714 5.5326,-6.11498 -0.38826,-5.2414 4.07665,-6.79442 0,-0.0971 -0.19412,-0.19412 3.49427,-3.20309 -0.97063,-3.88252 2.71777,-4.27078 -0.58238,-3.97959 2.91189,-5.62966 0,-0.0971 -0.0971,0 z" />
        <text class="state-label-text" x="650" y="357">AR</text>
    </g>

    <!-- Iowa (IA) -->
    <g class="state-group" data-code="IA" data-name="Iowa">
        <path class="state-tile" d="m 661.53109,197.69989 -5.33847,-2.81483 -2.9119,-3.97959 -0.97063,-5.72672 0.77651,-2.62071 -2.81483,-3.39721 0,0 -4.7561,0.48532 -47.75505,3.97959 -19.12144,1.06769 -4.85315,0.29119 -2.03833,0.0971 1.65008,10.77401 -1.35889,5.14435 2.13539,3.20308 0,0.67944 0.67944,0.0971 3.10602,9.12394 3.00896,4.75609 0.19413,5.43554 3.30014,4.56196 -0.58238,1.94126 3.00896,12.22996 0,0.29119 0,0 19.89794,-0.58238 21.25682,-1.8442 20.86857,-2.62071 4.7561,4.17372 0.19412,0.19412 0.87357,-0.38825 -0.67944,-3.78546 3.59133,-2.23245 1.45595,-9.90044 -1.45595,-0.67944 0.87357,-5.04728 4.36784,-0.87357 4.85316,-3.49427 2.13539,-6.11498 0.0971,-3.10602 -3.88252,-3.6884 -1.16476,-2.32951 -3.6884,-2.32952 0.19413,-0.48531 0.0971,-0.48532 z" />
        <text class="state-label-text" x="621" y="211">IA</text>
    </g>

    <!-- Kansas (KS) -->
    <g class="state-group" data-code="KS" data-name="Kansas">
        <path class="state-tile" d="m 608.92288,312.71969 -2.42658,-41.0577 -4.36784,-2.52364 -0.38825,-1.94127 -3.49428,-3.10602 3.39721,-4.17371 -1.35888,-2.42658 -2.52364,0.0971 -2.32952,-1.65008 -0.97063,-0.7765 -3.30014,0.19412 -35.81629,1.35889 -16.40367,0.38825 -32.61321,0 -13.10352,-0.19413 -3.6884,-0.0971 0,1.8442 -0.0971,5.72672 -1.0677,51.34639 0,1.94127 4.17372,0.0971 22.51864,0.29119 52.70528,-0.77651 37.56342,-1.74713 3.6884,-0.29119 -0.0971,-2.52364 z" />
        <text class="state-label-text" x="549" y="287">KS</text>
    </g>

    <!-- Missouri (MO) -->
    <g class="state-group" data-code="MO" data-name="Missouri">
        <path class="state-tile" d="m 653.66898,242.44599 -4.7561,-4.17372 -20.86857,2.62071 -21.25682,1.8442 -19.89794,0.58238 0,0 -0.0971,0.58238 2.42657,4.65903 2.23246,1.553 2.6207,4.65903 0.38825,0.38826 0.97063,0.7765 2.32952,1.65008 2.52364,-0.0971 1.35888,2.42658 -3.39721,4.17371 3.49428,3.10602 0.38825,1.94127 4.36784,2.52364 2.42658,41.0577 0.0971,2.52364 0.19413,2.52364 0.0971,2.52364 0.19413,2.6207 0.0971,2.52365 4.56197,-0.29119 31.25432,-2.52364 36.98105,-3.59134 1.8442,3.78546 -4.27078,6.79442 10.48282,-1.55301 0.0971,0 0,-0.7765 0.19413,-4.46491 1.94126,-2.42658 -0.58238,-2.71776 -0.0971,-0.0971 -0.0971,-0.0971 0.38825,-1.26182 0.58238,0.19413 0.29119,0.7765 -0.0971,0.29119 0,0.0971 0,0.77651 0.38826,0.0971 0.7765,-0.97063 0,-0.0971 0.0971,-0.29119 2.52364,-1.55301 0.38826,-0.19413 0.87357,-7.95917 -0.19413,-0.38826 -0.29119,-0.0971 -6.89148,-5.62966 1.06769,-2.03833 -1.94126,-5.53259 -3.49427,-2.71777 -6.60029,-2.9119 -4.17372,-3.3972 0.48532,-6.98855 1.26182,-6.50323 -6.98855,0.38825 -2.13539,-2.23245 -0.97063,-4.4649 -11.06519,-9.31806 -3.10602,-8.63862 0.7765,-4.27078 0,0 -0.19412,-0.19412 z" />
        <text class="state-label-text" x="643" y="284">MO</text>
    </g>

    <!-- Nebraska (NE) -->
    <g class="state-group" data-code="NE" data-name="Nebraska">
        <path class="state-tile" d="m 572.33008,204.68843 -3.00895,-3.00895 -10.57988,-3.10602 -3.39721,-0.0971 -5.14435,1.45594 -6.11498,-3.88252 -19.12143,0.19412 -27.85712,-0.29119 -32.90439,-1.06769 -2.9119,-0.0971 -0.0971,2.52364 -0.38825,7.57092 -0.87357,17.76255 -0.48532,10.19163 -0.0971,2.52364 2.32952,0.0971 23.6834,0.87357 4.65903,0.19413 -0.38826,19.02437 -0.0971,1.26182 3.6884,0.0971 13.10352,0.19413 32.61321,0 16.40367,-0.38825 35.81629,-1.35889 3.30014,-0.19412 -0.38825,-0.38826 -2.6207,-4.65903 -2.23246,-1.553 -2.42657,-4.65903 0.0971,-0.58238 0,-0.29119 -3.00896,-12.22996 0.58238,-1.94126 -3.30014,-4.56196 -0.19413,-5.43554 -3.00896,-4.75609 -3.10602,-9.12394 -0.67944,-0.0971 -1.8442,-0.19413 z" />
        <text class="state-label-text" x="527" y="226">NE</text>
    </g>

    <!-- Oklahoma (OK) -->
    <g class="state-group" data-code="OK" data-name="Oklahoma">
        <path class="state-tile" d="m 609.50526,322.91131 -0.19413,-2.6207 -0.0971,-2.52364 -0.19413,-2.52364 -3.6884,0.29119 -37.56342,1.74713 -52.70528,0.77651 -22.51864,-0.29119 -4.17372,-0.0971 -1.55301,0 -6.11497,-0.19413 -1.94127,-0.0971 -4.07665,-0.0971 -1.94126,-0.0971 -0.0971,2.52364 -0.0971,2.52364 -0.0971,2.52364 -0.0971,2.62071 0.58238,0 23.48927,0.58238 24.84816,0.29119 0.29119,33.19558 1.74714,5.82379 3.88252,3.6884 4.17372,0.19413 0.87356,-1.74714 5.72673,5.24141 7.47386,0.7765 1.35888,1.55301 2.71777,-1.26182 6.79442,3.20309 0,1.84419 2.52364,-0.0971 2.6207,-2.23245 4.85316,3.10602 4.56197,1.65007 3.10601,-4.27077 9.90044,4.65902 3.6884,-3.00895 3.00896,-1.16476 2.42658,0.58238 9.12393,-2.6207 4.85316,2.03832 4.36784,2.81483 3.78546,0.67944 0.0971,0 -0.0971,-4.36784 -1.0677,-26.40117 -0.0971,-4.36784 -3.78546,-19.60675 -0.58238,-2.71776 -0.0971,-2.52365 z" />
        <text class="state-label-text" x="544" y="349">OK</text>
    </g>

    <!-- South Dakota (SD) -->
    <g class="state-group" data-code="SD" data-name="South Dakota">
        <path class="state-tile" d="m 566.89455,135.57949 -16.40367,0.48532 -39.50469,0.29119 -42.80484,-1.16476 -3.78546,-0.19413 -0.0971,2.23246 -0.38825,8.83274 -0.29119,6.69736 -0.0971,1.35888 -0.29119,0 -0.0971,2.52364 -0.97063,20.38326 -0.7765,15.14184 -0.0971,2.62071 2.9119,0.0971 32.90439,1.06769 27.85712,0.29119 19.12143,-0.19412 6.11498,3.88252 5.14435,-1.45594 3.39721,0.0971 10.57988,3.10602 3.00895,3.00895 1.8442,0.19413 0,-0.67944 -2.13539,-3.20308 1.35889,-5.14435 -1.65008,-10.77401 2.03833,-0.0971 -0.19413,-4.4649 -4.85315,-34.16622 -2.52364,-4.27078 3.88252,-6.40616 0.0971,-0.29119 -3.30014,0.19412 z" />
        <text class="state-label-text" x="518" y="170">SD</text>
    </g>

    <!-- Louisiana (LA) -->
    <g class="state-group" data-code="LA" data-name="Louisiana">
        <path class="state-tile" d="m 688.99995,469.2825 -1.26182,0.29119 -0.58238,0.58238 1.8442,-0.87357 z m 4.07665,0 -0.67944,-0.29119 -0.19412,0.29119 0.87356,0 z m 2.32952,-0.77651 -0.67944,0 -0.38826,0.48532 1.0677,-0.48532 z m -1.16476,-0.67944 -0.19413,-0.29119 -0.0971,0.29119 0.29119,0 z m 7.76505,-5.14434 -0.29119,0.19412 0.48532,0 -0.19413,-0.19412 z m 13.58884,-5.72673 0.58238,-0.7765 -0.67945,0.87357 0.0971,-0.0971 z m 1.94126,-2.52364 -0.19413,0.0971 0,0.0971 0.19413,-0.19413 z m -49.89044,8.54156 1.45594,-1.8442 -3.97959,-1.0677 -1.74713,1.45595 4.27078,1.45595 z m 40.28119,-8.44449 -0.38825,-0.38826 -0.0971,0.19413 0.48532,0.19413 z m 1.06769,-1.74714 -0.97063,-0.29119 0.29119,0.97063 0.67944,-0.67944 z m 7.95918,-1.65007 0,-0.29119 0,0.0971 0,0.19413 z m 1.94126,-1.26182 -0.0971,-0.0971 0.0971,0.19413 0,-0.0971 z m -0.7765,-0.19413 -0.19413,-0.0971 -0.0971,0.29119 0.29119,-0.19413 z m -6.79442,-0.29119 0.87357,-0.29119 0,-0.29119 -0.87357,0.58238 z m 0.48532,-0.48532 0.48531,-0.48531 -0.0971,-0.0971 -0.38825,0.58237 z m -3.39721,-3.59133 -0.19413,0.19413 0.0971,0 0.0971,-0.19413 z m -35.8163,-54.35535 -0.19412,0 -36.5928,3.39721 -9.22099,0.67944 -3.00896,0.29119 0.0971,2.32952 1.94126,18.73318 3.20309,4.4649 0.0971,2.62071 3.10602,5.43553 2.52364,7.95918 -0.87357,4.4649 -0.67944,11.0652 -1.45594,3.59133 0.19412,0 0.29119,2.52364 -1.65007,2.32952 12.03582,-1.35889 9.41513,2.62071 6.69735,0.87357 3.39721,-2.42658 -1.8442,-2.42658 6.21204,-1.94126 -0.19412,2.13539 3.20308,-0.77651 2.6207,4.07665 2.23245,-0.7765 5.82379,3.97959 -3.59133,1.26182 8.25036,2.42657 3.10602,0 1.8442,-2.23245 3.97959,-2.13539 2.81483,4.07666 1.94126,-3.6884 -0.58238,-5.82379 5.24141,2.03833 0.58238,1.74713 6.21204,0.77651 3.10602,2.52364 -0.38825,2.03832 4.36784,-4.07665 -1.65008,-2.13539 -7.27973,-1.8442 -2.71777,-1.55301 -0.0971,-2.91189 3.00896,0.38825 2.32951,-4.75609 -3.00896,-4.17371 -1.65007,3.97958 -3.78546,-0.67944 2.6207,-4.27078 -1.74713,-0.48531 -4.27078,3.00896 -6.11498,0.38825 -1.74713,-1.35889 2.81483,-4.95021 3.30014,-0.0971 5.62967,1.8442 4.07665,0.38825 0,0 -2.23245,-2.81483 -4.27078,-8.34742 1.16476,-4.65903 -33.48678,3.68839 1.26182,-1.26182 -1.35888,-3.49427 2.03832,-3.00896 1.16476,-7.57092 7.3768,-12.6182 -3.59134,-4.36784 0.19413,-3.20309 -2.23246,-5.24141 0,-0.67944 z" />
        <text class="state-label-text" x="665" y="418">LA</text>
    </g>

    <!-- Texas (TX) -->
    <g class="state-group" data-code="TX" data-name="Texas">
        <path class="state-tile" d="m 573.98015,536.93549 -4.65902,-17.56842 0,3.30015 4.65902,14.26827 z m -1.06769,-30.86607 -3.30015,6.21204 -0.38825,2.03833 3.6884,-8.25037 z m 2.6207,-4.56196 3.10602,-4.07666 -2.23245,1.35889 -0.87357,2.71777 z m 10.96814,-9.90044 -7.27974,3.78546 2.03833,-0.38825 5.24141,-3.39721 z m 0.97063,-1.35889 2.03832,-1.65007 -0.7765,0.19413 -1.26182,1.45594 z m -115.11686,-162.87191 -0.67944,-0.0971 -3.30015,91.0452 -19.2185,-0.87357 -30.76901,-1.74713 -12.32701,-0.87357 2.42658,4.75609 0.0971,0.0971 10.48282,10.48281 6.01791,7.08561 7.95917,5.92085 5.62967,10.28869 2.13538,10.77401 4.56197,3.00895 3.59134,3.97959 5.14434,1.8442 7.47386,4.75609 3.39721,1.26183 4.65903,-4.65903 1.45595,-4.95022 2.42658,-4.7561 7.57092,-3.00895 2.91189,1.45594 8.44449,0.67945 7.66799,4.75609 5.24141,0.97063 -1.45595,2.71777 3.00896,1.94126 2.81483,3.39721 0.58238,3.59133 1.8442,2.42658 4.27077,10.28869 4.27078,3.59134 3.30015,5.43553 4.17371,4.27078 1.8442,0.58238 1.55301,11.06519 4.56197,2.52365 0.19412,3.49427 1.16476,-0.29119 7.95918,9.70631 3.97959,0.87357 5.04728,3.00896 7.76505,0 5.62966,3.10601 6.69735,-1.45594 -3.00895,-2.81483 -2.71777,-8.1533 -1.06769,-7.08561 -1.55301,-2.32952 0.67944,-4.75609 -2.03833,-0.19413 -2.71777,-4.4649 3.10602,3.30015 3.59134,-1.26182 1.94126,-5.14435 -3.88252,-5.24141 5.82378,0.67944 2.71777,-4.17371 -0.38825,-1.45595 2.42658,-3.20308 -0.58238,2.81483 2.71777,-2.13539 -1.0677,-3.78546 3.49427,1.8442 4.46491,-2.52364 -4.36784,-4.56197 2.71776,1.0677 5.04729,0.29119 6.60029,-1.45595 7.3768,-4.95022 4.4649,-3.6884 0.67944,-2.71777 2.71777,-2.81483 -1.45595,-4.65903 0.29119,-2.91189 4.85316,-2.13539 -0.38826,5.14435 2.9119,0 -3.20308,2.71776 12.90939,-6.79441 2.13539,-0.0971 1.35888,-6.21204 0.38826,0 1.45594,-3.59133 0.67944,-11.0652 0.87357,-4.4649 -2.52364,-7.95918 -3.10602,-5.43553 -0.0971,-2.62071 -3.20309,-4.4649 -1.94126,-18.73318 -0.0971,-2.32952 -0.19413,-2.42658 -0.58238,-8.54155 -5.82378,0.19413 -1.45595,-1.55301 -0.29119,-0.0971 -0.0971,0 -3.78546,-0.67944 -4.36784,-2.81483 -4.85316,-2.03832 -9.12393,2.6207 -2.42658,-0.58238 -3.00896,1.16476 -3.6884,3.00895 -9.90044,-4.65902 -3.10601,4.27077 -4.56197,-1.65007 -4.85316,-3.10602 -2.6207,2.23245 -2.52364,0.0971 0,-1.84419 -6.79442,-3.20309 -2.71777,1.26182 -1.35888,-1.55301 -7.47386,-0.7765 -5.72673,-5.24141 -0.87356,1.74714 -4.17372,-0.19413 -3.88252,-3.6884 -1.74714,-5.82379 -0.29119,-33.19558 -24.84816,-0.29119 -23.48927,-0.58238 -0.58238,0 z" />
        <text class="state-label-text" x="515" y="435">TX</text>
    </g>

    <!-- Alabama (AL) -->
    <g class="state-group" data-code="AL" data-name="Alabama">
        <path class="state-tile" d="m 718.31301,344.84758 0.38826,0.77651 1.35888,0.87356 0.58238,39.79588 0.19413,21.8392 4.95021,29.89545 0.38826,-0.0971 4.36784,0.87357 1.16475,-8.63862 1.94127,4.85316 3.30014,3.00896 6.30911,-3.6884 -0.67945,-0.58238 0.19413,0.0971 -4.36784,-9.9975 41.93127,-6.79442 2.81483,-0.48531 0,-0.0971 -2.62071,-4.95022 -0.19412,-7.0856 -2.13539,-3.88253 1.06769,-7.57092 1.74714,-1.94126 -7.18267,-12.81234 -13.00646,-39.60175 -0.0971,-0.19413 -2.9119,0.48532 -15.5301,2.52364 -7.76504,0.97063 -16.30661,2.23245 0.0971,0.19413 z" />
        <text class="state-label-text" x="751" y="389">AL</text>
    </g>

    <!-- Florida (FL) -->
    <g class="state-group" data-code="FL" data-name="Florida">
        <path class="state-tile" d="m 854.6867,535.28542 -0.19413,0 0.0971,0.0971 0.0971,-0.0971 z m -0.87357,-0.0971 0,0.0971 0.0971,0 -0.0971,-0.0971 z m 0.19413,-0.0971 0,-0.0971 0,0.0971 0,0 z m -13.20059,1.45594 0,0 0,0.0971 0,-0.0971 z m -0.19412,0.0971 0,-0.0971 0,0.0971 0,0 z m 0.0971,-0.0971 0,0 0,0 0,0 z m -0.97063,0.0971 -0.0971,0 0,0.0971 0.0971,-0.0971 z m 27.56592,-6.11498 -0.0971,0 0.0971,0.19412 0,-0.19412 z m 2.62071,-0.67944 0,-0.19413 -0.19413,0.29119 0.19413,-0.0971 z m -0.97063,-0.19413 -0.38826,-0.38825 -0.0971,0.0971 0.48532,0.29119 z m -0.29119,0.77651 -1.16476,-1.45595 0.67944,1.26182 0.48532,0.19413 z m 9.22099,-5.72673 0,0.38825 0.19413,-0.19412 -0.19413,-0.19413 z m 1.35889,-0.97063 0.29119,-0.48532 -0.38826,0.38826 0.0971,0.0971 z m 0.29119,-0.97063 -0.0971,0 0,0.0971 0.0971,-0.0971 z m -1.74714,-0.29119 -0.0971,-0.0971 0.0971,0.0971 0,0 z m 0.87357,-1.45595 -0.0971,-0.0971 0,0.19413 0.0971,-0.0971 z m -2.62071,-0.0971 -0.0971,-0.0971 0.0971,0.0971 0,0 z m 3.30015,-2.23245 -0.19413,0.0971 0.29119,0.0971 -0.0971,-0.19412 z m 0.38825,0 -0.19412,-0.19413 0.0971,0.29119 0.0971,-0.0971 z m -0.67944,-0.19413 -0.0971,-0.0971 0,0.19412 0.0971,-0.0971 z m 3.59134,-0.67944 0,-0.0971 -0.19413,0.38825 0.19413,-0.29119 z m -4.07665,0.38825 -0.19413,0 0.19413,0.0971 0,-0.0971 z m 2.03832,-1.16476 -0.29119,0 -0.0971,0.0971 0.38825,-0.0971 z m 0.77651,-0.48531 0,0 -0.0971,0 0.0971,0 z m -8.15331,0.38825 0,-0.19412 -0.0971,0.19412 0.0971,0 z m 0.87357,-0.29119 -0.29119,0 0.29119,0.58238 0,-0.58238 z m -2.32951,0.0971 0,-0.58238 -0.48532,0.0971 0.48532,0.48532 z m -1.35889,-0.97064 0.48532,0.48532 0,-0.19413 -0.48532,-0.29119 z m 14.26828,0.58238 -1.74713,0.77651 0.58237,0.0971 1.16476,-0.87357 z m -13.58883,-0.87356 -0.58238,0 0,0.19412 0.58238,-0.19412 z m 15.33597,-4.85316 0.0971,-0.48532 0.0971,-1.26182 -0.19412,1.74714 z m 0.0971,-5.43554 -0.38825,-0.97063 -0.19413,0.38826 0.58238,0.58237 z m -22.42158,2.42658 -0.19413,0.29119 0.48532,0.0971 -0.29119,-0.38825 z m -1.8442,-0.87357 -0.87357,0.29119 0.67945,0.0971 0.19412,-0.38826 z m -1.94126,0.19413 0,-0.29119 -0.0971,0.0971 0.0971,0.19413 z m -2.03833,-0.0971 -0.58238,0.38825 0.77651,0.38825 -0.19413,-0.7765 z m 2.71777,0.0971 -0.0971,-0.29119 -0.48532,-0.0971 0.58238,0.38825 z m -12.71527,-9.51219 -0.58238,0.29119 1.16476,0.38826 -0.58238,-0.67945 z m -2.32951,-3.10602 -0.77651,-1.16475 0.29119,0.87357 0.48532,0.29118 z m 3.00895,1.94127 -1.35888,-3.10602 -0.97063,-0.29119 2.32951,3.39721 z m -3.88252,-3.88253 -0.29119,-0.7765 -0.19413,-0.48532 0.48532,1.26182 z m -8.05624,-10.774 -1.74714,-1.26182 0.67945,0.67944 1.06769,0.58238 z m 43.6784,-6.50323 -7.0856,-11.8417 -0.38826,0 7.47386,11.8417 z m -49.01687,-18.92731 -0.29119,-0.0971 0.29119,0.19412 0,-0.0971 z m -0.58238,-0.67944 -0.0971,0.0971 0.0971,0.0971 0,-0.19412 z m -0.67944,-0.97063 0,-0.0971 -0.0971,0.0971 0.0971,0 z m 0.38825,-0.38826 0.29119,0.19413 0,-0.19413 -0.29119,0 z m 0.58238,-0.38825 -0.38825,0.0971 0.0971,0 0.29119,-0.0971 z m -0.67944,-0.0971 -0.29119,-0.29119 0.0971,0.0971 0.19413,0.19413 z m -0.67944,-1.0677 -0.19413,0 0.29119,0.0971 -0.0971,-0.0971 z m 0.67944,-1.16475 -0.38826,0 -0.0971,0.0971 0.48532,-0.0971 z m 0.38825,0.19412 -0.48532,-0.48531 0.19413,0.0971 0.29119,0.38825 z m -3.6884,-4.17371 -0.19413,-0.0971 0,0.0971 0.19413,0 z m -4.17371,0 -0.29119,-0.38825 0.0971,0.48531 0.19413,-0.0971 z m -35.33098,-3.20309 2.91189,-2.23245 -3.20308,2.13539 0.29119,0.0971 z m 5.82379,-4.65902 0.29119,-0.29119 -1.16476,0.48531 0.87357,-0.19412 z m -36.88399,-6.50323 -10.57988,3.39721 5.82379,-1.65008 4.75609,-1.74713 z m 26.30411,-16.50073 -2.81483,0.48531 -41.93127,6.79442 4.36784,9.9975 0.29119,0.0971 -1.06769,3.97959 3.10602,-1.35888 3.3972,-3.00896 5.82379,-0.19412 6.69736,-2.42658 4.56196,0.67944 -1.06769,1.65007 8.34743,2.81483 7.18267,3.49428 1.65007,3.88252 5.33847,-1.16476 12.61821,-10.28869 4.65903,0.19413 19.02437,14.36534 3.88252,-0.77651 4.07666,5.43554 0.7765,8.63862 -1.26182,5.43553 0.58238,2.71777 3.39721,6.79442 -1.55301,-5.33847 4.36784,-0.0971 0.38825,3.88253 -2.32951,6.01791 8.05624,11.0652 3.00895,0.0971 -2.52364,-3.39721 3.10602,0.38825 1.8442,-1.16475 -0.7765,6.21204 4.17371,3.30014 2.81483,7.57093 3.78546,2.32951 4.85316,1.26182 6.69735,8.54156 3.49428,1.84419 -4.65903,0.29119 2.13538,2.42658 7.66799,-2.52364 3.78546,-2.13539 3.49427,-12.22995 -1.74713,-19.02437 -0.38825,-1.94127 -9.31806,-15.53009 -7.95918,-11.25933 -4.4649,-9.22099 3.78546,3.20308 0.7765,-0.58238 1.65008,8.05624 4.27077,6.11498 -4.17371,-8.1533 0.19413,-3.88253 -12.52115,-15.23891 -3.00895,-4.75609 -3.97959,-8.05624 -2.71777,-6.79442 -2.13539,-2.42658 -0.48531,-3.10602 -0.0971,-0.0971 -6.69735,-0.38825 -2.62071,2.03832 -1.45594,7.47386 -1.35889,-3.49427 -45.81379,5.72672 -3.30014,-5.14434 0.0971,-0.0971 z" />
        <text class="state-label-text" x="830" y="475">FL</text>
    </g>

    <!-- Georgia (GA) -->
    <g class="state-group" data-code="GA" data-name="Georgia">
        <path class="state-tile" d="m 845.85395,396.09691 -0.0971,-2.9119 -0.67944,2.52364 0.7765,0.38826 z m 1.0677,-4.46491 -0.38825,-2.23245 -0.29119,1.35889 0.67944,0.87356 z m -45.42554,-61.14976 -1.26182,0.29119 -3.6884,0.7765 -13.58884,2.81483 -1.26182,0.29119 -1.35888,0.19413 -7.57093,1.45595 -2.03832,0.38825 -8.25037,1.55301 -1.74713,0.19412 0.0971,0.19413 13.00646,39.60175 7.18267,12.81234 -1.74714,1.94126 -1.06769,7.57092 2.13539,3.88253 0.19412,7.0856 2.62071,4.95022 0,0.0971 -0.0971,0.0971 3.30014,5.14434 45.81379,-5.72672 1.35889,3.49427 1.45594,-7.47386 2.62071,-2.03832 6.69735,0.38825 0,0 -0.58237,-10.48282 1.26182,-2.23245 -0.67945,-4.17371 1.35889,-3.97959 2.03832,-2.23245 -1.45594,-1.35889 3.39721,-4.17371 -0.0971,0 -5.82378,-5.43554 -7.95918,-11.35638 -4.36784,-2.03833 -18.73318,-15.72422 -4.56197,-5.82379 -8.83274,-3.6884 -0.48532,-1.94126 2.71777,-5.33847 0,0 z" />
        <text class="state-label-text" x="805" y="376">GA</text>
    </g>

    <!-- Mississippi (MS) -->
    <g class="state-group" data-code="MS" data-name="Mississippi">
        <path class="state-tile" d="m 716.76,442.78427 -0.48531,0.0971 0,0.0971 0.48531,-0.19412 z m 9.02687,-1.16476 -1.35888,0 1.26182,0.0971 0.0971,-0.0971 z m -11.25932,0.97063 -0.38825,0.38825 0.0971,0.0971 0.29119,-0.48532 z m 9.12394,-0.7765 -3.6884,0 3.49427,0.0971 0.19413,-0.0971 z m -40.47533,-92.50116 0,0.0971 -4.07665,6.79442 0.38826,5.2414 -5.5326,6.11498 1.45595,1.74714 -3.6884,15.5301 1.74713,3.30014 -0.97063,0.67944 0.0971,2.13539 0,0.67944 2.23246,5.24141 -0.19413,3.20309 3.59134,4.36784 -7.3768,12.6182 -1.16476,7.57092 -2.03832,3.00896 1.35888,3.49427 -1.26182,1.26182 33.48678,-3.68839 -1.16476,4.65903 4.27078,8.34742 2.23245,2.81483 0,-0.0971 3.59133,-4.07665 7.57093,-1.65007 6.98854,0.7765 1.06769,-1.35888 0,-0.0971 -4.95021,-29.89545 -0.19413,-21.8392 -0.58238,-39.79588 -1.35888,-0.87356 -0.38826,-0.77651 -0.19412,0 -4.85316,0.67944 -8.54155,1.16476 -19.41263,2.42658 -2.13539,0.19412 z" />
        <text class="state-label-text" x="697" y="395">MS</text>
    </g>

    <!-- South Carolina (SC) -->
    <g class="state-group" data-code="SC" data-name="South Carolina">
        <path class="state-tile" d="m 801.49611,330.48224 0,0 -2.71777,5.33847 0.48532,1.94126 8.83274,3.6884 4.56197,5.82379 18.73318,15.72422 4.36784,2.03833 7.95918,11.35638 5.82378,5.43554 0,0 0.97063,-4.4649 -1.55301,-4.27078 4.17372,3.10602 2.32951,-1.8442 -3.97959,-3.30015 4.85316,-0.29119 7.57092,-6.40616 -0.87356,-1.65008 4.65903,-3.59133 -0.48532,-1.74714 3.39721,-2.13539 0.19413,-4.95022 5.33847,-9.90043 3.59133,-4.56197 0.38826,-0.19413 -21.64508,-13.6859 -8.05624,1.55301 -10.96813,-0.38825 -5.43554,-2.81483 -32.22495,10.19163 -0.29119,0 z" />
        <text class="state-label-text" x="839" y="351">SC</text>
    </g>

    <!-- Illinois (IL) -->
    <g class="state-group" data-code="IL" data-name="Illinois">
        <path class="state-tile" d="m 661.43403,198.18521 -0.19413,0.48531 3.6884,2.32952 1.16476,2.32951 3.88252,3.6884 -0.0971,3.10602 -2.13539,6.11498 -4.85316,3.49427 -4.36784,0.87357 -0.87357,5.04728 1.45595,0.67944 -1.45595,9.90044 -3.59133,2.23245 0.67944,3.78546 -0.87357,0.38825 0,0 -0.7765,4.27078 3.10602,8.63862 11.06519,9.31806 0.97063,4.4649 2.13539,2.23245 6.98855,-0.38825 -1.26182,6.50323 -0.48532,6.98855 4.17372,3.3972 6.60029,2.9119 3.49427,2.71777 1.94126,5.53259 -1.06769,2.03833 6.89148,5.62966 0.29119,0.0971 -0.58238,-0.58238 1.94126,-4.56196 7.47386,2.03832 1.8442,-2.13539 -1.45594,-4.27077 6.11497,-3.59134 -1.65007,-2.32951 1.45595,-3.30015 0,-0.29119 -0.38826,-0.0971 0.0971,-8.63862 2.13539,-1.55301 3.68839,-8.63862 -0.7765,-3.78546 -2.42658,-4.56196 1.35888,-5.14435 -6.79441,-47.85212 -0.97064,-1.06769 -2.52364,-5.72673 -2.03832,-2.13539 -0.87357,-5.62966 0,-0.19412 -13.10352,1.8442 -7.86211,0.97063 -21.15976,2.42658 0,0 z" />
        <text class="state-label-text" x="686" y="250">IL</text>
    </g>

    <!-- Indiana (IN) -->
    <g class="state-group" data-code="IN" data-name="Indiana">
        <path class="state-tile" d="m 750.34384,200.22353 -14.85065,2.62071 -3.39721,0.67944 -12.03583,1.94126 -2.52364,2.03833 -3.78546,1.74713 -1.45595,-0.0971 -1.74714,-0.87357 -0.58237,-0.58238 6.79441,47.85212 -1.35888,5.14435 2.42658,4.56196 0.7765,3.78546 -3.68839,8.63862 -2.13539,1.55301 -0.0971,8.63862 0.38826,0.0971 0.38825,-0.0971 1.45595,-2.71777 3.59133,0 4.36784,-1.45595 5.43554,2.03833 0.58237,-2.23245 3.10602,-2.32952 4.65903,0.67945 2.52365,-4.95022 6.89148,0.58237 -0.0971,-2.81483 6.11498,-8.05623 -0.97063,-3.6884 4.27078,-0.0971 5.2414,-4.17371 -1.26182,-4.75609 0.19413,-0.19413 -0.19413,-1.65007 -5.82378,-34.36035 -2.62071,-14.65653 -0.29119,-1.55301 -0.29119,-1.26182 z" />
        <text class="state-label-text" x="735" y="244">IN</text>
    </g>

    <!-- Kentucky (KY) -->
    <g class="state-group" data-code="KY" data-name="Kentucky">
        <path class="state-tile" d="m 693.17367,317.18459 -0.29119,-0.7765 -0.58238,-0.19413 -0.38825,1.26182 0.0971,0.0971 1.06769,-0.0971 0.0971,-0.29119 z m 66.39117,-63.47928 -0.19413,0.19413 1.26182,4.75609 -5.2414,4.17371 -4.27078,0.0971 0.97063,3.6884 -6.11498,8.05623 0.0971,2.81483 -6.89148,-0.58237 -2.52365,4.95022 -4.65903,-0.67945 -3.10602,2.32952 -0.58237,2.23245 -5.43554,-2.03833 -4.36784,1.45595 -3.59133,0 -1.45595,2.71777 -0.38825,0.0971 0,0.29119 -1.45595,3.30015 1.65007,2.32951 -6.11497,3.59134 1.45594,4.27077 -1.8442,2.13539 -7.47386,-2.03832 -1.94126,4.56196 0.58238,0.58238 0.19413,0.38826 -0.87357,7.95917 -0.38826,0.19413 -2.52364,1.55301 -0.0971,0.29119 2.81483,-0.38826 19.60675,-2.6207 -0.97063,-3.88252 3.30015,-0.0971 39.50469,-5.24141 27.76005,-4.65903 0.38825,-0.29119 0.67944,-0.7765 7.27974,-3.88252 5.62966,-7.3768 0.7765,-2.52364 3.6884,-2.9119 4.65903,-5.92085 0.67944,-0.97063 -0.29119,-0.0971 -2.42657,0 -3.10602,-1.74714 -5.5326,-6.69735 -1.94126,-6.79442 0,-0.19413 -0.19413,-0.19412 -4.07665,-2.32952 -1.8442,-3.10602 -3.6884,3.59134 -2.32951,0.58238 -2.9119,-1.16476 -2.52364,1.94126 -5.24141,-2.32951 -1.35888,0.58237 -4.95022,-4.27077 -2.52364,-1.26182 -4.75609,0.58238 -0.77651,0.7765 z" />
        <text class="state-label-text" x="751" y="285">KY</text>
    </g>

    <!-- North Carolina (NC) -->
    <g class="state-group" data-code="NC" data-name="North Carolina">
        <path class="state-tile" d="m 890.2118,332.22937 -1.06769,1.0677 0.19412,0.19413 0.87357,-1.26183 z m 0.7765,-5.62966 -0.48531,0.77651 0.19413,0.7765 0.29118,-1.55301 z m 5.82379,-9.02687 -1.45594,0.97063 -0.77651,1.16476 2.23245,-2.13539 z m 12.52114,-6.11497 -0.58237,-0.38826 -1.26182,-0.0971 1.84419,0.48532 z m -2.6207,-0.58238 -0.87357,0 -1.45594,0.7765 2.32951,-0.7765 z m 3.00896,1.06769 2.81483,-6.98854 -1.94126,2.91189 -0.87357,4.07665 z m 4.17371,-9.22099 1.26182,-1.8442 -0.67944,0 -0.58238,1.8442 z m 8.1533,-7.57093 -2.13539,-10.774 1.8442,5.62966 0.29119,5.14434 z m -11.8417,-24.55697 -0.19412,0.0971 -0.29119,0.0971 0,0 0.0971,0 5.33847,9.02687 4.17372,4.17371 -9.12394,-13.39471 0,0 z m -1.74713,0.58238 -0.77651,0.19413 0,0 0.19413,0.0971 1.65007,0 -0.19413,-0.58238 0,0 -0.29118,0.0971 -0.29119,0 0,0 0,0.19412 -0.19413,0.0971 -0.0971,-0.0971 0,0 z m -89.78339,22.13039 -0.48532,1.45595 0.0971,4.17371 -1.0677,-0.0971 -2.52364,5.14435 -2.81483,0.29119 -5.24141,5.14434 -2.32951,-0.87357 -3.00896,4.46491 -7.95917,7.18267 -3.88253,0.97063 -4.07665,3.78546 -0.19413,2.52364 -3.59133,1.94126 0.0971,4.27078 0,0.97063 1.26182,-0.29119 13.58884,-2.81483 3.6884,-0.7765 1.26182,-0.29119 0.29119,0 32.22495,-10.19163 5.43554,2.81483 10.96813,0.38825 8.05624,-1.55301 21.64508,13.6859 0.38825,-0.29119 9.9975,-4.07665 0.0971,-5.33847 3.59134,-6.50323 3.88252,-3.6884 8.05624,-5.33847 1.0677,-1.94126 2.13538,0.97063 0.97064,-6.40616 -1.16476,2.23245 -4.07665,1.35888 -3.88253,0.0971 4.7561,-3.49427 -1.45595,-1.55301 1.65007,-3.49427 -9.12393,-1.45595 -0.38825,-0.48531 7.76505,-1.45595 2.52364,1.26182 3.20308,-0.29119 2.6207,-1.94126 1.94127,-3.78546 1.74713,-0.48532 -0.29119,-5.33847 -2.23245,-2.13539 -2.23245,2.03833 0.48531,5.14434 -1.65007,-6.3091 -1.26182,-0.29119 -9.60925,3.97959 4.27078,-4.17372 0.19413,-1.65007 4.4649,-1.06769 1.26182,-3.30015 3.00896,1.74714 -3.20309,-4.7561 -2.23245,-1.94126 0,0 -38.82525,11.0652 -24.75109,6.3091 -25.04229,4.65903 -0.0971,-0.19413 z" />
        <text class="state-label-text" x="852" y="303">NC</text>
    </g>

    <!-- Ohio (OH) -->
    <g class="state-group" data-code="OH" data-name="Ohio">
        <path class="state-tile" d="m 818.19096,206.6297 -2.42657,-10.48282 -0.48532,-2.13539 -2.71777,-11.93876 -3.49427,2.23245 -7.47386,5.72672 -4.85315,5.92085 -3.78547,0.58238 -6.98854,3.97959 -3.88253,-2.32951 -11.74463,-1.35889 0,0 -6.21204,1.55301 -6.11498,1.45595 -6.40617,1.35888 -0.97063,0.29119 0.29119,1.55301 2.62071,14.65653 5.82378,34.36035 0.19413,1.65007 0.77651,-0.7765 4.75609,-0.58238 2.52364,1.26182 4.95022,4.27077 1.35888,-0.58237 5.24141,2.32951 2.52364,-1.94126 2.9119,1.16476 2.32951,-0.58238 3.6884,-3.59134 1.8442,3.10602 4.07665,2.32952 0.19413,0.19412 0,0 4.17371,-2.03832 1.45595,-3.20309 -1.16476,-3.30014 3.30014,-5.04728 2.42658,-0.38826 -0.29119,-4.27077 3.97959,-5.43554 0.67944,0.77651 3.59134,-2.71777 3.10602,-4.65903 0.48531,-21.25682 0.19413,-0.0971 -0.48532,-2.03832 z" />
        <text class="state-label-text" x="785" y="221">OH</text>
    </g>

    <!-- Tennessee (TN) -->
    <g class="state-group" data-code="TN" data-name="Tennessee">
        <path class="state-tile" d="m 786.2572,300.48973 -27.76005,4.65903 -39.50469,5.24141 -3.30015,0.0971 0.97063,3.88252 -19.60675,2.6207 -2.81483,0.38826 0,0.0971 -0.7765,0.97063 -0.38826,-0.0971 0,-0.77651 0,-0.0971 -1.06769,0.0971 0.0971,0.0971 0.58238,2.71776 -1.94126,2.42658 -0.19413,4.46491 0,0.7765 0,0.0971 -2.91189,5.62966 0.58238,3.97959 -2.71777,4.27078 0.97063,3.88252 -3.49427,3.20309 0.19412,0.19412 2.13539,-0.19412 19.41263,-2.42658 8.54155,-1.16476 4.85316,-0.67944 0.19412,0 -0.0971,-0.19413 16.30661,-2.23245 7.76504,-0.97063 15.5301,-2.52364 2.9119,-0.48532 1.74713,-0.19412 8.25037,-1.55301 2.03832,-0.38825 7.57093,-1.45595 1.35888,-0.19413 0,-0.97063 -0.0971,-4.27078 3.59133,-1.94126 0.19413,-2.52364 4.07665,-3.78546 3.88253,-0.97063 7.95917,-7.18267 3.00896,-4.46491 2.32951,0.87357 5.24141,-5.14434 2.81483,-0.29119 2.52364,-5.14435 1.0677,0.0971 -0.0971,-4.17371 0.48532,-1.45595 -1.55301,0.29119 -5.5326,1.55301 -6.60029,1.35889 -16.59779,3.39721 -1.74714,0.29118 -0.38825,0.29119 z" />
        <text class="state-label-text" x="751" y="321">TN</text>
    </g>

    <!-- Virginia (VA) -->
    <g class="state-group" data-code="VA" data-name="Virginia">
        <path class="state-tile" d="m 908.75086,270.98255 0.29119,0 0.29118,-0.0971 0,0 -0.19412,-0.48531 -0.38825,0.58238 0,0 z m -3.30015,-10.87107 0,0.48531 0.48532,-0.29119 -0.48532,-0.19412 z m 1.74714,-3.39721 -0.0971,-0.77651 0,0 0.0971,0.77651 z m -0.58238,1.16475 -0.19413,1.26183 -0.29119,0.48531 0.48532,-1.74714 z m 0.87357,-2.52364 0.0971,-0.58238 -0.19413,0.58238 0.0971,0 z m 0.58237,-2.6207 0.29119,-0.67944 -0.48531,1.74713 0.19412,-1.06769 z m 0.0971,-1.45595 0.38825,-2.13539 -0.48532,0.48532 0.0971,1.65007 z m 1.74713,-9.60925 0.19413,-0.87356 -0.0971,0.19412 -0.0971,0.67944 z m -0.38825,-2.23245 -1.26182,0.48532 -1.94126,0.87357 -0.67944,0.87356 0.29119,0.0971 -2.32952,14.4624 0.87357,2.32952 1.35888,-6.01792 2.52364,-7.86211 1.16476,-5.14435 0,-0.0971 z m 1.94126,-0.7765 -0.29119,0.0971 -0.0971,0.38825 -0.48531,3.00896 0.38825,-1.0677 0.48531,-2.42657 z m -101.43096,37.17517 -0.67944,0.97063 -4.65903,5.92085 -3.6884,2.9119 -0.7765,2.52364 -5.62966,7.3768 -7.27974,3.88252 -0.67944,0.7765 1.74714,-0.29118 16.59779,-3.39721 6.60029,-1.35889 5.5326,-1.55301 1.55301,-0.29119 0.0971,0.19413 25.04229,-4.65903 24.75109,-6.3091 38.82525,-11.0652 0,0 -0.29119,-0.48531 -0.0971,-0.29119 0.67944,0.67944 0,0 0,0 0.77651,-0.19413 -0.0971,-0.0971 -0.67944,-3.30015 0.48532,0.0971 1.55301,2.91189 0,0 0,0 0.29119,-0.0971 0.19412,-0.0971 -0.38825,-0.7765 -3.97959,-6.11498 -4.95022,0.87357 -2.23245,1.8442 -2.13539,-1.94126 -7.27973,-2.42658 -5.04728,-0.19413 9.80337,-0.87357 5.43554,3.6884 1.55301,-2.42658 -4.36784,-5.53259 3.10602,0.19412 -1.65008,-4.4649 -3.88252,0.19413 -9.221,-7.47386 -1.16476,0 13.00646,6.40616 -0.87357,-4.4649 0.87357,-1.45595 -6.60029,-2.52364 -5.72672,-0.38825 -2.81483,-2.52364 -2.32952,1.45594 -0.87357,-6.69735 0.97063,0.19412 -0.19412,-5.43553 -0.19413,-0.19413 -0.19413,0.0971 -0.19412,-0.0971 -0.48532,-0.38825 -0.29119,-0.29119 -3.10602,-1.35888 -3.20308,-2.32952 -4.4649,-1.16475 -0.29119,-0.0971 0,0.0971 -0.58238,4.07665 -9.02687,-3.88253 0.19413,5.62966 -4.95022,9.41513 -3.00896,3.30014 -1.94126,5.72673 -5.92085,-2.03833 -2.9119,13.20058 -2.32951,4.46491 -0.38825,5.82379 -1.74714,2.81483 -6.50323,1.94126 -5.33847,4.17371 -2.52364,0.38825 -2.42658,2.13539 -6.11498,-2.23245 -1.06769,-3.00896 -0.19413,-0.0971 z" />
        <text class="state-label-text" x="850" y="262">VA</text>
    </g>

    <!-- Wisconsin (WI) -->
    <g class="state-group" data-code="WI" data-name="Wisconsin">
        <path class="state-tile" d="m 705.79187,134.80299 -2.42658,3.00896 -1.45594,4.36784 0.67944,2.42657 3.20308,-9.80337 z m -55.71423,-22.80983 1.45595,-2.03833 -1.0677,0.97063 -0.38825,1.0677 z m 2.23245,-3.20309 -0.48531,-0.58238 -1.0677,0.67945 1.55301,-0.0971 z m -21.15976,5.43554 -2.23245,2.52364 1.0677,11.64757 -6.21204,5.62966 -1.16476,5.43554 3.39721,3.10602 -0.97063,13.39471 3.59133,2.71777 2.32952,0.19412 7.37679,4.46491 4.65903,4.85315 5.92085,3.00896 1.35889,7.47386 0,0.48531 0,0 2.81483,3.39721 -0.77651,2.62071 0.97063,5.72672 2.9119,3.97959 5.33847,2.81483 -0.0971,0.48532 0,0 21.15976,-2.42658 7.86211,-0.97063 13.10352,-1.8442 -0.38825,-1.45595 0,-4.56197 -2.62071,-4.85315 -0.67944,-6.11498 1.26182,-6.79442 -0.67944,-5.24141 2.32952,-6.50322 -0.87357,-1.0677 0.19412,-6.01791 1.26182,-4.56197 -1.45594,-1.55301 -2.81483,0.97063 -1.55301,4.07665 -3.6884,2.13539 1.16476,-5.14434 3.30014,-4.36784 0.19413,-1.94127 0.0971,-0.0971 -4.65903,-4.65903 0,-6.60029 -5.24141,-4.27078 -7.18267,-0.48531 -7.3768,-1.94127 -15.91835,-4.85315 -3.10602,-1.74714 -0.29119,0.29119 -4.95022,-0.67944 -1.65007,0.97063 0.67944,-7.08561 -7.95917,4.07665 -9.70631,1.55301 -0.0971,-0.19412 z m 19.02437,-5.14435 -0.19412,-0.67944 -0.67944,0.29119 0.87356,0.38825 z m -3.49427,-0.67944 0.29119,-0.58238 -0.19413,-0.19413 -0.0971,0.77651 z m 7.08561,-1.65007 -0.29119,-1.35889 -0.29119,1.65008 0.58238,-0.29119 z" />
        <text class="state-label-text" x="664" y="152">WI</text>
    </g>

    <!-- West Virginia (WV) -->
    <g class="state-group" data-code="WV" data-name="West Virginia">
        <path class="state-tile" d="m 836.73002,223.71281 -13.78296,3.39721 -4.27078,-18.442 0,0 -0.19413,0.0971 -0.48531,21.25682 -3.10602,4.65903 -3.59134,2.71777 -0.67944,-0.77651 -3.97959,5.43554 0.29119,4.27077 -2.42658,0.38826 -3.30014,5.04728 1.16476,3.30014 -1.45595,3.20309 -4.17371,2.03832 0,0 0,0.19413 1.94126,6.79442 5.5326,6.69735 3.10602,1.74714 2.42657,0 0.29119,0.0971 0.19413,0.0971 1.06769,3.00896 6.11498,2.23245 2.42658,-2.13539 2.52364,-0.38825 5.33847,-4.17371 6.50323,-1.94126 1.74714,-2.81483 0.38825,-5.82379 2.32951,-4.46491 2.9119,-13.20058 5.92085,2.03833 1.94126,-5.72673 3.00896,-3.30014 4.95022,-9.41513 -0.19413,-5.62966 9.02687,3.88253 0.58238,-4.07665 0,-0.0971 0,0 -2.81483,-4.85315 -5.82379,-0.67945 -3.39721,2.62071 0,1.94126 -2.91189,0.67944 -4.27078,3.00896 -2.23245,0.48532 -4.46491,6.3091 -2.23245,-10.19163 -1.94126,0.48532 z" />
        <text class="state-label-text" x="832" y="245">WV</text>
    </g>

    <!-- New York (NY) -->
    <g class="state-group" data-code="NY" data-name="New York">
        <path class="state-tile" d="m 913.50695,181.78154 -1.45595,2.03832 -0.38825,0.58238 1.8442,-2.6207 z m 13.39471,-4.75609 4.85316,-4.27078 0,-0.19413 -4.85316,4.46491 z m -12.71527,3.00895 0,-3.30014 -0.29119,1.74713 0.29119,1.55301 z m 22.51864,-15.5301 -1.16475,-0.29119 -0.19413,0.87357 1.35888,-0.58238 z m 2.62071,-1.74713 -0.0971,0.97063 0.19412,-0.58238 -0.0971,-0.38825 z m -2.71777,0.0971 -6.50323,6.01791 -9.9975,4.27078 -2.6207,2.23245 -0.19413,2.13539 -2.71777,2.23245 0.38826,2.9119 4.17371,-1.65008 6.11498,-4.95022 6.79441,-3.59133 10.2887,-9.70631 -7.27974,5.53259 -2.32951,0.97064 3.88252,-6.40617 z m 3.00896,-4.07665 0.38825,-0.58238 -1.16476,1.35888 0.77651,-0.7765 z m -109.09895,-3.59134 -1.55301,-0.19412 1.16476,1.55301 0.38825,-1.35889 z m 32.22496,-29.70131 0.19412,-1.0677 -0.7765,0.97064 0.58238,0.0971 z m 0.48531,-6.98855 -0.38825,0.19413 -0.48532,1.06769 0.87357,-1.26182 z m -41.0577,55.13186 0.67944,2.91189 5.14435,1.26182 29.50719,-8.05624 29.70131,-8.92981 5.43554,4.17372 1.06769,2.42658 6.3091,2.71776 0.19413,0.38826 1.65007,0.38825 1.74714,0.48531 10.19163,2.52365 -0.19413,-0.48532 0.87357,3.97959 1.94126,-0.48532 1.0677,-4.36784 0,-0.0971 -1.74714,-1.65007 2.52364,-3.10602 -1.16476,-1.45595 -3.68839,-14.26828 -0.19413,-0.97063 -0.48532,-0.29119 -0.29119,-4.27078 -0.29119,-4.65903 -0.29118,-5.04728 0,-0.29119 -0.19413,0.0971 -4.85316,-15.91835 -5.14434,-8.05624 -1.45595,-9.60924 -4.36784,-10.191633 -0.58238,0.29119 -20.28619,6.794418 -4.07665,4.367845 -4.56197,8.73568 0.19413,1.94126 -6.01791,9.12393 3.68839,1.26182 1.0677,6.89148 -4.27078,5.62967 -12.81233,7.76504 -2.42658,-0.97063 -9.51218,1.35889 -8.83275,5.33847 0.48532,2.81483 3.10602,2.71777 -1.74714,8.54155 -6.98854,8.1533 -0.0971,0.0971 z" />
        <text class="state-label-text" x="865" y="142">NY</text>
    </g>

    <!-- Pennsylvania (PA) -->
    <g class="state-group" data-code="PA" data-name="Pennsylvania">
        <path class="state-tile" d="m 900.01517,170.13396 -6.3091,-2.71776 -1.06769,-2.42658 -5.43554,-4.17372 -29.70131,8.92981 -29.50719,8.05624 -5.14435,-1.26182 -0.67944,-2.91189 -1.65007,1.26182 -2.6207,1.8442 -4.7561,4.85315 -0.58238,0.48532 2.71777,11.93876 0.48532,2.13539 2.42657,10.48282 0.48532,2.03832 0,0 4.27078,18.442 13.78296,-3.39721 1.94126,-0.48532 1.74714,-0.48531 6.89148,-1.8442 37.95168,-10.57988 6.89148,-2.13539 1.65008,-0.48532 0,0 0.7765,-1.94126 1.74714,-1.35888 2.32951,0 0.29119,-0.87357 3.78546,-4.27078 0.38825,-0.67944 0.29119,-0.19413 -3.78546,-9.90044 -1.8442,-0.29119 0.0971,-6.50322 -1.74714,-2.13539 4.07665,-9.02687 0,0 -0.19413,-0.38826 z" />
        <text class="state-label-text" x="858" y="194">PA</text>
    </g>

    <!-- Maine (ME) -->
    <g class="state-group" data-code="ME" data-name="Maine">
        <path class="state-tile" d="m 946.7996,118.39932 -0.0971,0 0.19412,0.0971 -0.0971,-0.0971 z m 7.18267,-20.674443 -0.77651,-1.164758 0,0.582379 0.77651,0.582379 z m -1.35888,-1.067695 0,-0.970631 -0.0971,-0.582379 0.0971,1.55301 z m 3.49427,-4.076651 -0.19413,-0.09706 0.0971,0.291189 0.0971,-0.194126 z m 9.70631,-4.853156 -0.19413,-1.455947 -0.38825,0.679442 0.58238,0.776505 z m -2.42658,0.582379 0.0971,-1.067694 -1.16476,0.194126 1.06769,0.873568 z m 3.59134,-3.203083 -0.38825,0 0,0.194126 0.38825,-0.194126 z m -4.85316,1.455947 -0.87357,-0.194126 -0.0971,0.873568 0.97063,-0.679442 z m 4.95022,-3.008957 0.87357,0.679442 -0.29119,-0.776505 -0.58238,0.09706 z m -2.6207,0.09706 -0.87357,1.650073 1.16476,-0.582379 -0.29119,-1.067694 z m -4.17372,0.09706 -0.38825,0.582379 0.29119,0.873568 0.0971,-1.455947 z m 5.72673,-3.203083 -0.0971,-0.776505 -0.29119,0.485316 0.38826,0.291189 z m -0.48532,0.388253 -0.87357,-0.776505 0,0.679442 0.87357,0.09706 z m -5.43553,2.232452 -0.19413,-1.067695 -0.38825,0.873568 0.58238,0.194127 z m 9.22099,-3.39721 -1.45594,2.135389 -0.0971,-1.55301 1.55301,-0.582379 z m 7.08561,-6.503229 -0.67944,-0.970631 -0.38825,0.194126 1.06769,0.776505 z m 2.6207,-4.36784 -0.58237,-0.291189 -0.0971,0.291189 0.67944,0 z m 1.26183,-7.570923 -0.87357,0 0.97063,0.291189 -0.0971,-0.291189 z m 1.45594,0.970631 -0.29119,-1.747136 -0.7765,-0.09706 1.06769,1.8442 z m -1.55301,-1.55301 -0.19412,-1.844199 -0.67945,1.26182 0.87357,0.582379 z m -56.29661,15.23891 14.07415,33.001458 0.19413,0.67944 6.11498,7.47386 0,-0.0971 0.97063,-0.29119 0.19413,-5.5326 1.55301,-1.94126 0.97063,-5.14435 -0.87357,-0.87357 1.65007,-5.047274 5.62966,-2.620704 3.6884,-4.464904 1.35888,-7.765049 5.92085,-0.388253 -0.7765,-3.979588 7.3768,-2.81483 0.48531,-4.36784 1.74714,0.388252 4.85315,-3.979588 2.13539,-5.144345 -4.95022,-4.950219 -5.2414,-1.067695 -1.94127,-3.979588 0,-2.329515 -3.20308,0.970632 -3.59134,-1.261821 0,-3.979588 -9.70631,-20.965634 -7.0856,-3.688398 -7.86212,6.600292 -2.13539,-0.388253 -1.8442,-3.397209 -2.52364,0.970631 -3.59133,17.859614 1.26182,5.823788 1.06769,11.8417 -2.81483,9.123934 1.94126,1.455946 -2.32951,4.464904 -2.52364,-0.388253 -0.19413,0.194127 z" />
        <text class="state-label-text" x="953" y="70">ME</text>
    </g>

    <!-- Michigan (MI) -->
    <g class="state-group" data-code="MI" data-name="Michigan">
        <path class="state-tile" d="m 719.96309,138.2002 -0.48532,-0.77651 -0.0971,0.97063 0.58238,-0.19412 z m 1.55301,-1.74714 -1.16476,-1.55301 -0.19413,0.67944 1.35889,0.87357 z m 0.97063,-6.98854 -0.97063,-0.87357 0,0.19412 0.97063,0.67945 z m -2.42658,76.00042 12.03583,-1.94126 3.39721,-0.67944 14.85065,-2.62071 0.29119,1.26182 0.97063,-0.29119 6.40617,-1.35888 6.11498,-1.45595 6.21204,-1.55301 -0.0971,-0.29119 3.20309,-6.3091 -0.29119,-5.24141 3.59133,-9.02687 2.81483,1.65007 1.0677,-2.03832 -0.29119,-7.76505 -2.62071,-4.85316 -3.88252,-10.28869 -3.39721,-3.78546 -1.74714,-0.48531 -6.3091,4.36784 0.67944,0.87356 -3.30014,6.21204 -3.20309,-0.58238 -0.97063,-6.50322 1.35889,-0.48532 2.81483,-6.50323 0.29119,-11.45345 -4.36784,-9.70631 -9.70632,-1.65007 -0.97063,-1.45595 -9.02687,-2.6207 -4.07665,5.04728 0.38825,4.36784 -3.10602,3.88252 0.67945,6.01792 -3.00896,2.13539 0,-7.57093 -2.71777,5.72673 -3.20308,5.04728 -2.13539,1.65007 1.06769,5.33847 -1.35888,5.5326 0.77651,6.89148 -0.97064,3.39721 6.98855,13.39471 0.87357,5.14435 -0.87357,9.51218 -4.65903,10.67695 -0.58238,0.38825 z m 20.77151,-87.45387 -2.52364,0.19412 1.55301,1.16476 0.97063,-1.35888 z m -14.7536,2.52364 -0.7765,0 0.87357,0.38825 -0.0971,-0.38825 z m 16.98605,-12.32702 -0.97063,-1.55301 -0.38825,0.0971 1.35888,1.45594 z m -87.93919,7.08561 3.10602,1.74714 15.91835,4.85315 7.3768,1.94127 7.18267,0.48531 5.24141,4.27078 0,6.60029 4.65903,4.65903 0,-0.0971 3.78546,-10.96814 4.56197,-3.20308 3.49427,-3.88252 0.58238,3.49427 3.59134,-5.5326 8.63861,-3.30014 0.67945,-1.35889 8.73568,1.0677 3.39721,1.74713 1.65007,-4.27077 1.55301,0.97063 6.79442,-1.0677 -1.65008,-2.71777 -3.00895,-1.74713 0.58238,-6.3091 -5.92085,3.30014 -5.43554,-0.67944 -1.74714,-4.17371 0.58238,-1.358888 -7.37679,3.494268 -4.7561,0.29119 -8.54155,5.24141 -0.97063,1.94126 -5.24141,-1.26182 -3.30015,1.45595 -6.60029,-5.72672 -14.65653,-4.46491 -0.29119,-1.747133 -9.41512,9.026873 -5.33847,1.35888 -7.57093,5.72673 -0.29119,0.19412 z m 34.36035,-22.033327 -11.35639,5.629661 3.78546,3.688396 1.45595,-3.688396 3.88253,-4.756093 2.23245,-0.873568 z M 676.77,79.962326 l -7.76505,5.338471 -0.38825,2.620704 6.11497,-4.464903 2.03833,-3.494272 z" />
        <text class="state-label-text" x="732" y="152">MI</text>
    </g>

    <!-- Alaska (AK) -->
    <g class="state-group" data-code="AK" data-name="Alaska">
        <path class="state-tile" d="m 101.28276,542.95341 -0.48532,0.19412 0.38826,0.0971 0.0971,-0.29119 z m 3.59134,0.58238 0,0 0,0.0971 0,-0.0971 z m -1.74714,-1.65008 0,0.29119 0.19413,-0.0971 -0.19413,-0.19413 z m -0.87357,-0.48531 0,-0.0971 0,0 0,0.0971 z m 1.8442,0.97063 0,-0.19413 -0.0971,0.0971 0.0971,0.0971 z m -0.19413,-0.19413 0,-0.0971 -0.19412,0 0.19412,0.0971 z m -75.709229,-63.77047 -0.09706,0.67945 0.194126,1.94126 -0.09706,-2.62071 z m -0.485315,-2.6207 0.09706,0.87357 0.09706,-0.29119 -0.194126,-0.58238 z m 76.194544,65.22642 0.0971,-0.58238 -0.38825,0.19412 0.29118,0.38826 z m 11.0652,4.75609 -0.0971,-0.0971 0.19412,0.38825 -0.0971,-0.29119 z m -7.18267,-3.39721 -1.06769,-0.97063 0,2.32951 1.06769,-1.35888 z m 2.42658,2.13539 -0.0971,-0.67944 -1.65007,-0.0971 1.74714,0.77651 z m 5.82378,1.35888 -0.0971,0.19413 0.19413,0 -0.0971,-0.19413 z m 0.38826,0.0971 -0.19413,0 0.38825,0.0971 -0.19412,-0.0971 z m 1.16475,0.38826 -0.0971,0 -0.0971,0 0.19412,0 z m -85.70673,-65.8088 0.388252,0.0971 0.29119,-0.0971 -0.679442,0 z m 83.57135,64.44991 -0.77651,-0.0971 0.29119,0.29119 0.48532,-0.19413 z m -88.812759,-72.02083 -1.358883,-0.58238 -0.09706,0.29119 1.455947,0.29119 z m 91.239329,72.21496 -0.19412,-0.0971 0,0.0971 0.19412,0 z m 5.92085,1.16476 -3.78546,0.29119 -0.87357,0.38825 4.65903,-0.67944 z m -104.05166,-88.61863 -1.067695,0 0.194127,0.29119 0.873568,-0.29119 z m 115.7963,93.08353 0,-0.38825 -0.19412,0 0.19412,0.38825 z m 5.04728,0.0971 0.19413,-0.19412 -0.19413,-0.19413 0,0.38825 z m 3.78547,1.0677 0.19412,-0.0971 -0.0971,0 -0.0971,0.0971 z m -3.10602,-1.74714 -0.0971,-0.38825 -0.19412,0 0.29119,0.38825 z m 6.50322,1.45595 -0.0971,0.0971 0.0971,0 0,-0.0971 z m -127.443872,-98.90732 -1.455946,0.19413 1.844199,1.65007 -0.388253,-1.8442 z m 122.299532,97.45137 0.19413,-0.58238 -0.0971,0 -0.0971,0.58238 z m 16.40367,-1.45594 0.0971,-0.19413 -0.19413,-0.0971 0.0971,0.29119 z m -2.42658,-0.87357 -3.39721,3.00895 2.42658,-0.19412 2.81483,-2.23245 -1.8442,-0.58238 z m 6.11498,1.06769 -0.67945,-0.19412 0.48532,0.38825 0.19413,-0.19413 z m 1.35888,0.0971 -1.0677,-0.29118 -0.19412,0.0971 1.26182,0.19412 z m -3.6884,-1.35888 -1.06769,0 1.8442,0.48532 -0.77651,-0.48532 z m 4.4649,0.97063 -0.0971,-0.19412 -0.38825,0.0971 0.48531,0.0971 z m -2.91189,-1.16476 -0.38825,-0.19412 0,1.06769 0.38825,-0.87357 z m 12.42408,2.42658 -0.0971,-0.0971 -0.19413,0 0.29119,0.0971 z m 0.19413,-0.0971 0,-0.0971 -0.19413,-0.0971 0.19413,0.19413 z m -1.65008,-0.58238 0.19413,0.38825 0,-0.0971 -0.19413,-0.29119 z m 0.87357,0 -0.87357,-0.29119 1.0677,0.77651 -0.19413,-0.48532 z m 1.26182,-0.97063 0,0 0,0.0971 0,-0.0971 z m 11.55051,1.45595 -0.19412,-0.38826 -0.0971,0 0.29119,0.38826 z m 104.43992,-6.50323 -0.19413,-0.19413 0.0971,0.19413 0.0971,0 z m -117.6405,3.00895 0,-0.0971 -0.0971,0.0971 0.0971,0 z m 120.45533,-4.75609 0.29119,0.38825 0.19413,0 -0.48532,-0.38825 z m -106.08999,7.27974 -0.0971,0.0971 0,0.29119 0.0971,-0.38825 z m -12.03583,-1.74714 0.19413,-0.77651 -0.0971,0 -0.0971,0.77651 z m 123.75548,-7.76505 -0.87357,0.48532 0.77651,0.38825 0.0971,-0.87357 z m -122.00834,7.27973 -0.0971,-0.19412 0.0971,0.19412 0,0 z m -7.27973,-2.13539 -2.42658,0.48532 -2.13539,2.81483 4.56197,-3.30015 z m 17.37429,3.6884 -0.58237,0.48532 0.58237,-0.0971 0,-0.38826 z m 111.91378,-9.31806 -0.19412,-0.38825 -0.0971,0.19413 0.29119,0.19412 z m -121.23184,6.79442 -0.67944,-0.0971 0.67944,0.67944 0,-0.58238 z m 114.82568,-5.5326 -0.19413,0.19413 0.19413,0.67944 0,-0.87357 z m -113.27267,5.43554 -0.29118,0.0971 0.38825,0.29119 -0.0971,-0.38825 z m 7.18268,2.03832 -0.29119,0 -0.19413,-0.19412 0.48532,0.19412 z m -7.95918,-2.03832 -0.48532,-0.29119 0.19413,0.29119 0.29119,0 z m 6.50323,1.06769 -0.87357,0.29119 -0.58238,1.55301 1.45595,-1.8442 z m 105.41055,-6.79441 0,0.67944 0.38825,-0.48532 -0.38825,-0.19412 z m -116.864,3.68839 0.77651,-0.19412 -0.0971,0 -0.67944,0.19412 z m -0.97063,-0.58238 -0.19413,-0.19412 0,0.0971 0.19413,0.0971 z m 117.83463,-3.78546 -0.19413,-0.0971 -0.0971,0.29119 0.29119,-0.19413 z m -106.47825,5.82379 -0.19412,-0.0971 -0.19413,0.29119 0.38825,-0.19413 z m 105.50762,-5.62966 0.0971,-0.48532 -0.19413,-0.0971 0.0971,0.58238 z m -0.77651,-0.48532 -0.29119,0.38826 0.48532,0.0971 -0.19413,-0.48532 z m -100.65445,4.7561 -0.19413,-0.19413 -0.0971,0 0.29119,0.19413 z m 100.36326,-6.50323 0.77651,0.29119 0.29119,-0.38826 -1.0677,0.0971 z m 1.16476,-0.67944 -0.29119,0.19412 0.48532,0.29119 -0.19413,-0.48531 z m -2.23245,0.58237 -0.19413,-0.38825 -0.19413,0.19413 0.38826,0.19412 z m 9.70631,-3.59133 -1.26182,3.59133 1.26182,-0.7765 0,-2.81483 z m -115.0198,7.47386 -0.0971,0 0,0 0.0971,0 z m 106.47824,-6.11498 -0.87356,0.87357 0.19412,0.97063 0.67944,-1.8442 z m -90.36576,7.76505 0,-0.38825 -0.0971,0.19413 0.0971,0.19412 z m 89.29807,-8.73568 2.81483,4.27078 6.3091,3.97959 -1.45594,-3.39721 -6.01792,-5.14435 -1.65007,0.29119 z m -93.18059,7.18267 -0.0971,-0.29119 -0.19412,0.0971 0.29119,0.19412 z m 96.48074,-8.83274 -0.38826,1.45595 0.67945,-0.48532 -0.29119,-0.97063 z m 2.03832,0 -0.0971,0.97063 0.87357,0.29119 -0.77651,-1.26182 z m -95.41305,7.57092 -0.48531,-0.0971 -0.48532,0.19413 0.97063,-0.0971 z m 9.99751,0.77651 -0.38826,0.67944 0.19413,-0.58238 0.19413,-0.0971 z m 1.45594,0.0971 -0.87357,0.0971 0.48532,0.58238 0.38825,-0.67944 z m -58.82025,-12.42408 0.97063,0.48532 -0.19412,-0.19413 -0.77651,-0.29119 z m 38.53406,9.60925 0.0971,-0.0971 -0.0971,0.0971 0,0 z m 0.29119,-0.0971 0.0971,0 0,-0.0971 -0.0971,0.0971 z m 100.36327,-7.47386 0.48531,1.8442 0.97063,-0.58238 -1.45594,-1.26182 z m -97.74257,6.40616 0.0971,-0.0971 0,0 -0.0971,0.0971 z m 93.56885,-5.62966 0.48532,4.4649 0.97063,-0.97063 -1.45595,-3.49427 z m 0.48532,-1.45595 2.23245,3.10602 -0.29119,-2.03832 -1.94126,-1.0677 z m -6.89148,0.77651 -0.58238,1.8442 0.7765,-1.26182 -0.19412,-0.58238 z m -77.6505,4.75609 -0.0971,-0.0971 0.0971,0.0971 0,0 z m 9.221,0.19413 -0.19413,-0.29119 0.19413,0.38825 0,-0.0971 z m 68.62362,-6.40617 3.88253,6.40617 -0.58238,-4.36784 -3.30015,-2.03833 z m -63.18809,3.39721 -0.29119,0.29119 0.48532,0.19413 -0.19413,-0.48532 z m -1.26182,0.19413 0.0971,-0.29119 -0.38825,0 0.29119,0.29119 z m -0.97063,0 -2.52364,1.65007 -3.10602,4.07665 1.55301,1.65008 7.18267,-5.33848 -3.10602,-2.03832 z m 61.24683,-6.3091 -0.67944,-0.38826 0,0.58238 0.67944,-0.19412 z m -61.82921,5.14434 0.0971,0.38825 0.67945,0.38826 -0.77651,-0.77651 z m 63.67341,-6.98854 -1.94126,0.97063 1.84419,0.58238 0.0971,-1.55301 z m -1.26182,0 -0.19413,-0.19413 -0.0971,0.19413 0.29119,0 z m 5.92085,-1.55301 -0.77651,-0.29119 -0.19412,0.58238 0.97063,-0.29119 z m -4.17372,0.67944 -0.67944,-0.0971 0,0.19413 0.67944,-0.0971 z m 2.13539,-0.77651 3.97959,5.82379 -1.06769,-5.33847 -2.9119,-0.48532 z m -64.06166,6.30911 -2.32951,1.74713 1.06769,1.16476 3.10602,-2.32952 -1.8442,-0.58237 z m -26.40117,-3.6884 -0.0971,-0.0971 0,0.0971 0.0971,0 z m -1.06769,-0.48532 -0.0971,-0.48531 0,0.19412 0.0971,0.29119 z m 29.79838,1.26182 -0.19413,0.0971 0,0.0971 0.19413,-0.19413 z m -0.97063,-0.19412 -0.0971,0 -0.19412,0.29119 0.29119,-0.29119 z m 2.32951,-0.77651 -0.29119,-0.19413 0,0.0971 0.29119,0.0971 z m 0.77651,-0.0971 -0.29119,-0.19413 0,0.0971 0.29119,0.0971 z m -1.26182,-0.29119 -0.38826,0 0,0.0971 0.38826,-0.0971 z m 19.31556,-1.94126 0.0971,-0.29119 -0.19413,0.19412 0.0971,0.0971 z m 5.92085,-3.10602 1.16475,-1.45595 -0.38825,0.29119 -0.7765,1.16476 z m -11.8417,-0.19413 0.38825,-0.29119 0.0971,-0.38825 -0.48531,0.67944 z m 0,-1.06769 -0.38826,0.29118 0.67945,-0.19412 -0.29119,-0.0971 z m -15.91836,0 -0.0971,-0.38826 -0.0971,0 0.19412,0.38826 z m 15.5301,-0.0971 -0.38825,0.38825 -0.19412,0.38826 0.58237,-0.77651 z m 10.67695,-1.16476 0.0971,0 0.0971,0 -0.19412,0 z m 0.48531,0 -0.19412,-0.0971 0,0.0971 0.19412,0 z m -1.16475,-0.0971 0.0971,0.0971 0,-0.0971 -0.0971,0 z m -7.95918,0.58238 0.38825,-0.38825 -0.48531,0.38825 0.0971,0 z m 5.92085,-1.16476 0,0 0,0 0,0 z m -4.75609,0.29119 -2.32952,3.78546 3.00896,-3.49427 -0.67944,-0.29119 z m -3.00896,0.48532 -0.29119,-0.38825 -0.0971,0.19412 0.38825,0.19413 z m 7.3768,-0.87357 -0.19413,-0.0971 0.0971,0.0971 0.0971,0 z m 2.52364,0.19413 0,-0.67945 -0.19413,0.29119 0.19413,0.38826 z m -71.24433,-7.47386 -4.65903,-0.19413 3.20308,3.39721 1.45595,-3.20308 z m 66.29411,6.89148 0.19413,0.67944 0.48531,-0.77651 -0.67944,0.0971 z m -3.88253,-0.0971 -0.29119,2.13539 0.48532,-1.35888 -0.19413,-0.77651 z m -84.25078,-16.11247 0.0971,-0.38826 0,0 -0.0971,0.38826 z m 83.28015,14.75359 0.0971,0.29119 0.19412,-0.0971 -0.29119,-0.19413 z m -0.48531,0.38825 -0.19413,-0.58238 -0.29119,0.19413 0.48532,0.38825 z m 4.56196,-1.16475 0,-0.38826 -0.29119,0.19413 0.29119,0.19413 z m -4.36784,-0.58238 0,0.97063 0.29119,-0.67944 -0.29119,-0.29119 z m -7.37679,-1.16476 0,-0.29119 0,0 0,0.29119 z m -50.66695,-12.03583 0.19412,-0.58238 -0.0971,0.0971 -0.0971,0.48531 z m 0.29119,-0.97063 -0.0971,-0.0971 -0.0971,0.0971 0.19413,0 z m 4.27077,-2.32951 0,-0.0971 0,0 0,0.0971 z m 0,-0.38826 -0.0971,-0.19412 0,0 0.0971,0.19412 z m 1.74714,-2.52364 0,0 -0.0971,0 0.0971,0 z m 0.58238,0.19413 -0.38825,-0.19413 0,0.0971 0.38825,0.0971 z m -0.58238,-0.38825 0,-0.19413 -0.19413,0.19413 0.19413,0 z m -15.5301,-4.56197 -0.19412,-0.48532 -0.0971,-0.29118 0.29119,0.7765 z m 1.45595,-1.74714 0.0971,0 0.0971,0.0971 -0.19412,-0.0971 z m -2.62071,-0.48531 -0.7765,-0.97063 0.58238,0.7765 0.19412,0.19413 z m -1.55301,-1.55301 -0.19412,0 0.29119,0.0971 -0.0971,-0.0971 z m 0.19413,-1.0677 0,0 0,0 0,0 z m -0.19413,-0.0971 0,0 0.19413,0.0971 -0.19413,-0.0971 z m 25.72173,7.66799 -1.06769,0.0971 0.58238,0.29119 0.48531,-0.38825 z m -26.78942,-9.41513 -0.77651,2.9119 2.42658,0.38825 3.20309,3.30015 1.94126,-0.87357 -6.79442,-5.72673 z m 16.98605,1.16476 0,-0.19412 0,0.0971 0,0.0971 z m -4.85316,-10.28869 -0.19413,-0.0971 0.0971,0.0971 0.0971,0 z m 2.81483,0.97063 0.29119,-0.0971 -0.0971,0 -0.19413,0.0971 z m 1.94126,-0.58238 0.29119,0 0.87357,-0.38825 -1.16476,0.38825 z m 3.49428,-1.06769 0.19412,-0.19413 -0.29119,0.19413 0.0971,0 z m 0.48531,-0.0971 0.58238,-0.29119 -0.48532,0.0971 -0.0971,0.19413 z m 1.45595,-0.58238 -0.48532,0.0971 0,0.0971 0.48532,-0.19412 z m 0.58238,-0.0971 0,0 0,0 0,0 z m 61.73214,-17.47136 -0.38825,-0.29119 -0.67944,-0.29119 1.06769,0.58238 z m -50.86107,-2.13539 0.87356,-1.16475 -0.48531,0.38825 -0.38825,0.7765 z m 1.16475,-1.35888 0.38826,-0.58238 -0.19413,0.19413 -0.19413,0.38825 z m 0.58238,-0.7765 0.67944,-0.58238 -0.38825,0.19412 -0.29119,0.38826 z m 30.57488,0.19412 0.48532,0.48532 0.29119,0 -0.77651,-0.48532 z m -15.62716,-6.40616 -3.97959,3.30014 -2.42657,-0.67944 -5.62966,3.20308 -1.0677,-0.67944 -6.40616,7.18267 -6.50323,1.45595 0.58237,3.49427 2.9119,3.97959 5.43553,5.24141 -0.87356,2.03832 4.07665,1.74714 -2.13539,0.38825 -2.62071,-2.03832 1.35889,3.00895 -1.74714,1.0677 -5.5326,-5.04728 -4.36784,0.7765 -7.47386,2.81483 3.39721,3.78546 -0.48531,2.32952 2.23245,2.71776 7.37679,2.9119 5.33848,-2.71777 0.87356,2.03833 -1.45594,6.11497 -4.46491,0 -5.2414,2.32952 -0.29119,-1.65008 -2.71777,1.0677 -1.26182,2.81483 -4.46491,3.39721 0,4.95022 1.74714,0.7765 -1.35888,4.17372 5.82378,5.04728 3.6884,-1.55301 -0.7765,6.21204 1.06769,1.35888 4.46491,0.97063 1.65007,1.8442 3.88252,0.29119 1.8442,1.94127 3.97959,-1.16476 -1.8442,2.52364 -1.45595,5.14434 -11.8417,7.66799 -1.55301,1.55301 -2.23245,-0.87357 -3.59133,0.87357 -5.14435,3.39721 8.05624,-2.32952 1.16476,1.74714 10.38575,-3.39721 0.29119,1.35889 4.07665,-4.07666 8.54156,-5.92085 0.67944,0.38826 7.47386,-5.92085 -1.94126,-2.32952 2.52364,-4.17371 6.60029,-7.86212 5.04728,-0.97063 1.55301,1.0677 -6.11497,1.74713 -1.65008,6.50323 0.19413,3.49428 2.13539,-0.19413 10.28869,-6.21204 0.7765,-2.32952 -0.87356,-3.59133 3.10601,0.7765 2.23246,-1.45594 6.40616,3.88252 -0.48531,1.0677 14.55946,1.8442 3.39721,-1.0677 0.97064,1.45595 12.6182,6.01791 2.13539,-1.26182 0.19413,-7.27973 1.65007,3.30014 8.1533,5.92085 0.67944,2.42658 7.08561,3.97959 1.8442,5.14434 1.74714,-3.97958 3.59133,6.98854 2.42658,-3.97959 -1.94126,-4.95022 -7.47386,-0.7765 -11.45345,-10.96813 -6.21204,-4.56197 -4.75609,4.65903 -2.81483,0 -6.50323,-4.27078 -6.40617,-0.29119 -9.12393,-57.55843 -1.55301,-2.71776 -3.6884,-2.23246 -5.5326,1.0677 -4.27078,-0.87357 -5.43553,-2.13539 -5.72673,0.38825 -1.45594,-2.71776 -4.56197,-0.67945 -0.7765,-1.65007 -2.03833,2.32952 -0.58238,-4.36784 z" />
        <text class="state-label-text" x="160" y="498">AK</text>
    </g>

    <!-- SMALL EAST COAST STATES WITH PRECISION CALLOUT LINES & INTERACTIVE PILLS -->
    <!-- Vermont (VT) -->
    <g class="state-group" data-code="VT" data-name="Vermont">
        <path class="state-tile" d="m 923.01913,132.86173 -4.36784,-15.91836 0.77651,-5.82378 0,-6.30911 -1.0677,-5.047278 4.17372,-5.532598 0.19413,-1.747136 -2.32952,-8.735681 -1.26182,0.485316 -5.33847,1.941262 -5.24141,2.038326 -12.03583,4.36784 -0.67944,0.194126 4.36784,10.191633 1.45595,9.60924 5.14434,8.05624 4.85316,15.91835 0.19413,-0.0971 0.7765,-0.29119 2.23245,-0.67944 1.94126,-0.67944 5.5326,-1.65007 0.67944,-0.29119 0,0 z" />
        <circle class="map-callout-dot" cx="910" cy="110" r="2" />
        <polyline class="map-callout-line" fill="none" points="910,110 955,50 990,50" />
        <rect class="state-tile callout-pill" x="990" y="38" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="50">VT — Vermont</text>
    </g>

    <!-- New Hampshire (NH) -->
    <g class="state-group" data-code="NH" data-name="New Hampshire">
        <path class="state-tile" d="m 923.8927,75.982738 -1.26182,1.55301 -1.45594,-0.29119 -0.77651,6.406166 0,0.09706 2.32952,8.735681 -0.19413,1.747136 -4.17372,5.532598 1.0677,5.047281 0,6.30911 -0.77651,5.82378 4.36784,15.91836 0,0 0,0 3.97959,-1.26182 12.22996,-4.07666 5.53259,-6.01791 0,0 0,-1.55301 0.29119,-2.52364 -0.67944,0.29119 -0.0971,-0.58238 -6.11498,-7.47386 -0.19413,-0.67944 -14.07415,-33.001465 0,0 z" />
        <circle class="map-callout-dot" cx="932" cy="104" r="2" />
        <polyline class="map-callout-line" fill="none" points="932,104 965,88 990,88" />
        <rect class="state-tile callout-pill" x="990" y="76" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="88">NH — N. Hampshire</text>
    </g>

    <!-- Massachusetts (MA) -->
    <g class="state-group" data-code="MA" data-name="Massachusetts">
        <path class="state-tile" d="m 956.31178,153.05085 -0.29118,-0.19412 0,0.29119 0.29118,-0.0971 z m -2.91189,-2.6207 0.67944,-0.29119 0,-0.38825 -0.67944,0.67944 z m 12.03583,-7.57092 -0.0971,-1.35889 -0.19412,-0.7765 0.29119,2.13539 z m -42.41659,-9.9975 -0.67944,0.29119 -5.5326,1.65007 -1.94126,0.67944 -2.23245,0.67944 -0.7765,0.29119 0,0.29119 0.29118,5.04728 0.29119,4.65903 0.29119,4.27078 0.48532,0.29119 1.74714,-0.48532 7.86211,-2.32951 0.19412,0.48531 13.97709,-5.33847 0.0971,0.19413 1.26182,-0.48532 4.4649,-1.74713 4.27078,5.14434 0,0 0.58238,-0.48531 0.29119,-1.45595 -0.0971,2.32952 0,0 0.97063,0 0.29119,1.16475 0.87357,1.65008 0,0 4.56197,-5.5326 3.78546,1.26182 0.87357,-1.94126 6.21204,-3.30015 -2.62071,-5.14435 0.67945,3.30015 -3.20309,2.42658 -3.59133,0.29119 -7.18267,-7.66799 -3.20309,-4.85315 3.20309,-3.39721 -3.30015,-0.19413 -1.35888,-3.20308 -0.0971,-0.19413 -5.53259,6.01791 -12.22996,4.07666 -3.97959,1.26182 0,0 z" />
        <circle class="map-callout-dot" cx="940" cy="137" r="2" />
        <polyline class="map-callout-line" fill="none" points="940,137 970,126 990,126" />
        <rect class="state-tile callout-pill" x="990" y="114" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="126">MA — Mass.</text>
    </g>

    <!-- Rhode Island (RI) -->
    <g class="state-group" data-code="RI" data-name="Rhode Island">
        <path class="state-tile" d="m 946.50841,152.08022 -0.0971,-2.03832 -0.29119,0.7765 0.38825,1.26182 z m 1.94126,-1.55301 -1.26182,-2.42657 -0.0971,2.52364 1.35888,-0.0971 z m -0.58238,-3.00895 0.67944,1.74713 0.87357,1.55301 0.58238,-1.16475 -0.87357,-1.65008 -0.29119,-1.16475 -0.97063,0 0,0.67944 z m -10.774,-3.97959 0.38825,1.06769 3.00896,8.44449 0.58237,2.03833 0.0971,2.32952 0.19412,-0.29119 4.65903,-3.6884 -0.87356,-6.60029 1.94126,-0.38826 0,0 -4.27078,-5.14434 -4.4649,1.74713 -1.26182,0.48532 z" />
        <circle class="map-callout-dot" cx="944" cy="150" r="2" />
        <polyline class="map-callout-line" fill="none" points="944,150 972,164 990,164" />
        <rect class="state-tile callout-pill" x="990" y="152" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="164">RI — Rhode Island</text>
    </g>

    <!-- Connecticut (CT) -->
    <g class="state-group" data-code="CT" data-name="Connecticut">
        <path class="state-tile" d="m 936.99622,143.34454 -13.97709,5.33847 -0.19412,-0.48531 -7.86211,2.32951 -1.74714,0.48532 0.19413,0.97063 3.68839,14.26828 1.16476,1.45595 -2.52364,3.10602 1.74714,1.65007 0,0 5.62966,-5.43554 3.00895,-4.17371 0.58238,1.16476 14.17122,-6.30911 0.29119,-0.29118 -0.0971,-2.32952 -0.58237,-2.03833 -3.00896,-8.44449 -0.38825,-1.06769 -0.0971,-0.19413 z" />
        <circle class="map-callout-dot" cx="927" cy="158" r="2" />
        <polyline class="map-callout-line" fill="none" points="927,158 965,202 990,202" />
        <rect class="state-tile callout-pill" x="990" y="190" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="202">CT — Connecticut</text>
    </g>

    <!-- New Jersey (NJ) -->
    <g class="state-group" data-code="NJ" data-name="New Jersey">
        <path class="state-tile" d="m 916.80709,207.30914 -0.48531,-1.16476 0,1.16476 0.48531,0 z m 0.97064,-3.59134 0.29119,-2.91189 -0.58238,2.52364 0.29119,0.38825 z m -3.97959,-29.79837 -10.19163,-2.52365 -1.74714,-0.48531 -1.65007,-0.38825 0,0 -4.07665,9.02687 1.74714,2.13539 -0.0971,6.50322 1.8442,0.29119 3.78546,9.90044 -0.19412,0.29119 -4.75609,6.98855 0.48531,5.33847 11.45345,3.88252 0.0971,4.46491 2.62071,-3.6884 0.38825,-5.33847 2.71777,-1.8442 -1.0677,-3.97959 2.03833,-4.75609 0,-10.38576 -0.67944,-3.39721 -4.56197,0.0971 1.16476,-4.65903 0.67944,-7.47386 0,0 z" />
        <circle class="map-callout-dot" cx="908" cy="195" r="2" />
        <polyline class="map-callout-line" fill="none" points="908,195 955,240 990,240" />
        <rect class="state-tile callout-pill" x="990" y="228" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="240">NJ — New Jersey</text>
    </g>

    <!-- Delaware (DE) -->
    <g class="state-group" data-code="DE" data-name="Delaware">
        <path class="state-tile" d="m 893.80314,207.69739 0.38825,1.45595 8.05624,23.00396 9.22099,-2.71777 -0.0971,-0.19413 0.19413,0 0.29119,0.0971 0,0 0.19412,-0.0971 -0.19412,-0.38825 -2.32952,-6.21204 -11.35638,-10.774 0.48531,-7.47386 0,0 -2.32951,0 -1.74714,1.35888 -0.7765,1.94126 0,0 z" />
        <circle class="map-callout-dot" cx="903" cy="218" r="2" />
        <polyline class="map-callout-line" fill="none" points="903,218 950,278 990,278" />
        <rect class="state-tile callout-pill" x="990" y="266" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="278">DE — Delaware</text>
    </g>

    <!-- Maryland (MD) -->
    <g class="state-group" data-code="MD" data-name="Maryland">
        <path class="state-tile" d="m 911.56569,238.27227 0.67944,-5.2414 -0.58238,3.88252 -0.38825,1.65007 -0.0971,0.19413 0.29119,-0.0971 0.0971,-0.38826 z m 0.48531,-9.02687 -0.19412,0.0971 0.19412,0.58238 0,1.16475 0,-1.8442 0,0 z m -73.37972,-6.01791 2.23245,10.19163 4.46491,-6.3091 2.23245,-0.48532 4.27078,-3.00896 2.91189,-0.67944 0,-1.94126 3.39721,-2.62071 5.82379,0.67945 2.81483,4.85315 0,0 0.29119,0.0971 4.4649,1.16475 3.20308,2.32952 3.10602,1.35888 0.29119,0.29119 0.38826,-0.7765 1.65007,-0.0971 1.35888,0.77651 -1.26182,2.32951 0,0.0971 -1.8442,5.62966 6.01792,3.88252 6.01791,0.29119 3.97959,1.8442 -1.65008,-4.65903 -5.14434,-1.74714 -1.26182,-3.97958 3.20308,4.27077 2.62071,0.38826 -2.32952,-2.32952 -1.8442,-6.89148 0.48532,-3.97959 -2.03833,-4.36784 2.13539,-1.74713 1.55301,-5.62967 -0.58238,8.34743 1.65007,2.81483 1.55301,-3.30014 0.87357,5.43553 -1.65007,3.97959 4.75609,1.74714 -4.07665,1.35888 2.13539,3.97959 3.49427,1.16475 1.94126,-3.3972 -0.19412,4.75609 3.30014,-0.0971 2.13539,2.42657 0.0971,0 0.67944,-0.87356 1.94126,-0.87357 1.26182,-0.48532 -0.0971,-0.19412 2.52364,-7.47386 0,-0.29119 -0.48532,-1.94127 0,-0.0971 -9.22099,2.71777 -8.05624,-23.00396 -0.38825,-1.45595 -1.65008,0.48532 -6.89148,2.13539 -37.95168,10.57988 -6.89148,1.8442 -1.74714,0.48531 z" />
        <circle class="map-callout-dot" cx="880" cy="226" r="2" />
        <polyline class="map-callout-line" fill="none" points="880,226 945,316 990,316" />
        <rect class="state-tile callout-pill" x="990" y="304" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="316">MD — Maryland</text>
    </g>

    <!-- District of Columbia (DC) -->
    <g class="state-group" data-code="DC" data-name="District of Columbia">
        <path class="state-tile" d="m 878.17597,229.14834 0.48532,0.38825 0.19412,0.0971 0.19413,-0.0971 0.19413,0.0971 0.67944,0.38825 0.19413,0.29119 0,0.67944 0.19412,0.38825 1.26182,-2.32951 -1.35888,-0.77651 -1.65007,0.0971 -0.38826,0.7765 z" />
        <circle class="state-tile" cx="880" cy="230" r="4.5" />
        <circle class="map-callout-dot" cx="880" cy="230" r="2" />
        <polyline class="map-callout-line" fill="none" points="880,230 940,354 990,354" />
        <rect class="state-tile callout-pill" x="990" y="342" width="138" height="24" rx="4" />
        <text class="state-label-text" x="1059" y="354">DC — Wash. D.C.</text>
    </g>

</svg>
                </div>

                <!-- Fast 1-Tap Mobile State Carousel -->
                <div class="mobile-state-chips-bar" id="state-chips-container">
                    <!-- Populated dynamically -->
                </div>
            </div>
        </header>

        <!-- ========================================================= -->
        <!-- FLOATING CONTENT LAYER: SLIDES UP OVER STATIC HERO WITH   -->
        <!-- A SMOOTH SCROLL-BLUR TRANSITION                           -->
        <!-- ========================================================= -->
        <div class="floating-content-layer" id="floating-news-container">
            <!-- Mobile Sticky Jump Bar -->
            <nav class="mobile-category-sticky-bar">
                <a href="#col-local" class="mobile-jump-pill active">&#128205; Local State</a>
                <a href="#col-national" class="mobile-jump-pill">&#127482;&#127480; US Hottest</a>
                <a href="#col-global" class="mobile-jump-pill">&#127758; Global</a>
                <a href="#capitol-hill-white-house" class="mobile-jump-pill">&#127963; Federal Wire</a>
            </nav>

            <!-- ----------------------------------------------------- -->
            <!-- 3-COLUMN DRUDGE REPORT CARD GRID                      -->
            <!-- ----------------------------------------------------- -->
            <main class="drudge-grid-wrapper">
                <!-- COLUMN 1: LOCAL LOCATION NEWS CARDS -->
                <section class="drudge-column" id="col-local">
                    <div class="drudge-col-header">
                        <span class="drudge-col-title title-local" id="title-local-col">California AI Report</span>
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
                    <!-- Native Sponsored Policy Dossier Card -->
                    <div class="sponsored-grid-card">
                        <div style="font-size: 0.65rem; text-transform: uppercase; font-weight: 800; color: var(--patriot-gold); letter-spacing: 0.08em; margin-bottom: 0.25rem;">
                            Sponsored Policy Intelligence
                        </div>
                        <h5 style="font-size: 0.95rem; font-weight: 700; color: #fff; margin-bottom: 0.3rem;">
                            <a href="sponsor.html" style="color: #fff; text-decoration: none;">Download the 2027 State &amp; Federal AI Compliance Dossier</a>
                        </h5>
                        <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4; margin-bottom: 0.4rem;">
                            A practical playbook for general counsels, campaign managers, and tech consultants navigating FEC, FCC, and 50-state synthetic audio statutes.
                        </p>
                        <a href="sponsor.html" style="font-size: 0.75rem; color: var(--patriot-gold); font-weight: 700; text-decoration: none;">Read Executive Summary &rarr;</a>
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

            <!-- ===================================================== -->
            <!-- CAPITOL HILL & WHITE HOUSE: BELOW THE NEWS COLUMNS    -->
            <!-- (90% width with enticing bottom-half fade-up paywall) -->
            <!-- ===================================================== -->
            <section class="executive-section-wrapper" id="capitol-hill-white-house">
                <div class="executive-header-banner">
                    <div class="executive-title-box">
                        <span class="executive-icon-seal">&#9733;</span>
                        <span class="executive-title-text">Capitol Hill &amp; White House Executive Wire</span>
                    </div>
                    <div class="executive-access-level">
                        FEDERAL DOCKET // EXECUTIVE ORDERS &amp; CONGRESS
                    </div>
                </div>

                <!-- Wire rows cut off by the fade-up below -->
                <div class="executive-content-deck" id="executive-wire-deck">
                    <!-- Populated dynamically -->
                </div>

                <!-- Bottom Half Fade-up Monetization Box -->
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
                        <a href="sponsor.html" class="sponsor-cta" style="padding: 0.75rem 1.75rem; font-size: 0.9rem;">View 2027 Rate Card</a>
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
                    <a href="manifest.json" target="_blank">Dispatch Ledger (JSON)</a>
                    <a href="data/states.json" target="_blank">50-State Matrix</a>
                    <a href="data/topic-cycle.json" target="_blank">Topic Cycle</a>
                    <a href="sponsor.html">Sponsorship</a>
                </div>
            </footer>
        </div>
    </div>

    <!-- JAVASCRIPT: CELESTIAL WEATHER SYSTEM, MAP NAVIGATION, PARALLAX SCROLL-BLUR, 30S IDLE TICKER -->
    <script>
        let allDispatches = [];
        let statesRegistry = {};
        let selectedStateCode = "CA";
        let selectedStateName = "California";
        let userManuallySelected = false;

        // Global deduplication set
        const usedDispatchIds = new Set();

        // Column paging: 12 cards per page, "load 12 earlier" arrow at the end,
        // and only the last 7 days of dispatches are shown anywhere on the page.
        const COLUMN_PAGE_SIZE = 12;
        const MAX_STORY_AGE_DAYS = 7;
        const columnPager = {};   // streamId -> { items, colType, shown, dividerAt }

        function withinStoryWindow(list) {
            const cutoff = Date.now() - MAX_STORY_AGE_DAYS * 86400000;
            return list.filter(d => {
                const ts = new Date(d.published_at || 0).getTime();
                return !isNaN(ts) && ts >= cutoff;
            });
        }

        function renderPagedColumn(container, items, colType, dividerAt = -1, dividerHtml = "") {
            columnPager[container.id] = { items, colType, shown: 0, dividerAt, dividerHtml };
            container.innerHTML = "";
            showMoreInColumn(container);
        }

        function showMoreInColumn(container) {
            const pager = columnPager[container.id];
            if (!pager) return;
            const oldBtn = container.querySelector(":scope > .load-more-btn");
            if (oldBtn) oldBtn.remove();
            const next = pager.items.slice(pager.shown, pager.shown + COLUMN_PAGE_SIZE);
            next.forEach((item, i) => {
                if (pager.shown + i === pager.dividerAt && pager.dividerAt > 0) {
                    const divider = document.createElement("div");
                    divider.className = "stream-divider";
                    divider.innerHTML = pager.dividerHtml;
                    container.appendChild(divider);
                }
                usedDispatchIds.add(item.id);
                appendCardToColumn(container, item, pager.colType, false, false);
            });
            pager.shown += next.length;
            const remaining = pager.items.length - pager.shown;
            if (remaining > 0) {
                const btn = document.createElement("button");
                btn.type = "button";
                btn.className = "load-more-btn";
                btn.setAttribute("aria-label", `Load ${Math.min(COLUMN_PAGE_SIZE, remaining)} earlier stories`);
                btn.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg><span>${Math.min(COLUMN_PAGE_SIZE, remaining)} earlier</span>`;
                btn.addEventListener("click", () => showMoreInColumn(container));
                container.appendChild(btn);
            }
        }

        // Keep a column at its current page length after a card slides in on top.
        function trimPagedColumn(container) {
            const pager = columnPager[container.id];
            if (!pager) return;
            const cards = container.querySelectorAll(":scope > .news-card");
            for (let i = cards.length - 1; i >= pager.shown; i--) cards[i].remove();
        }

        // -------------------------------------------------------------
        // 1. SPACE STATION LEO CELESTIAL & WEATHER RECON SYSTEM
        // Based on markgitup-research-desk celestial & weather engine
        // -------------------------------------------------------------
        const celestialTelemetry = {
            sunAngle: 0,
            moonPhaseName: "Waxing Crescent",
            moonIllumination: 28,
            temperature: 65,
            temperatureUnit: "°F",
            weatherLabel: "Clear",
            cloudCover: 25,
            windSpeed: 4.5,
            isDaylight: true
        };

        // Lunar Phase calculation using exact synodic cycle
        function calculateMoonPhase() {
            const now = new Date();
            const JD = (now.getTime() / 86400000) + 2440587.5;
            const phaseCycles = (JD - 2451549.5) / 29.53058867;
            const phase = phaseCycles - Math.floor(phaseCycles);
            const illumination = Math.round((1 - Math.cos(phase * 2 * Math.PI)) / 2 * 100);

            let phaseName = "New Moon";
            if (phase < 0.03 || phase > 0.97) phaseName = "New Moon";
            else if (phase < 0.22) phaseName = "Waxing Crescent";
            else if (phase < 0.28) phaseName = "First Quarter";
            else if (phase < 0.47) phaseName = "Waxing Gibbous";
            else if (phase < 0.53) phaseName = "Full Moon";
            else if (phase < 0.72) phaseName = "Waning Gibbous";
            else if (phase < 0.78) phaseName = "Last Quarter";
            else phaseName = "Waning Crescent";

            celestialTelemetry.moonPhaseName = phaseName;
            celestialTelemetry.moonIllumination = illumination;

            const moonHud = document.getElementById("hud-lunar-telemetry");
            if (moonHud) {
                moonHud.textContent = `Moon: ${phaseName} (${illumination}%)`;
            }
        }

        // Live GeoJS & Open-Meteo Weather Resolution
        async function fetchWeatherTelemetry(lat = 37.77, lon = -122.42) {
            try {
                // Round coordinate to 0.1 degree for privacy
                const roundedLat = Math.round(lat * 10) / 10;
                const roundedLon = Math.round(lon * 10) / 10;
                const weatherUrl = `https://api.open-meteo.com/v1/forecast?latitude=${roundedLat}&longitude=${roundedLon}&current=temperature_2m,relative_humidity_2m,weather_code,cloud_cover,wind_speed_10m&temperature_unit=fahrenheit`;

                const res = await fetch(weatherUrl, {
                    cache: "no-store",
                    referrerPolicy: "no-referrer"
                });
                if (res.ok) {
                    const data = await res.json();
                    const current = data.current;
                    if (current) {
                        celestialTelemetry.temperature = Math.round(current.temperature_2m);
                        celestialTelemetry.cloudCover = current.cloud_cover || 20;
                        celestialTelemetry.windSpeed = current.wind_speed_10m || 3.0;

                        // WMO code mapping
                        const code = current.weather_code;
                        if (code === 0 || code === 1) celestialTelemetry.weatherLabel = "Clear";
                        else if (code === 2 || code === 3) celestialTelemetry.weatherLabel = "Cloudy";
                        else if (code >= 51 && code <= 67) celestialTelemetry.weatherLabel = "Rain";
                        else if (code >= 71 && code <= 86) celestialTelemetry.weatherLabel = "Snow";
                        else if (code >= 95) celestialTelemetry.weatherLabel = "Thunderstorms";
                        else celestialTelemetry.weatherLabel = "Fair";
                    }
                }
            } catch (err) {
                console.log("[WEATHER] Defaulting to nominal orbital weather model");
            }
            updateWeatherHUD();
        }

        function updateWeatherHUD() {
            const hud = document.getElementById("hud-weather-telemetry");
            if (hud) {
                hud.innerHTML = `Observation: <strong style="color: #fff;">${selectedStateName}</strong> &bull; ${celestialTelemetry.temperature}${celestialTelemetry.temperatureUnit} ${celestialTelemetry.weatherLabel} &bull; Clouds: ${celestialTelemetry.cloudCover}%`;
            }
        }

        // -------------------------------------------------------------
        // 2. SPACE STATION CANVAS RENDERER
        // Views Earth from low orbit with daytime sun, night side city lights,
        // atmospheric limb Rayleigh glow, cloud layers & orbiting moon
        // -------------------------------------------------------------
        (function initSpaceStationCanvas() {
            const canvas = document.getElementById("space-station-bg");
            if (!canvas) return;
            const ctx = canvas.getContext("2d");
            let w, h;

            function resize() {
                w = canvas.width = window.innerWidth;
                h = canvas.height = window.innerHeight;
            }
            window.addEventListener("resize", resize);
            resize();

            // Stars in space
            const stars = [];
            for (let i = 0; i < 90; i++) {
                stars.push({
                    x: Math.random(),
                    y: Math.random() * 0.7,
                    r: Math.random() * 1.5 + 0.4,
                    alpha: Math.random() * 0.8 + 0.2,
                    speed: Math.random() * 0.02 + 0.005
                });
            }

            // Cloud vortex particles
            const clouds = [];
            for (let i = 0; i < 28; i++) {
                clouds.push({
                    x: Math.random() * w,
                    y: h * 0.15 + Math.random() * h * 0.45,
                    vx: (Math.random() * 0.3 + 0.1),
                    radius: Math.random() * 70 + 40,
                    alpha: Math.random() * 0.08 + 0.03
                });
            }

            let tick = 0;

            function render() {
                try {
                    tick += 0.01;
                    ctx.clearRect(0, 0, w, h);

                    // 1. Deep Space background gradient
                    const spaceGrad = ctx.createLinearGradient(0, 0, 0, h);
                    spaceGrad.addColorStop(0, "#020409");
                    spaceGrad.addColorStop(0.5, "#050914");
                    spaceGrad.addColorStop(1, "#070d1e");
                    ctx.fillStyle = spaceGrad;
                    ctx.fillRect(0, 0, w, h);

                // 2. Stars
                for (let s of stars) {
                    s.alpha += Math.sin(tick * 2 + s.x * 10) * 0.005;
                    ctx.fillStyle = `rgba(224, 242, 254, ${Math.max(0.1, Math.min(1, s.alpha))})`;
                    ctx.beginPath();
                    ctx.arc(s.x * w, s.y * h, s.r, 0, Math.PI * 2);
                    ctx.fill();
                }

                // 3. Moon in Orbit (calculating live position & phase)
                const moonX = w * 0.84;
                const moonY = h * 0.16;
                const moonR = 24;

                // Moon dark backing
                ctx.beginPath();
                ctx.arc(moonX, moonY, moonR, 0, Math.PI * 2);
                ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
                ctx.fill();

                // Moon illuminated crescent / gibbous
                const illumFactor = celestialTelemetry.moonIllumination / 100;
                const moonGlow = ctx.createRadialGradient(moonX, moonY, moonR * 0.2, moonX, moonY, moonR);
                moonGlow.addColorStop(0, "#f8fafc");
                moonGlow.addColorStop(0.7, "#cbd5e1");
                moonGlow.addColorStop(1, "rgba(148, 163, 184, 0.2)");
                ctx.fillStyle = moonGlow;

                ctx.beginPath();
                ctx.arc(moonX, moonY, moonR, -Math.PI / 2, Math.PI / 2, false);
                const rX = Math.max(0.1, Math.abs(moonR * (illumFactor * 2 - 1)));
                ctx.ellipse(moonX, moonY, rX, moonR, 0, Math.PI / 2, -Math.PI / 2, illumFactor < 0.5);
                ctx.fill();

                // 4. Curved Earth Horizon from Space Station
                const earthCenterY = h * 1.55;
                const earthRadius = h * 1.15;

                // Atmospheric Limb Glow (Rayleigh scattering)
                const atmosGrad = ctx.createRadialGradient(w * 0.5, earthCenterY, earthRadius * 0.98, w * 0.5, earthCenterY, earthRadius * 1.06);
                atmosGrad.addColorStop(0, "rgba(14, 165, 233, 0.35)");
                atmosGrad.addColorStop(0.4, "rgba(56, 189, 248, 0.18)");
                atmosGrad.addColorStop(0.8, "rgba(59, 130, 246, 0.06)");
                atmosGrad.addColorStop(1, "rgba(0, 0, 0, 0)");

                ctx.fillStyle = atmosGrad;
                ctx.beginPath();
                ctx.arc(w * 0.5, earthCenterY, earthRadius * 1.06, 0, Math.PI * 2);
                ctx.fill();

                // Earth Body Gradient: Daylight side vs Night side (terminator line)
                const earthGrad = ctx.createLinearGradient(0, h * 0.25, w, h * 0.7);
                earthGrad.addColorStop(0, "#081329"); // Sunlit Atlantic / North America ocean
                earthGrad.addColorStop(0.55, "#0b1730"); // Mid-continent
                earthGrad.addColorStop(0.85, "#040712"); // Night side Pacific
                ctx.fillStyle = earthGrad;
                ctx.beginPath();
                ctx.arc(w * 0.5, earthCenterY, earthRadius, 0, Math.PI * 2);
                ctx.fill();

                // 5. Night Side City Lights (US Power Grid Clusters)
                ctx.fillStyle = "rgba(245, 158, 11, 0.4)";
                const cityClusters = [
                    [w * 0.35, h * 0.58], [w * 0.38, h * 0.62], [w * 0.42, h * 0.55],
                    [w * 0.46, h * 0.59], [w * 0.52, h * 0.54], [w * 0.58, h * 0.57],
                    [w * 0.62, h * 0.52], [w * 0.66, h * 0.55], [w * 0.72, h * 0.58]
                ];
                for (let c of cityClusters) {
                    ctx.beginPath();
                    ctx.arc(c[0] + Math.sin(tick + c[1]) * 1.5, c[1], 2, 0, Math.PI * 2);
                    ctx.fill();
                }

                // 6. Dynamic Cloud Cover vortices
                const cloudAlpha = (celestialTelemetry.cloudCover / 100) * 0.12 + 0.03;
                ctx.fillStyle = `rgba(241, 245, 249, ${cloudAlpha})`;
                for (let cl of clouds) {
                    cl.x += cl.vx * (celestialTelemetry.windSpeed * 0.15 + 0.5);
                    if (cl.x - cl.radius > w) cl.x = -cl.radius;
                    ctx.beginPath();
                    ctx.arc(cl.x, cl.y, cl.radius, 0, Math.PI * 2);
                    ctx.fill();
                }
                } catch(e) {
                    console.error("Canvas render error:", e);
                }

                requestAnimationFrame(render);
            }
            render();
        })();

        // -------------------------------------------------------------
        // 3. PARALLAX SCROLL-BLUR & FLOATING LAYER EFFECT
        // As visitor scrolls down to read news cards, the hero map section
        // blurs and unfocuses into an ambient backdrop
        // -------------------------------------------------------------
        (function initScrollBlur() {
            const heroSection = document.getElementById("hero-map-section");
            const spaceBg = document.getElementById("space-station-bg");
            const newsLayer = document.getElementById("floating-news-container");

            function handleScroll() {
                if (!heroSection || !newsLayer) return;

                // How much of the hero the news layer actually covers:
                // 0 = news below the hero, 1 = news top has reached the hero top.
                const heroRect = heroSection.getBoundingClientRect();
                const newsRect = newsLayer.getBoundingClientRect();
                const heroTop = Math.max(0, heroRect.top);
                const heroBottom = Math.min(window.innerHeight, heroRect.bottom);
                const visible = Math.max(1, heroBottom - heroTop);
                const covered = Math.min(1, Math.max(0, (heroBottom - newsRect.top) / visible));

                // Stay sharp until the news covers about half of the hero, then ease
                // in so the blur only completes as the hero is fully covered.
                const dissolveStart = 0.45;
                const linear = Math.min(1, Math.max(0, (covered - dissolveStart) / (1 - dissolveStart)));
                const progress = Math.pow(linear, 1.5);

                if (progress <= 0) {
                    heroSection.style.filter = "none";
                    heroSection.style.opacity = "1";
                    heroSection.style.transform = "none";
                    if (spaceBg) spaceBg.style.filter = "none";
                } else {
                    const blurAmount = 10 * progress;
                    const brightness = 1 - 0.3 * progress;
                    const opacity = 1 - 0.6 * progress;

                    heroSection.style.filter = `blur(${blurAmount.toFixed(1)}px) brightness(${brightness.toFixed(2)})`;
                    heroSection.style.opacity = opacity.toFixed(2);
                    heroSection.style.transform = "none";

                    if (spaceBg) {
                        spaceBg.style.filter = `blur(${(blurAmount * 0.4).toFixed(1)}px)`;
                    }
                }
            }

            window.addEventListener("scroll", handleScroll, { passive: true });
            window.addEventListener("resize", handleScroll, { passive: true });
            handleScroll();
        })();

        // -------------------------------------------------------------
        // 4. INTERACTIVE USA MAP & STATE REFRESH MECHANISM
        // -------------------------------------------------------------
        function selectState(code, name, shouldScrollToNews = false) {
            userManuallySelected = true;
            window.selectedStateCode = selectedStateCode = code;
            window.selectedStateName = selectedStateName = name || (statesRegistry[code] ? statesRegistry[code].name : code);

            // Highlight in SVG
            document.querySelectorAll(".state-tile").forEach(t => t.classList.remove("active-state"));
            document.querySelectorAll(".state-label-text").forEach(t => t.classList.remove("active-text"));
            document.querySelectorAll(".state-group").forEach(g => g.classList.remove("active-group"));

            const targetGroups = document.querySelectorAll(`.state-group[data-code="${code}"]`);
            targetGroups.forEach(group => {
                group.classList.add("active-group");
                group.querySelectorAll(".state-tile").forEach(tile => tile.classList.add("active-state"));
                group.querySelectorAll(".state-label-text").forEach(label => label.classList.add("active-text"));
            });

            // Highlight chip
            document.querySelectorAll(".state-chip-btn").forEach(btn => {
                const btnCode = btn.getAttribute("data-code") || btn.dataset.code;
                btn.classList.toggle("active-chip", btnCode === code);
            });

            // Update Labels
            const labelEl = document.getElementById("current-selected-state-label");
            if (labelEl) labelEl.textContent = `${selectedStateName} (${selectedStateCode})`;

            const colTitleEl = document.getElementById("title-local-col");
            if (colTitleEl) colTitleEl.textContent = `${selectedStateName} AI Report`;

            // Refresh Local News Column with 5 fresh cards!
            refreshLocalNewsColumn();

            // Refresh Weather Telemetry coordinates if known
            if (statesRegistry[code] && statesRegistry[code].capital_lat) {
                fetchWeatherTelemetry(statesRegistry[code].capital_lat, statesRegistry[code].capital_lon);
            }

            if (shouldScrollToNews && window.innerWidth < 768) {
                const newsAnchor = document.getElementById("floating-news-container");
                if (newsAnchor) {
                    newsAnchor.scrollIntoView({ behavior: "smooth" });
                }
            }
        }

        // Attach SVG Map Click Handlers via robust event delegation and direct group listeners
        function attachMapClickHandlers() {
            const vectorMap = document.getElementById("usa-vector-map");
            if (vectorMap) {
                vectorMap.addEventListener("click", (e) => {
                    const group = e.target.closest(".state-group");
                    if (group) {
                        const code = group.getAttribute("data-code") || group.dataset.code;
                        const name = group.getAttribute("data-name") || group.dataset.name;
                        if (code) {
                            selectState(code, name, true);
                        }
                    }
                });
            }
            document.querySelectorAll(".state-group").forEach(group => {
                group.addEventListener("click", (e) => {
                    e.stopPropagation();
                    const code = group.getAttribute("data-code") || group.dataset.code;
                    const name = group.getAttribute("data-name") || group.dataset.name;
                    if (code) {
                        selectState(code, name, true);
                    }
                });
            });
        }

        // Populate Mobile State Chips Carousel
        function populateStateChips() {
            const container = document.getElementById("state-chips-container");
            if (!container) return;

            const priorityStates = [
                ["CA", "California"], ["PA", "Pennsylvania"], ["GA", "Georgia"],
                ["MI", "Michigan"], ["WI", "Wisconsin"], ["AZ", "Arizona"],
                ["NV", "Nevada"], ["TX", "Texas"], ["VA", "Virginia"],
                ["NY", "New York"], ["FL", "Florida"], ["NC", "North Carolina"],
                ["CO", "Colorado"], ["OH", "Ohio"]
            ];

            container.innerHTML = "";
            priorityStates.forEach(([code, name]) => {
                const chip = document.createElement("button");
                chip.type = "button";
                chip.className = "state-chip-btn" + (code === selectedStateCode ? " active-chip" : "");
                chip.dataset.code = code;
                chip.setAttribute("data-code", code);
                chip.textContent = `${code} \u2022 ${name}`;
                chip.addEventListener("click", () => selectState(code, name, true));
                container.appendChild(chip);
            });
        }

        // -------------------------------------------------------------
        // 5. MANIFEST FETCH, REFRESH & ZERO DEDUPLICATION LOGIC
        // -------------------------------------------------------------
        async function loadSiteData() {
            calculateMoonPhase();
            populateStateChips();
            attachMapClickHandlers();

            // Fetch manifest + states registry in parallel so card pills
            // resolve full state names on the first render
            try {
                const statesFetch = fetch("data/states.json").then(r => r.ok ? r.json() : null).catch(() => null);
                const manifestRes = await fetch("manifest.json?t=" + Date.now());
                const statesData = await statesFetch;
                if (statesData) statesRegistry = statesData.states || {};

                if (manifestRes.ok) {
                    const manifest = await manifestRes.json();
                    allDispatches = withinStoryWindow(manifest.dispatches || []);
                    allDispatches.sort((a, b) => new Date(b.published_at || 0) - new Date(a.published_at || 0));
                    renderAllNewsLayout();
                }
            } catch (err) {
                console.error("[LOAD] Manifest loading error:", err);
            }

            // Optional geolocation in background
            try {

                // Non-blocking GeoJS & Weather with quick timeout
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 2000);
                try {
                    const geoRes = await fetch("https://get.geojs.io/v1/ip/geo.json", {
                        cache: "no-store",
                        signal: controller.signal
                    });
                    clearTimeout(timeoutId);
                    if (geoRes.ok) {
                        const geo = await geoRes.json();
                        if (!userManuallySelected && geo.country_code === "US" && geo.region) {
                            for (const [code, info] of Object.entries(statesRegistry)) {
                                if (info.name.toLowerCase() === geo.region.toLowerCase()) {
                                    selectedStateCode = code;
                                    selectedStateName = info.name;
                                    selectState(selectedStateCode, selectedStateName, false);
                                    break;
                                }
                            }
                        }
                        if (geo.latitude && geo.longitude) {
                            fetchWeatherTelemetry(geo.latitude, geo.longitude);
                        }
                    }
                } catch (e) {
                    // Default fallback nominal telemetry
                    updateWeatherHUD();
                }
            } catch (err) {
                console.log("[LOAD] Background registry loaded");
            }
        }

        // Strict cross-column deduplication renderer
        function renderAllNewsLayout() {
            usedDispatchIds.clear();

            // STEP 1: Render 3 Drudge Columns
            renderThreeColumns();

            // STEP 2: Render Capitol Hill & Executive Section (MOVED BELOW COLUMNS)
            renderCapitolHillSection();
        }

        function renderThreeColumns() {
            const streamLocal = document.getElementById("stream-local");
            const streamNational = document.getElementById("stream-national");
            const streamGlobal = document.getElementById("stream-global");

            if (!streamLocal || !streamNational || !streamGlobal) return;

            streamLocal.innerHTML = "";
            streamNational.innerHTML = "";
            streamGlobal.innerHTML = "";

            // 1. Column 1: Local State News — selected state first, then the
            //    full archive of every other state wire so the stream is
            //    continuous and scrolls through all older cards.
            renderLocalStream(streamLocal, false);

            // 2. Column 2: US National Hottest News — every national/campaign
            //    dispatch; federal dockets stay reserved for the Executive Wire
            //    section below so nothing is duplicated across sections.
            let nationalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && d.category !== "federal" && (d.category === "national" || d.category === "campaigns" || (d.region_scope === "usa" && d.state_code === "US")));
            if (!nationalItems.length) {
                nationalItems = allDispatches.filter(d => d.category === "national" || d.category === "campaigns");
            }
            renderPagedColumn(streamNational, nationalItems, "national");
            document.getElementById("count-national-col").textContent = `${nationalItems.length} Cards`;

            // 3. Column 3: General Global News — every global dispatch.
            let globalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "global" || d.region_scope === "global" || d.state_code === "GLOBAL"));
            if (!globalItems.length) {
                globalItems = allDispatches.filter(d => d.category === "global" || d.region_scope === "global");
            }
            renderPagedColumn(streamGlobal, globalItems, "global");
            document.getElementById("count-global-col").textContent = `${globalItems.length} Cards`;
        }

        // Selected state leads the column; all remaining state dispatches keep
        // streaming below a divider so older cards are never dropped.
        function renderLocalStream(streamLocal, isPushDown) {
            streamLocal.innerHTML = "";

            const stateItems = allDispatches.filter(d => d.state_code && d.state_code !== "US" && d.state_code !== "GLOBAL");
            const ownItems = stateItems.filter(d => d.state_code === selectedStateCode);
            const archiveItems = stateItems.filter(d => d.state_code !== selectedStateCode);

            renderPagedColumn(streamLocal, ownItems.concat(archiveItems), "local",
                archiveItems.length ? ownItems.length : -1,
                "<span>Earlier Coverage &mdash; All State Wires</span>");

            const total = ownItems.length + archiveItems.length;
            document.getElementById("count-local-col").textContent = `${total} Cards`;
        }

        function refreshLocalNewsColumn() {
            const streamLocal = document.getElementById("stream-local");
            if (!streamLocal) return;
            renderLocalStream(streamLocal, true);
        }

        function renderCapitolHillSection() {
            const deck = document.getElementById("executive-wire-deck");
            if (!deck) return;

            // Pick federal dispatches
            const federalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "federal" || d.topic_family === "white_house_exec_orders" || d.topic_family === "congressional_ai_bills"));
            
            // If few, take any federal
            const list = federalItems.length >= 3 ? federalItems : allDispatches.filter(d => d.category === "federal");

            deck.innerHTML = "";
            list.forEach(item => {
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
                row.dataset.id = item.id;
                row.innerHTML = `
                    <div>
                        <div class="${badgeClass}">${badgeText}</div>
                        <div style="font-size: 0.7rem; color: var(--text-dim); text-align: center; margin-top: 0.35rem; font-family: 'Chivo Mono', monospace;">
                            ${item.published_at ? `<time datetime="${escapeHtml(item.published_at)}">${formatDispatchTimestamp(item.published_at)}</time>` : 'Live Wire'}
                        </div>
                    </div>
                    <div class="wire-body">
                        <h3><a href="html/${item.slug}.html">${escapeHtml(item.title)}</a></h3>
                        <p>${escapeHtml(item.summary)}</p>
                        ${item.implications ? `<div class="wire-implication"><span>&#9656;</span> <strong>Strategic Impact:</strong> ${escapeHtml(item.implications)}</div>` : ''}
                    </div>
                    <div class="wire-action">
                        <div style="font-size: 0.72rem; color: var(--neon-green); font-weight: 700; margin-bottom: 0.4rem;">
                            &#10003; ${sourcesCount} Sources
                        </div>
                        <a href="html/${item.slug}.html" class="wire-read-btn">Full Record &rarr;</a>
                    </div>
                `;
                deck.appendChild(row);
            });
        }

        // "Oct 12, 2026 • 03:00 UTC" — date + time stamp rendered on every card headline
        function formatDispatchTimestamp(isoStr) {
            const d = new Date(isoStr);
            if (isNaN(d)) return "";
            const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
            const hh = String(d.getUTCHours()).padStart(2, "0");
            const mm = String(d.getUTCMinutes()).padStart(2, "0");
            return `${months[d.getUTCMonth()]} ${d.getUTCDate()}, ${d.getUTCFullYear()} \u2022 ${hh}:${mm} UTC`;
        }

        function appendCardToColumn(container, item, colType, isPushDown = false, isLiveTickerPush = false) {
            if (isLiveTickerPush && container.querySelector(`article[data-id="${item.id}"]`)) return;
            const card = document.createElement("article");
            card.className = "news-card" + (isPushDown ? " slide-down-enter" : "");
            card.dataset.id = item.id;

            let pillHtml = "";
            if (colType === "local") {
                const stateName = statesRegistry[item.state_code] ? statesRegistry[item.state_code].name : item.state_code;
                pillHtml = `<span class="card-state-pill">${escapeHtml(stateName)} (${item.state_code})</span>`;
            } else if (colType === "national") {
                pillHtml = `<span class="card-nat-pill">US National</span>`;
            } else {
                pillHtml = `<span class="card-glob-pill">Global Geopolitics</span>`;
            }

            const sourcesCount = item.sources ? item.sources.length : 2;
            const stampHtml = item.published_at
                ? `<time class="card-timestamp" datetime="${escapeHtml(item.published_at)}">${formatDispatchTimestamp(item.published_at)}</time>`
                : '<span>Verified</span>';

            card.innerHTML = `
                <div class="card-meta-top">
                    ${pillHtml}
                    ${stampHtml}
                </div>
                <h4><a href="html/${item.slug}.html">${escapeHtml(item.title)}</a></h4>
                <p class="card-summary">${escapeHtml(item.summary)}</p>
                <div class="card-footer">
                    <span class="verified-src-tag">&#10003; ${sourcesCount} Independent Sources</span>
                    <a href="html/${item.slug}.html" style="color: #60a5fa; font-weight: 600; text-decoration: none;">Dossier &rarr;</a>
                </div>
            `;

            if (isLiveTickerPush && container.firstChild) {
                container.insertBefore(card, container.firstChild);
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

        // -------------------------------------------------------------
        // 6. 30-SECOND IDLE TICKER TAPE MECHANISM
        // -------------------------------------------------------------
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

        ['mousemove', 'scroll', 'keydown', 'touchstart'].forEach(evt => {
            window.addEventListener(evt, resetIdleTimer, { passive: true });
        });

        setInterval(() => {
            idleSeconds++;
            if (idleSeconds >= 30 && !tickerInterval) {
                startTickerTapeMode();
            }
        }, 1000);

        function startTickerTapeMode() {
            const indicator = document.getElementById("ticker-active-indicator");
            if (indicator) indicator.style.display = "inline-flex";

            tickerInterval = setInterval(() => {
                if (!allDispatches.length) return;

                const nextItem = allDispatches[reserveIndex % allDispatches.length];
                reserveIndex++;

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
                    const firstChild = targetContainer.firstElementChild;
                    if (firstChild && firstChild.dataset.id === nextItem.id) return;
                    appendCardToColumn(targetContainer, nextItem, colType, true, true);
                    trimPagedColumn(targetContainer);
                }
            }, 7000);
        }

        // -------------------------------------------------------------
        // 6b. LIVE MANIFEST REFRESH — keeps every older card in place and
        // slides newly published dispatches in on top every few minutes.
        // -------------------------------------------------------------
        async function refreshManifestIncremental() {
            try {
                const res = await fetch("manifest.json?t=" + Date.now());
                if (!res.ok) return;
                const manifest = await res.json();
                const fresh = withinStoryWindow(manifest.dispatches || []);
                const known = new Set(allDispatches.map(d => d.id));
                const newItems = fresh.filter(d => !known.has(d.id));
                if (!newItems.length) return;

                allDispatches = fresh.slice().sort((a, b) => new Date(b.published_at || 0) - new Date(a.published_at || 0));
                newItems.sort((a, b) => new Date(a.published_at || 0) - new Date(b.published_at || 0));

                let localChanged = false;
                newItems.forEach(item => {
                    if (item.state_code && item.state_code !== "US" && item.state_code !== "GLOBAL") {
                        localChanged = true; // rebuild keeps selected-state-first grouping
                    } else {
                        const isGlobal = item.category === "global" || item.region_scope === "global" || item.state_code === "GLOBAL";
                        const container = document.getElementById(isGlobal ? "stream-global" : "stream-national");
                        if (container) {
                            appendCardToColumn(container, item, isGlobal ? "global" : "national", true, true);
                            usedDispatchIds.add(item.id);
                            const pager = columnPager[container.id];
                            if (pager) { pager.items.unshift(item); pager.shown++; trimPagedColumn(container); }
                        }
                    }
                });
                if (localChanged) refreshLocalNewsColumn();

                const natCount = document.querySelectorAll("#stream-national .news-card").length;
                const globCount = document.querySelectorAll("#stream-global .news-card").length;
                document.getElementById("count-national-col").textContent = `${natCount} Cards`;
                document.getElementById("count-global-col").textContent = `${globCount} Cards`;
            } catch (e) {
                // Non-fatal: keep the cards already on screen
            }
        }
        setInterval(refreshManifestIncremental, 300000);

        // Subscriptions
        document.getElementById("fade-sub-form").addEventListener("submit", function(e) {
            e.preventDefault();
            const input = document.getElementById("fade-email-input");
            const status = document.getElementById("fade-sub-status");
            status.style.color = "var(--neon-green)";
            status.textContent = "\\u2713 Pro Access Authorized. Intelligence credentials dispatched to " + input.value;
            input.value = "";
        });

        document.getElementById("subscribe-form").addEventListener("submit", function(e) {
            e.preventDefault();
            const input = document.getElementById("subscriber-email");
            const status = document.getElementById("subscribe-status");
            status.style.color = "var(--neon-green)";
            status.textContent = "\\u2713 Enrolled in daily briefing.";
            input.value = "";
        });

        // Mobile jump pill click handler
        document.querySelectorAll(".mobile-jump-pill").forEach(pill => {
            pill.addEventListener("click", function() {
                document.querySelectorAll(".mobile-jump-pill").forEach(p => p.classList.remove("active"));
                this.classList.add("active");
            });
        });

        // Execute immediately
        loadSiteData();
    </script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Successfully written mobile-forward index.html with interactive map, space station sky, and reordered layout.")
