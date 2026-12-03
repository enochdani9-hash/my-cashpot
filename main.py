from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse, Response

app = FastAPI(title="my Cashpot")

MANIFEST_DATA = {
    "name": "my Cashpot — Opportunities Hub",
    "short_name": "my Cashpot",
    "description": "Curated digital and income platforms directory with direct access links.",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "orientation": "portrait-primary",
    "background_color": "#04060d",
    "theme_color": "#04060d",
    "icons": [
        {
            "src": "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%23fde68a'/%3E%3Cstop offset='50%25' stop-color='%23f59e0b'/%3E%3Cstop offset='100%25' stop-color='%2338bdf8'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='512' height='512' rx='112' fill='%2304060d'/%3E%3Crect x='24' y='24' width='464' height='464' rx='92' fill='none' stroke='url(%23g)' stroke-width='16'/%3E%3Ctext x='50%25' y='56%25' text-anchor='middle' dominant-baseline='middle' font-family='sans-serif' font-weight='900' font-size='210' fill='url(%23g)'%3EMC%3C/text%3E%3C/svg%3E",
            "sizes": "192x192",
            "type": "image/svg+xml",
            "purpose": "any maskable",
        },
        {
            "src": "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%23fde68a'/%3E%3Cstop offset='50%25' stop-color='%23f59e0b'/%3E%3Cstop offset='100%25' stop-color='%2338bdf8'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='512' height='512' rx='112' fill='%2304060d'/%3E%3Crect x='24' y='24' width='464' height='464' rx='92' fill='none' stroke='url(%23g)' stroke-width='16'/%3E%3Ctext x='50%25' y='56%25' text-anchor='middle' dominant-baseline='middle' font-family='sans-serif' font-weight='900' font-size='210' fill='url(%23g)'%3EMC%3C/text%3E%3C/svg%3E",
            "sizes": "512x512",
            "type": "image/svg+xml",
            "purpose": "any maskable",
        },
    ],
}

SW_JS = """const CACHE_NAME = 'my-cashpot-v4';
const ASSETS_TO_CACHE = ['/', '/manifest.json'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS_TO_CACHE).catch(() => {}))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        const clone = response.clone();
        caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone)).catch(() => {});
        return response;
      })
      .catch(() => caches.match(event.request))
  );
});
"""

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
    <meta name="theme-color" content="#04060d">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta name="apple-mobile-web-app-title" content="my Cashpot">
    <title>my Cashpot — Curated Digital Opportunities</title>

    <link rel="manifest" href="/manifest.json">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet">

    <style>
        :root {
            --bg-base: #04060d;
            --glass-bg: rgba(255, 255, 255, 0.048);
            --glass-bg-hover: rgba(255, 255, 255, 0.082);
            --glass-border: rgba(255, 255, 255, 0.11);
            --glass-border-hover: rgba(255, 255, 255, 0.25);
            --glass-highlight: inset 0 1px 0 rgba(255, 255, 255, 0.15);

            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --text-dim: #64748b;

            --gold: #fbbf24;
            --gold-soft: rgba(251, 191, 36, 0.14);
            --cyan: #38bdf8;
            --cyan-soft: rgba(56, 189, 248, 0.14);
            --purple: #c084fc;
            --purple-soft: rgba(192, 132, 252, 0.14);
            --emerald: #34d399;
            --emerald-soft: rgba(52, 211, 153, 0.14);

            --radius-xl: 26px;
            --radius-lg: 20px;
            --radius-md: 14px;
            --transition: all 0.28s cubic-bezier(0.16, 1, 0.3, 1);
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            -webkit-tap-highlight-color: transparent;
        }

        html { scroll-behavior: smooth; }

        body {
            font-family: 'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--bg-base);
            color: var(--text-primary);
            min-height: 100vh;
            line-height: 1.55;
            overflow-x: hidden;
            -webkit-font-smoothing: antialiased;
            padding-bottom: env(safe-area-inset-bottom, 0px);
        }

        .mesh-bg {
            position: fixed;
            inset: 0;
            z-index: 0;
            overflow: hidden;
            pointer-events: none;
            background: radial-gradient(circle at 50% 0%, #0c1328 0%, #04060d 72%);
        }

        .orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(105px);
            opacity: 0.42;
            animation: floatOrb 22s ease-in-out infinite alternate;
        }

        .orb-1 {
            width: 520px; height: 520px;
            background: radial-gradient(circle, rgba(251, 191, 36, 0.36), transparent 70%);
            top: -170px; left: -130px;
        }

        .orb-2 {
            width: 580px; height: 580px;
            background: radial-gradient(circle, rgba(56, 189, 248, 0.32), transparent 70%);
            top: 100px; right: -180px;
            animation-delay: -6s;
        }

        .orb-3 {
            width: 500px; height: 500px;
            background: radial-gradient(circle, rgba(168, 85, 247, 0.28), transparent 70%);
            bottom: -140px; left: 18%;
            animation-delay: -12s;
        }

        @keyframes floatOrb {
            0% { transform: translate(0, 0) scale(1); }
            50% { transform: translate(30px, -22px) scale(1.06); }
            100% { transform: translate(-22px, 28px) scale(0.96); }
        }

        .grid-overlay {
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.022) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.022) 1px, transparent 1px);
            background-size: 56px 56px;
            mask-image: radial-gradient(ellipse at 50% 18%, black 22%, transparent 80%);
            -webkit-mask-image: radial-gradient(ellipse at 50% 18%, black 22%, transparent 80%);
        }

        .glass {
            background: var(--glass-bg);
            backdrop-filter: blur(24px) saturate(165%);
            -webkit-backdrop-filter: blur(24px) saturate(165%);
            border: 1px solid var(--glass-border);
            box-shadow: var(--glass-highlight), 0 18px 42px rgba(0, 0, 0, 0.36);
        }

        .navbar-wrap {
            position: sticky;
            top: 12px;
            z-index: 100;
            max-width: 1120px;
            margin: 12px auto 0;
            padding: 0 16px;
        }

        .navbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            padding: 10px 14px 10px 18px;
            border-radius: 999px;
            background: rgba(9, 13, 25, 0.68);
            backdrop-filter: blur(24px) saturate(180%);
            -webkit-backdrop-filter: blur(24px) saturate(180%);
            border: 1px solid rgba(255, 255, 255, 0.13);
            box-shadow: var(--glass-highlight), 0 12px 32px rgba(0, 0, 0, 0.45);
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 9px;
            text-decoration: none;
            color: #ffffff;
            font-family: 'Syne', sans-serif;
            font-weight: 800;
            font-size: 1.05rem;
            letter-spacing: -0.4px;
            white-space: nowrap;
        }

        .logo-dot {
            width: 10px; height: 10px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--gold), var(--cyan));
            box-shadow: 0 0 14px var(--gold);
            flex-shrink: 0;
        }

        .nav-links {
            display: none;
            align-items: center;
            gap: 24px;
        }

        @media (min-width: 820px) {
            .nav-links { display: flex; }
        }

        .nav-links a {
            color: var(--text-secondary);
            text-decoration: none;
            font-size: 0.86rem;
            font-weight: 600;
            transition: var(--transition);
        }

        .nav-links a:hover { color: #ffffff; }

        .nav-right {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .btn-install-nav {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            border: 1px solid rgba(56, 189, 248, 0.4);
            background: rgba(56, 189, 248, 0.14);
            color: #e0f2fe;
            font-family: inherit;
            font-size: 0.76rem;
            font-weight: 700;
            padding: 8px 14px;
            border-radius: 999px;
            cursor: pointer;
            transition: var(--transition);
            white-space: nowrap;
        }

        .btn-install-nav:hover {
            background: rgba(56, 189, 248, 0.26);
            transform: translateY(-1px);
        }

        .nav-cta {
            display: none;
            text-decoration: none;
            font-size: 0.78rem;
            font-weight: 700;
            color: #05070e;
            background: linear-gradient(135deg, #fde68a, #f59e0b);
            padding: 8px 16px;
            border-radius: 999px;
            transition: var(--transition);
            box-shadow: 0 4px 16px rgba(245, 158, 11, 0.35);
            white-space: nowrap;
        }

        @media (min-width: 480px) {
            .nav-cta { display: inline-flex; }
        }

        .nav-cta:hover { transform: translateY(-1px); filter: brightness(1.06); }

        .container {
            position: relative;
            z-index: 1;
            max-width: 1120px;
            margin: 0 auto;
            padding: 36px 16px 96px;
        }

        @media (min-width: 768px) {
            .container { padding: 52px 24px 104px; }
        }

        .hero {
            text-align: center;
            max-width: 780px;
            margin: 0 auto 38px;
        }

        .hero-pill {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 7px 15px;
            border-radius: 999px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 1px;
            text-transform: uppercase;
            color: var(--gold);
            background: rgba(251, 191, 36, 0.1);
            border: 1px solid rgba(251, 191, 36, 0.28);
            backdrop-filter: blur(12px);
            margin-bottom: 20px;
        }

        .hero h1 {
            font-family: 'Syne', sans-serif;
            font-size: clamp(2.1rem, 7.5vw, 4.15rem);
            font-weight: 800;
            line-height: 1.04;
            letter-spacing: -1.5px;
            margin-bottom: 16px;
            background: linear-gradient(180deg, #ffffff 30%, #94a3b8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero h1 span {
            background: linear-gradient(135deg, #fde68a 0%, #f59e0b 48%, #38bdf8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero p {
            font-size: clamp(0.94rem, 2.2vw, 1.06rem);
            color: var(--text-secondary);
            max-width: 560px;
            margin: 0 auto 28px;
            line-height: 1.65;
        }

        .hero-actions {
            display: flex;
            flex-direction: column;
            gap: 12px;
            max-width: 420px;
            margin: 0 auto;
        }

        @media (min-width: 520px) {
            .hero-actions {
                flex-direction: row;
                justify-content: center;
                max-width: none;
            }
        }

        .btn-primary {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            text-decoration: none;
            padding: 15px 26px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 0.92rem;
            color: #05070e;
            background: linear-gradient(135deg, #fde68a, #f59e0b);
            box-shadow: 0 10px 28px rgba(245, 158, 11, 0.3);
            transition: var(--transition);
            min-height: 50px;
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 14px 36px rgba(245, 158, 11, 0.44);
        }

        .btn-glass {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            text-decoration: none;
            padding: 15px 26px;
            border-radius: 14px;
            font-family: inherit;
            font-weight: 600;
            font-size: 0.92rem;
            color: #ffffff;
            background: rgba(255, 255, 255, 0.06);
            backdrop-filter: blur(18px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: var(--glass-highlight);
            cursor: pointer;
            transition: var(--transition);
            min-height: 50px;
        }

        .btn-glass:hover {
            background: rgba(255, 255, 255, 0.12);
            border-color: rgba(255, 255, 255, 0.28);
            transform: translateY(-2px);
        }

        .bento-dock {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
            margin-bottom: 28px;
        }

        .bento-dock .dock-item:last-child { grid-column: span 2; }

        @media (min-width: 900px) {
            .bento-dock { grid-template-columns: repeat(5, 1fr); gap: 14px; }
            .bento-dock .dock-item:last-child { grid-column: span 1; }
        }

        .dock-item {
            text-decoration: none;
            padding: 16px 14px;
            border-radius: var(--radius-lg);
            display: flex;
            flex-direction: column;
            gap: 3px;
            transition: var(--transition);
        }

        .dock-item:hover {
            background: var(--glass-bg-hover);
            border-color: var(--glass-border-hover);
            transform: translateY(-3px);
        }

        .dock-kicker {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.66rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }

        .dock-name {
            font-family: 'Syne', sans-serif;
            font-size: 1.02rem;
            font-weight: 700;
            color: #ffffff;
        }

        .dock-sub { font-size: 0.74rem; color: var(--text-secondary); }

        .c-gold { color: var(--gold); }
        .c-purple { color: var(--purple); }
        .c-cyan { color: var(--cyan); }
        .c-emerald { color: var(--emerald); }

        .notice-bar {
            display: flex;
            align-items: flex-start;
            gap: 12px;
            padding: 14px 18px;
            border-radius: var(--radius-md);
            background: rgba(251, 191, 36, 0.06);
            border: 1px solid rgba(251, 191, 36, 0.22);
            backdrop-filter: blur(14px);
            font-size: 0.82rem;
            color: #fde68a;
            margin-bottom: 48px;
            line-height: 1.5;
        }

        .section-header {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            margin-bottom: 28px;
        }

        .section-eyebrow {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 1.6px;
            text-transform: uppercase;
            color: var(--cyan);
            margin-bottom: 8px;
        }

        .section-title {
            font-family: 'Syne', sans-serif;
            font-size: clamp(1.6rem, 4.5vw, 2.35rem);
            font-weight: 800;
            letter-spacing: -0.6px;
            margin-bottom: 8px;
        }

        .section-sub {
            font-size: 0.9rem;
            color: var(--text-secondary);
            max-width: 520px;
        }

        .platforms-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 18px;
            margin-bottom: 56px;
        }

        @media (min-width: 768px) {
            .platforms-grid { grid-template-columns: repeat(2, 1fr); gap: 22px; }
            .platform-card.featured-span {
                grid-column: span 2;
                display: grid;
                grid-template-columns: 1.25fr 1fr;
                gap: 28px;
                align-items: center;
            }
        }

        .platform-card {
            border-radius: var(--radius-xl);
            padding: 22px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: relative;
            overflow: hidden;
            transition: var(--transition);
        }

        @media (min-width: 768px) {
            .platform-card { padding: 28px; }
        }

        .platform-card:hover {
            background: var(--glass-bg-hover);
            border-color: var(--glass-border-hover);
            transform: translateY(-4px);
            box-shadow: var(--glass-highlight), 0 24px 55px rgba(0, 0, 0, 0.5);
        }

        .platform-card.featured-span {
            border-color: rgba(251, 191, 36, 0.32);
            background: linear-gradient(135deg, rgba(251, 191, 36, 0.08), rgba(255, 255, 255, 0.03));
        }

        .card-badges {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 14px;
        }

        .badge {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.66rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.6px;
            padding: 5px 11px;
            border-radius: 999px;
        }

        .badge-gold { background: var(--gold-soft); color: var(--gold); border: 1px solid rgba(251, 191, 36, 0.3); }
        .badge-purple { background: var(--purple-soft); color: var(--purple); border: 1px solid rgba(192, 132, 252, 0.3); }
        .badge-cyan { background: var(--cyan-soft); color: var(--cyan); border: 1px solid rgba(56, 189, 248, 0.3); }
        .badge-emerald { background: var(--emerald-soft); color: var(--emerald); border: 1px solid rgba(52, 211, 153, 0.3); }
        .badge-glass { background: rgba(255, 255, 255, 0.06); color: var(--text-secondary); border: 1px solid rgba(255, 255, 255, 0.1); }

        .card-title {
            font-family: 'Syne', sans-serif;
            font-size: 1.5rem;
            font-weight: 800;
            letter-spacing: -0.4px;
            margin-bottom: 4px;
        }

        .card-tagline { font-size: 0.88rem; font-weight: 600; margin-bottom: 12px; }
        .card-desc { font-size: 0.9rem; color: #cbd5e1; margin-bottom: 16px; line-height: 1.6; }

        .focus-panel {
            background: rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: var(--radius-md);
            padding: 13px 15px;
            margin-bottom: 16px;
        }

        .focus-label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.64rem;
            text-transform: uppercase;
            letter-spacing: 0.9px;
            color: var(--text-dim);
            margin-bottom: 2px;
        }

        .focus-value { font-size: 0.98rem; font-weight: 700; color: #ffffff; }

        .feature-list {
            list-style: none;
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-bottom: 20px;
            font-size: 0.85rem;
            color: #e2e8f0;
        }

        .feature-list li { display: flex; align-items: center; gap: 10px; }

        .check-dot {
            width: 18px; height: 18px;
            border-radius: 50%;
            background: rgba(52, 211, 153, 0.14);
            color: var(--emerald);
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 0.68rem;
            font-weight: 800;
            flex-shrink: 0;
        }

        .code-copy-box {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            background: rgba(56, 189, 248, 0.09);
            border: 1px dashed rgba(56, 189, 248, 0.42);
            border-radius: 12px;
            padding: 10px 14px;
            margin-bottom: 16px;
        }

        .code-text {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.84rem;
            font-weight: 700;
            color: var(--cyan);
        }

        .btn-mini-copy {
            background: rgba(56, 189, 248, 0.2);
            border: 1px solid rgba(56, 189, 248, 0.38);
            color: #ffffff;
            font-family: inherit;
            font-size: 0.74rem;
            font-weight: 700;
            padding: 6px 12px;
            border-radius: 8px;
            cursor: pointer;
            transition: var(--transition);
        }

        .btn-mini-copy:hover { background: rgba(56, 189, 248, 0.34); }

        .card-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            width: 100%;
            min-height: 50px;
            text-decoration: none;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 0.9rem;
            transition: var(--transition);
        }

        .card-btn:hover { transform: translateY(-2px); filter: brightness(1.08); }

        .btn-fill-gold { background: linear-gradient(135deg, #fde68a, #f59e0b); color: #05070e; box-shadow: 0 8px 24px rgba(245, 158, 11, 0.25); }
        .btn-fill-purple { background: linear-gradient(135deg, #d8b4fe, #a855f7); color: #0b0614; box-shadow: 0 8px 24px rgba(168, 85, 247, 0.25); }
        .btn-fill-cyan { background: linear-gradient(135deg, #7dd3fc, #0ea5e9); color: #04101a; box-shadow: 0 8px 24px rgba(14, 165, 233, 0.25); }
        .btn-fill-emerald { background: linear-gradient(135deg, #6ee7b7, #10b981); color: #03140e; box-shadow: 0 8px 24px rgba(16, 185, 129, 0.25); }

        .compare-desktop {
            display: none;
            border-radius: var(--radius-xl);
            overflow: hidden;
            margin-bottom: 56px;
        }

        @media (min-width: 768px) {
            .compare-desktop { display: block; }
        }

        .compare-table { width: 100%; border-collapse: collapse; text-align: left; }

        .compare-table th {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-secondary);
            padding: 18px 22px;
            background: rgba(255, 255, 255, 0.03);
            border-bottom: 1px solid var(--glass-border);
        }

        .compare-table td {
            padding: 18px 22px;
            font-size: 0.88rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
            vertical-align: middle;
        }

        .compare-table tr:last-child td { border-bottom: none; }
        .compare-table tbody tr:hover { background: rgba(255, 255, 255, 0.035); }

        .table-name { font-family: 'Syne', sans-serif; font-weight: 700; font-size: 0.98rem; }

        .table-link {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.74rem;
            font-weight: 700;
            color: #ffffff;
            text-decoration: none;
            padding: 7px 13px;
            border-radius: 9px;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.14);
            transition: var(--transition);
            white-space: nowrap;
        }

        .table-link:hover { background: rgba(255, 255, 255, 0.18); }

        .compare-mobile {
            display: flex;
            flex-direction: column;
            gap: 12px;
            margin-bottom: 48px;
        }

        @media (min-width: 768px) {
            .compare-mobile { display: none; }
        }

        .cm-card {
            border-radius: var(--radius-lg);
            padding: 16px;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .cm-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; }

        .cm-meta {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 8px;
            padding-top: 8px;
            border-top: 1px solid rgba(255, 255, 255, 0.07);
            font-size: 0.8rem;
        }

        .cm-label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.62rem;
            text-transform: uppercase;
            color: var(--text-dim);
        }

        .utility-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 18px;
            margin-bottom: 52px;
        }

        @media (min-width: 768px) {
            .utility-grid { grid-template-columns: 1.2fr 1fr; gap: 22px; }
        }

        .utility-card {
            border-radius: var(--radius-xl);
            padding: 24px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .utility-card h3 { font-family: 'Syne', sans-serif; font-size: 1.32rem; font-weight: 800; margin-bottom: 6px; }
        .utility-card p { font-size: 0.88rem; color: var(--text-secondary); margin-bottom: 18px; }

        .builder-row { display: flex; flex-direction: column; gap: 10px; }

        @media (min-width: 520px) {
            .builder-row { flex-direction: row; }
        }

        .glass-input {
            flex: 1;
            min-height: 48px;
            background: rgba(0, 0, 0, 0.38);
            border: 1px solid rgba(255, 255, 255, 0.14);
            color: #ffffff;
            padding: 12px 16px;
            border-radius: 12px;
            font-family: inherit;
            font-size: 0.92rem;
            outline: none;
            transition: var(--transition);
        }

        .glass-input:focus { border-color: var(--gold); background: rgba(0, 0, 0, 0.55); }

        .btn-generate {
            min-height: 48px;
            background: linear-gradient(135deg, #fde68a, #f59e0b);
            color: #05070e;
            border: none;
            padding: 12px 22px;
            border-radius: 12px;
            font-family: inherit;
            font-weight: 700;
            font-size: 0.88rem;
            cursor: pointer;
            transition: var(--transition);
            white-space: nowrap;
        }

        .btn-generate:hover { filter: brightness(1.06); }

        .promo-output {
            display: none;
            margin-top: 12px;
            padding: 12px 14px;
            border-radius: 12px;
            background: rgba(52, 211, 153, 0.1);
            border: 1px solid rgba(52, 211, 153, 0.3);
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.76rem;
            color: #6ee7b7;
            word-break: break-all;
        }

        .comm-buttons { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }

        .btn-social {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            min-height: 50px;
            padding: 12px 16px;
            border-radius: 14px;
            text-decoration: none;
            font-weight: 700;
            font-size: 0.88rem;
            color: #ffffff;
            transition: var(--transition);
            backdrop-filter: blur(12px);
        }

        .btn-social:hover { transform: translateY(-2px); }
        .btn-tg { background: rgba(0, 136, 204, 0.22); border: 1px solid rgba(0, 136, 204, 0.48); }
        .btn-wa { background: rgba(37, 211, 102, 0.2); border: 1px solid rgba(37, 211, 102, 0.45); }
        .comm-note { margin-top: 12px; font-size: 0.76rem; color: var(--text-dim); }

        .pwa-banner {
            display: none;
            position: fixed;
            left: 16px; right: 16px;
            bottom: calc(16px + env(safe-area-inset-bottom, 0px));
            max-width: 480px;
            margin: 0 auto;
            z-index: 150;
            border-radius: 18px;
            padding: 14px 16px;
            background: rgba(11, 16, 30, 0.86);
            backdrop-filter: blur(26px) saturate(180%);
            -webkit-backdrop-filter: blur(26px) saturate(180%);
            border: 1px solid rgba(56, 189, 248, 0.35);
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65);
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }

        .pwa-banner.show { display: flex; }
        .pwa-info { font-size: 0.82rem; line-height: 1.35; }
        .pwa-info strong { display: block; font-family: 'Syne', sans-serif; font-size: 0.92rem; color: #ffffff; }
        .pwa-info span { color: var(--text-secondary); font-size: 0.76rem; }
        .pwa-actions { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }

        .btn-pwa-go {
            background: linear-gradient(135deg, #7dd3fc, #0ea5e9);
            color: #04101a;
            border: none;
            padding: 9px 14px;
            border-radius: 10px;
            font-family: inherit;
            font-weight: 700;
            font-size: 0.78rem;
            cursor: pointer;
        }

        .btn-pwa-close {
            background: rgba(255, 255, 255, 0.08);
            color: var(--text-secondary);
            border: none;
            width: 32px; height: 32px;
            border-radius: 50%;
            font-size: 1rem;
            cursor: pointer;
        }

        .toast {
            display: none;
            position: fixed;
            left: 50%; bottom: 24px;
            transform: translateX(-50%);
            z-index: 200;
            max-width: 92vw;
            width: 400px;
            padding: 14px 18px;
            border-radius: 14px;
            background: rgba(12, 18, 34, 0.94);
            border: 1px solid rgba(251, 191, 36, 0.35);
            color: #f8fafc;
            font-size: 0.82rem;
            text-align: center;
            box-shadow: 0 18px 45px rgba(0, 0, 0, 0.7);
            backdrop-filter: blur(18px);
        }

        .toast.show { display: block; }

        .footer {
            text-align: center;
            padding-top: 24px;
            border-top: 1px solid rgba(255, 255, 255, 0.08);
            color: var(--text-dim);
            font-size: 0.8rem;
            display: flex;
            flex-direction: column;
            gap: 6px;
            align-items: center;
        }

        .footer strong { color: var(--text-secondary); font-family: 'Syne', sans-serif; letter-spacing: 0.3px; }
    </style>
</head>
<body>
    <div class="mesh-bg">
        <div class="orb orb-1"></div>
        <div class="orb orb-2"></div>
        <div class="orb orb-3"></div>
    </div>
    <div class="grid-overlay"></div>

    <div class="navbar-wrap">
        <nav class="navbar">
            <a href="#" class="logo">
                <span class="logo-dot"></span>
                my Cashpot
            </a>
            <div class="nav-links">
                <a href="#platforms">Platforms</a>
                <a href="#compare">Compare</a>
                <a href="#builder">Link Builder</a>
                <a href="#community">Community</a>
            </div>
            <div class="nav-right">
                <button type="button" class="btn-install-nav" onclick="triggerInstall()">⬇ Install App</button>
                <a href="#platforms" class="nav-cta">Explore</a>
            </div>
        </nav>
    </div>

    <main class="container">
        <header class="hero">
            <div class="hero-pill">✦ Curated Opportunities Hub</div>
            <h1>Five Platforms.<br><span>One Clean Hub.</span></h1>
            <p>Explore five digital and income platforms side by side, copy registration codes in one tap, and jump straight to the official links on desktop or Android.</p>
            <div class="hero-actions">
                <a href="#platforms" class="btn-primary">Explore All 5 Platforms ↓</a>
                <button type="button" class="btn-glass" onclick="triggerInstall()">Install my Cashpot App</button>
            </div>
        </header>

        <section class="bento-dock" aria-label="Quick navigation">
            <a href="#mode" class="dock-item glass">
                <span class="dock-kicker c-gold">01 • Data</span>
                <span class="dock-name">Mode Data</span>
                <span class="dock-sub">Data & Referrals</span>
            </a>
            <a href="#myagent" class="dock-item glass">
                <span class="dock-kicker c-purple">02 • AI Agent</span>
                <span class="dock-name">My Agent Studio</span>
                <span class="dock-sub">AI Plans & Payouts</span>
            </a>
            <a href="#plasvita" class="dock-item glass">
                <span class="dock-kicker c-cyan">03 • Plastics</span>
                <span class="dock-name">Plasvita</span>
                <span class="dock-sub">Code: PV170174</span>
            </a>
            <a href="#firstfinance" class="dock-item glass">
                <span class="dock-kicker c-emerald">04 • Assets</span>
                <span class="dock-name">1st Finance</span>
                <span class="dock-sub">Multi-Asset Portal</span>
            </a>
            <a href="#hypercodex" class="dock-item glass">
                <span class="dock-kicker c-gold">05 • Web3 / AI</span>
                <span class="dock-name">HyperCodex</span>
                <span class="dock-sub">AI & Yield Plans</span>
            </a>
        </section>

        <div class="notice-bar">
            <span>⚠️</span>
            <span><strong>Note:</strong> Online earning, AI yield, and digital asset platforms involve risk and changing terms. Always review each site's rules before committing funds.</span>
        </div>

        <section id="platforms">
            <div class="section-header">
                <span class="section-eyebrow">Featured Lineup</span>
                <h2 class="section-title">my Cashpot Platforms</h2>
                <p class="section-sub">Concise overview, core focus, and direct access link for every platform in the directory.</p>
            </div>

            <div class="platforms-grid">
                <article class="platform-card glass featured-span" id="mode">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-gold">★ Featured • Data & Rewards</span>
                            <span class="badge badge-glass">Referral Access</span>
                        </div>
                        <h3 class="card-title">Mode Data</h3>
                        <div class="card-tagline c-gold">Data Monetization & Referrals</div>
                        <p class="card-desc">Mode focuses on monetizing consented data and digital activity across its ecosystem, pairing participation with direct referral invite tracking.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Centered on consented data & app rewards</li>
                            <li><span class="check-dot">✓</span> Built-in referral tracking link</li>
                            <li><span class="check-dot">✓</span> Instant onboarding via official portal</li>
                        </ul>
                    </div>
                    <div>
                        <div class="focus-panel">
                            <div class="focus-label">Platform Focus</div>
                            <div class="focus-value">Consented Data & App Ecosystem</div>
                        </div>
                        <a href="https://data.mode.inc/referrals?ref=UcopnrFAz849H1Ht" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-gold">Open Mode Data Link →</a>
                    </div>
                </article>

                <article class="platform-card glass" id="myagent">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-purple">AI Investment</span>
                            <span class="badge badge-glass">Scheduled Payouts</span>
                        </div>
                        <h3 class="card-title">My Agent Studio</h3>
                        <div class="card-tagline c-purple">AI Plans & Member Referrals</div>
                        <div class="focus-panel">
                            <div class="focus-label">Platform Focus</div>
                            <div class="focus-value">AI-Themed Payout Plans</div>
                        </div>
                        <p class="card-desc">My Agent Studio structures earning opportunities around AI-driven plans with scheduled payouts and team referral incentives.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Structured AI plan portfolio</li>
                            <li><span class="check-dot">✓</span> Direct referral onboarding link</li>
                            <li><span class="check-dot">✓</span> Review plan terms before participating</li>
                        </ul>
                    </div>
                    <a href="https://invest.my-agent.studio/r/DWECJT92" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-purple">Open My Agent Studio →</a>
                </article>

                <article class="platform-card glass" id="plasvita">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-cyan">Plastics & Recycling</span>
                            <span class="badge badge-glass">Invite Code</span>
                        </div>
                        <h3 class="card-title">Plasvita</h3>
                        <div class="card-tagline c-cyan">Recycling & HDPE Materials Focus</div>
                        <div class="focus-panel">
                            <div class="focus-label">Platform Focus</div>
                            <div class="focus-value">Plastics & Raw Material Initiatives</div>
                        </div>
                        <p class="card-desc">Plasvita highlights plastic recycling, raw materials, and HDPE-related initiatives with a dedicated registration invite code.</p>
                        <div class="code-copy-box">
                            <span class="code-text">CODE: PV170174</span>
                            <button type="button" class="btn-mini-copy" onclick="copyCode('PV170174', this)">Copy Code</button>
                        </div>
                    </div>
                    <a href="https://plasvita.com" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-cyan">Visit Plasvita (PV170174) →</a>
                </article>

                <article class="platform-card glass" id="firstfinance">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-emerald">Wealth & Assets</span>
                            <span class="badge badge-glass">Referral Sign-Up</span>
                        </div>
                        <h3 class="card-title">1st Finance</h3>
                        <div class="card-tagline c-emerald">Multi-Asset Strategy & Advisory</div>
                        <div class="focus-panel">
                            <div class="focus-label">Platform Focus</div>
                            <div class="focus-value">Diversified Asset Portfolio Portal</div>
                        </div>
                        <p class="card-desc">1st Finance highlights diversified asset strategies, portfolio dashboards, and advisory structures across digital and alternative assets.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Multi-asset strategy overview</li>
                            <li><span class="check-dot">✓</span> Direct referral sign-up flow</li>
                            <li><span class="check-dot">✓</span> Review disclosures & eligibility</li>
                        </ul>
                    </div>
                    <a href="https://1st.finance/signup?ref=KNR72EL" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-emerald">Sign Up on 1st Finance →</a>
                </article>

                <article class="platform-card glass" id="hypercodex">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-gold">Web3 & AI</span>
                            <span class="badge badge-glass">Multi-Tier Rewards</span>
                        </div>
                        <h3 class="card-title">HyperCodex</h3>
                        <div class="card-tagline c-gold">AI Ecosystem & Yield Plans</div>
                        <div class="focus-panel">
                            <div class="focus-label">Platform Focus</div>
                            <div class="focus-value">AI & Crypto Yield Dashboard</div>
                        </div>
                        <p class="card-desc">HyperCodex presents an AI and Web3-styled dashboard featuring scheduled yield plans, reinvestment options, and multi-tier referral bonuses.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> AI & Web3 dashboard experience</li>
                            <li><span class="check-dot">✓</span> Direct sign-up link ready below</li>
                            <li><span class="check-dot">✓</span> Evaluate risk carefully on yield plans</li>
                        </ul>
                    </div>
                    <a href="https://user.hypercodex.io/auth/sign-up/115774768" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-gold">Sign Up on HyperCodex →</a>
                </article>
            </div>
        </section>

        <section id="compare">
            <div class="section-header">
                <span class="section-eyebrow">Side-by-Side</span>
                <h2 class="section-title">Quick Comparison</h2>
                <p class="section-sub">Compare each platform's category, entry method, and core focus at a glance.</p>
            </div>

            <div class="compare-desktop glass">
                <table class="compare-table">
                    <thead>
                        <tr>
                            <th>Platform</th>
                            <th>Category</th>
                            <th>Access / Code</th>
                            <th>Overview</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td class="table-name c-gold">Mode Data</td>
                            <td>Data & Rewards</td>
                            <td>Referral Link</td>
                            <td style="color: var(--text-secondary);">Consented data & digital activity rewards.</td>
                            <td><a class="table-link" href="https://data.mode.inc/referrals?ref=UcopnrFAz849H1Ht" target="_blank" rel="noopener noreferrer">Open →</a></td>
                        </tr>
                        <tr>
                            <td class="table-name c-purple">My Agent Studio</td>
                            <td>AI Plans</td>
                            <td>Invite Link</td>
                            <td style="color: var(--text-secondary);">AI-themed plans with scheduled payouts.</td>
                            <td><a class="table-link" href="https://invest.my-agent.studio/r/DWECJT92" target="_blank" rel="noopener noreferrer">Open →</a></td>
                        </tr>
                        <tr>
                            <td class="table-name c-cyan">Plasvita</td>
                            <td>Plastics & HDPE</td>
                            <td><span style="font-family:'JetBrains Mono',monospace; color:var(--cyan);">PV170174</span></td>
                            <td style="color: var(--text-secondary);">Recycling & raw material initiatives.</td>
                            <td><a class="table-link" href="https://plasvita.com" target="_blank" rel="noopener noreferrer">Open →</a></td>
                        </tr>
                        <tr>
                            <td class="table-name c-emerald">1st Finance</td>
                            <td>Asset Advisory</td>
                            <td>Referral Link</td>
                            <td style="color: var(--text-secondary);">Multi-asset portfolio & advisory portal.</td>
                            <td><a class="table-link" href="https://1st.finance/signup?ref=KNR72EL" target="_blank" rel="noopener noreferrer">Open →</a></td>
                        </tr>
                        <tr>
                            <td class="table-name c-gold">HyperCodex</td>
                            <td>Web3 & AI</td>
                            <td>Sign-Up Link</td>
                            <td style="color: var(--text-secondary);">AI/crypto yield plans & referral tiers.</td>
                            <td><a class="table-link" href="https://user.hypercodex.io/auth/sign-up/115774768" target="_blank" rel="noopener noreferrer">Open →</a></td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div class="compare-mobile">
                <div class="cm-card glass">
                    <div class="cm-top">
                        <span class="table-name c-gold">Mode Data</span>
                        <a class="table-link" href="https://data.mode.inc/referrals?ref=UcopnrFAz849H1Ht" target="_blank" rel="noopener noreferrer">Open →</a>
                    </div>
                    <div class="cm-meta">
                        <div><div class="cm-label">Category</div>Data & Rewards</div>
                        <div><div class="cm-label">Access</div>Referral Link</div>
                    </div>
                </div>
                <div class="cm-card glass">
                    <div class="cm-top">
                        <span class="table-name c-purple">My Agent Studio</span>
                        <a class="table-link" href="https://invest.my-agent.studio/r/DWECJT92" target="_blank" rel="noopener noreferrer">Open →</a>
                    </div>
                    <div class="cm-meta">
                        <div><div class="cm-label">Category</div>AI Plans</div>
                        <div><div class="cm-label">Access</div>Invite Link</div>
                    </div>
                </div>
                <div class="cm-card glass">
                    <div class="cm-top">
                        <span class="table-name c-cyan">Plasvita</span>
                        <a class="table-link" href="https://plasvita.com" target="_blank" rel="noopener noreferrer">Open →</a>
                    </div>
                    <div class="cm-meta">
                        <div><div class="cm-label">Category</div>Plastics & HDPE</div>
                        <div><div class="cm-label">Code</div><span style="font-family:'JetBrains Mono',monospace; color:var(--cyan);">PV170174</span></div>
                    </div>
                </div>
                <div class="cm-card glass">
                    <div class="cm-top">
                        <span class="table-name c-emerald">1st Finance</span>
                        <a class="table-link" href="https://1st.finance/signup?ref=KNR72EL" target="_blank" rel="noopener noreferrer">Open →</a>
                    </div>
                    <div class="cm-meta">
                        <div><div class="cm-label">Category</div>Asset Advisory</div>
                        <div><div class="cm-label">Access</div>Referral Link</div>
                    </div>
                </div>
                <div class="cm-card glass">
                    <div class="cm-top">
                        <span class="table-name c-gold">HyperCodex</span>
                        <a class="table-link" href="https://user.hypercodex.io/auth/sign-up/115774768" target="_blank" rel="noopener noreferrer">Open →</a>
                    </div>
                    <div class="cm-meta">
                        <div><div class="cm-label">Category</div>Web3 & AI</div>
                        <div><div class="cm-label">Access</div>Sign-Up Link</div>
                    </div>
                </div>
            </div>
        </section>

        <section class="utility-grid">
            <div class="utility-card glass" id="builder">
                <div>
                    <h3>Promo Link Builder</h3>
                    <p>Create a shareable version of this hub with your own custom referral tag attached.</p>
                </div>
                <div>
                    <div class="builder-row">
                        <input type="text" id="promoTag" class="glass-input" placeholder="Enter your tag (e.g. vip)">
                        <button type="button" class="btn-generate" onclick="generatePromoLink()">Create & Copy</button>
                    </div>
                    <div id="promoOutput" class="promo-output"></div>
                </div>
            </div>

            <div class="utility-card glass" id="community">
                <div>
                    <h3>Community & Support</h3>
                    <p>Connect directly via Telegram or WhatsApp for updates and onboarding help.</p>
                </div>
                <div>
                    <div class="comm-buttons">
                        <a href="https://t.me/" target="_blank" rel="noopener noreferrer" class="btn-social btn-tg">Telegram</a>
                        <a href="https://wa.me/" target="_blank" rel="noopener noreferrer" class="btn-social btn-wa">WhatsApp</a>
                    </div>
                    <div class="comm-note">Direct channel links ready to update whenever your handles are set.</div>
                </div>
            </div>
        </section>

        <footer class="footer">
            <strong>my Cashpot</strong>
            <span>Curated Digital Opportunities Directory</span>
        </footer>
    </main>

    <div class="pwa-banner" id="pwaBanner">
        <div class="pwa-info">
            <strong>Install my Cashpot</strong>
            <span>Add to home screen for instant app access</span>
        </div>
        <div class="pwa-actions">
            <button type="button" class="btn-pwa-go" onclick="triggerInstall()">Install</button>
            <button type="button" class="btn-pwa-close" onclick="dismissBanner()" aria-label="Close">×</button>
        </div>
    </div>

    <div class="toast" id="installToast"></div>

    <script>
        if ('serviceWorker' in navigator) {
            window.addEventListener('load', () => {
                navigator.serviceWorker.register('/sw.js').catch(() => {});
            });
        }

        let deferredPrompt = null;

        window.addEventListener('beforeinstallprompt', (e) => {
            e.preventDefault();
            deferredPrompt = e;
            document.getElementById('pwaBanner').classList.add('show');
        });

        window.addEventListener('appinstalled', () => {
            deferredPrompt = null;
            document.getElementById('pwaBanner').classList.remove('show');
            showToast('✓ my Cashpot installed to your device!');
        });

        async function triggerInstall() {
            if (deferredPrompt) {
                deferredPrompt.prompt();
                const { outcome } = await deferredPrompt.userChoice;
                if (outcome === 'accepted') {
                    document.getElementById('pwaBanner').classList.remove('show');
                }
                deferredPrompt = null;
            } else {
                const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent);
                showToast(
                    isIOS
                        ? 'Tap Share ⎋ then "Add to Home Screen" to install.'
                        : 'Open your browser menu (⋮) and tap "Install app" or "Add to Home screen".'
                );
            }
        }

        function dismissBanner() {
            document.getElementById('pwaBanner').classList.remove('show');
        }

        function showToast(msg) {
            const toast = document.getElementById('installToast');
            toast.textContent = msg;
            toast.classList.add('show');
            setTimeout(() => toast.classList.remove('show'), 4200);
        }

        function copyCode(code, btnEl) {
            navigator.clipboard.writeText(code).then(() => {
                const orig = btnEl.textContent;
                btnEl.textContent = 'Copied ✓';
                setTimeout(() => { btnEl.textContent = orig; }, 1800);
            }).catch(() => {
                btnEl.textContent = code;
            });
        }

        function generatePromoLink() {
            const tag = document.getElementById('promoTag').value.trim();
            const base = window.location.origin + window.location.pathname;
            const fullUrl = tag ? `${base}?ref=${encodeURIComponent(tag)}` : base;
            const out = document.getElementById('promoOutput');

            navigator.clipboard.writeText(fullUrl).then(() => {
                out.style.display = 'block';
                out.innerHTML = `<strong>✓ Copied:</strong> ${fullUrl}`;
            }).catch(() => {
                out.style.display = 'block';
                out.innerHTML = `<strong>Link:</strong> ${fullUrl}`;
            });
        }
    </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
@app.get("/index.html", response_class=HTMLResponse)
async def serve_home():
    return HTMLResponse(content=HTML_CONTENT)


@app.get("/manifest.json")
async def serve_manifest():
    return JSONResponse(content=MANIFEST_DATA, media_type="application/manifest+json")


@app.get("/sw.js")
async def serve_sw():
    return Response(content=SW_JS, media_type="application/javascript")


@app.get("/health")
async def health():
    return {"status": "ok", "app": "my Cashpot"}
