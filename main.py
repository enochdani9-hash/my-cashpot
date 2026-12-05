import struct
import zlib
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse, Response

app = FastAPI(title="my Cashpot")


def make_icon_png(size: int = 192) -> bytes:
    """Generate a clean dark-and-gold PNG icon for iOS & Android home screens (zero extra dependencies)."""
    bg = (4, 6, 13, 255)
    gold = (251, 191, 36, 255)
    cyan = (56, 189, 248, 255)
    border = max(4, size // 24)
    inner = size // 4

    rows = []
    for y in range(size):
        row = bytearray([0])  # filter byte
        for x in range(size):
            in_border = (
                border <= x < size - border
                and border <= y < size - border
                and (
                    x < border * 2
                    or x >= size - border * 2
                    or y < border * 2
                    or y >= size - border * 2
                )
            )
            in_diamond = abs(x - size // 2) + abs(y - size // 2) < inner
            if in_diamond:
                px = gold if y < size // 2 else cyan
            elif in_border:
                px = gold
            else:
                px = bg
            row.extend(px)
        rows.append(bytes(row))

    raw = b"".join(rows)

    def chunk(tag: bytes, data: bytes) -> bytes:
        return (
            struct.pack("!I", len(data))
            + tag
            + data
            + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    ihdr = struct.pack("!IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


ICON_192 = make_icon_png(192)
ICON_512 = make_icon_png(512)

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
            "src": "/icon-192.png",
            "sizes": "192x192",
            "type": "image/png",
            "purpose": "any maskable",
        },
        {
            "src": "/icon-512.png",
            "sizes": "512x512",
            "type": "image/png",
            "purpose": "any maskable",
        },
    ],
}

SW_JS = """const CACHE_NAME = 'my-cashpot-v6';
const ASSETS_TO_CACHE = ['/', '/manifest.json', '/icon-192.png', '/apple-touch-icon.png'];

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

    <!-- iOS PWA Meta Tags -->
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta name="apple-mobile-web-app-title" content="my Cashpot">
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">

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

        .custom-ref-banner {
            display: none;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            padding: 13px 18px;
            border-radius: var(--radius-md);
            background: rgba(52, 211, 153, 0.1);
            border: 1px solid rgba(52, 211, 153, 0.32);
            backdrop-filter: blur(14px);
            font-size: 0.82rem;
            color: #a7f3d0;
            margin-bottom: 18px;
        }

        .custom-ref-banner.show { display: flex; }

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

        .utility-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 18px;
            margin-bottom: 52px;
        }

        @media (min-width: 820px) {
            .utility-grid { grid-template-columns: 1.45fr 1fr; gap: 22px; }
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

        .builder-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 10px;
            margin-bottom: 14px;
        }

        @media (min-width: 560px) {
            .builder-grid { grid-template-columns: 1fr 1fr; }
            .builder-grid .full-span { grid-column: span 2; }
        }

        .input-group label {
            display: block;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.65rem;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            color: var(--text-secondary);
            margin-bottom: 5px;
        }

        .glass-input {
            width: 100%;
            min-height: 44px;
            background: rgba(0, 0, 0, 0.38);
            border: 1px solid rgba(255, 255, 255, 0.14);
            color: #ffffff;
            padding: 10px 14px;
            border-radius: 12px;
            font-family: inherit;
            font-size: 0.86rem;
            outline: none;
            transition: var(--transition);
        }

        .glass-input:focus { border-color: var(--gold); background: rgba(0, 0, 0, 0.55); }

        .builder-actions {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }

        .btn-generate {
            flex: 1;
            min-height: 48px;
            background: linear-gradient(135deg, #fde68a, #f59e0b);
            color: #05070e;
            border: none;
            padding: 12px 20px;
            border-radius: 12px;
            font-family: inherit;
            font-weight: 700;
            font-size: 0.88rem;
            cursor: pointer;
            transition: var(--transition);
        }

        .btn-generate:hover { filter: brightness(1.06); }

        .btn-reset {
            min-height: 48px;
            background: rgba(255, 255, 255, 0.06);
            color: var(--text-secondary);
            border: 1px solid rgba(255, 255, 255, 0.14);
            padding: 12px 16px;
            border-radius: 12px;
            font-family: inherit;
            font-weight: 600;
            font-size: 0.84rem;
            cursor: pointer;
            transition: var(--transition);
        }

        .btn-reset:hover { color: #ffffff; background: rgba(255, 255, 255, 0.12); }

        .promo-output {
            display: none;
            margin-top: 12px;
            padding: 12px 14px;
            border-radius: 12px;
            background: rgba(52, 211, 153, 0.1);
            border: 1px solid rgba(52, 211, 153, 0.3);
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.74rem;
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

        /* Floating Android/Desktop PWA Banner */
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
            background: rgba(11, 16, 30, 0.88);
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

        /* iOS Install Modal */
        .ios-modal-overlay {
            display: none;
            position: fixed;
            inset: 0;
            z-index: 250;
            background: rgba(0, 0, 0, 0.75);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            align-items: flex-end;
            justify-content: center;
            padding: 16px;
        }

        .ios-modal-overlay.show { display: flex; }

        .ios-modal {
            width: 100%;
            max-width: 420px;
            border-radius: 24px;
            padding: 24px;
            background: rgba(12, 18, 34, 0.96);
            border: 1px solid rgba(56, 189, 248, 0.35);
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.8);
            margin-bottom: env(safe-area-inset-bottom, 8px);
        }

        .ios-modal h4 {
            font-family: 'Syne', sans-serif;
            font-size: 1.2rem;
            margin-bottom: 8px;
            color: #ffffff;
        }

        .ios-modal p {
            font-size: 0.85rem;
            color: var(--text-secondary);
            margin-bottom: 16px;
        }

        .ios-steps {
            list-style: none;
            display: flex;
            flex-direction: column;
            gap: 10px;
            margin-bottom: 18px;
            font-size: 0.86rem;
        }

        .ios-steps li {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.09);
            padding: 11px 14px;
            border-radius: 12px;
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
                <a href="#builder">My Referral Links</a>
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
            <p>Explore five digital and income platforms, check minimum deposits, customize with your own referral links, and install on Android, iOS, or Desktop.</p>
            <div class="hero-actions">
                <a href="#platforms" class="btn-primary">Explore All 5 Platforms ↓</a>
                <button type="button" class="btn-glass" onclick="triggerInstall()">Install my Cashpot App</button>
            </div>
        </header>

        <section class="bento-dock" aria-label="Quick navigation">
            <a href="#mode" class="dock-item glass">
                <span class="dock-kicker c-gold">01 • Free</span>
                <span class="dock-name">Mode Data</span>
                <span class="dock-sub">Data & Referrals</span>
            </a>
            <a href="#myagent" class="dock-item glass">
                <span class="dock-kicker c-purple">02 • Min $50+</span>
                <span class="dock-name">My Agent Studio</span>
                <span class="dock-sub">AI Plans & Payouts</span>
            </a>
            <a href="#plasvita" class="dock-item glass">
                <span class="dock-kicker c-cyan">03 • Min $50+</span>
                <span class="dock-name">Plasvita</span>
                <span class="dock-sub">1–3% Daily</span>
            </a>
            <a href="#firstfinance" class="dock-item glass">
                <span class="dock-kicker c-emerald">04 • Min $100+</span>
                <span class="dock-name">1st Finance</span>
                <span class="dock-sub">1–2.5% Daily</span>
            </a>
            <a href="#hypercodex" class="dock-item glass">
                <span class="dock-kicker c-gold">05 • Min $10+</span>
                <span class="dock-name">HyperCodex</span>
                <span class="dock-sub">AI & Yield Plans</span>
            </a>
        </section>

        <div class="custom-ref-banner" id="customRefBanner">
            <span>✓ Viewing a custom partner referral hub. All active links below are personalized.</span>
            <button type="button" class="btn-mini-copy" onclick="resetToDefaults()">Reset</button>
        </div>

        <div class="notice-bar">
            <span>⚠️</span>
            <span><strong>Note:</strong> Online earning, AI yield, and digital asset platforms involve risk and changing terms. Always review each site's rules before committing funds.</span>
        </div>

        <section id="platforms">
            <div class="section-header">
                <span class="section-eyebrow">Featured Lineup</span>
                <h2 class="section-title">my Cashpot Platforms</h2>
                <p class="section-sub">Overview, entry details, and direct access link for every platform.</p>
            </div>

            <div class="platforms-grid">
                <!-- 1. Mode Data -->
                <article class="platform-card glass featured-span" id="mode">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-gold">★ Featured • Data & Rewards</span>
                            <span class="badge badge-emerald">Free to Join</span>
                        </div>
                        <h3 class="card-title">Mode Data</h3>
                        <div class="card-tagline c-gold">Data Monetization & Referrals</div>
                        <p class="card-desc">Mode focuses on monetizing consented data and digital activity across its ecosystem, pairing participation with direct referral invite tracking.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Entry: <strong>Free</strong></li>
                            <li><span class="check-dot">✓</span> Centered on consented data & app rewards</li>
                            <li><span class="check-dot">✓</span> Instant onboarding via official portal</li>
                        </ul>
                    </div>
                    <div>
                        <div class="focus-panel">
                            <div class="focus-label">Entry Cost</div>
                            <div class="focus-value" style="color: var(--emerald);">Free</div>
                        </div>
                        <a id="link-mode" href="https://data.mode.inc/referrals?ref=UcopnrFAz849H1Ht" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-gold">Open Mode Data Link →</a>
                    </div>
                </article>

                <!-- 2. My Agent Studio -->
                <article class="platform-card glass" id="myagent">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-purple">AI Investment</span>
                            <span class="badge badge-glass">Min Deposit: $50+</span>
                        </div>
                        <h3 class="card-title">My Agent Studio</h3>
                        <div class="card-tagline c-purple">AI Plans & Member Referrals</div>
                        <div class="focus-panel">
                            <div class="focus-label">Minimum Deposit</div>
                            <div class="focus-value">$50 and above</div>
                        </div>
                        <p class="card-desc">My Agent Studio structures earning opportunities around AI-driven plans with scheduled payouts and team referral incentives.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Minimum deposit: <strong>$50 and above</strong></li>
                            <li><span class="check-dot">✓</span> Structured AI plan portfolio</li>
                            <li><span class="check-dot">✓</span> Direct referral onboarding link</li>
                        </ul>
                    </div>
                    <a id="link-myagent" href="https://invest.my-agent.studio/r/DWECJT92" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-purple">Open My Agent Studio →</a>
                </article>

                <!-- 3. Plasvita -->
                <article class="platform-card glass" id="plasvita">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-cyan">1–3% Daily Passive</span>
                            <span class="badge badge-glass">Min Deposit: $50+</span>
                        </div>
                        <h3 class="card-title">Plasvita</h3>
                        <div class="card-tagline c-cyan">Long-Term Capacity & Real Products</div>
                        <div class="focus-panel">
                            <div class="focus-label">Minimum Deposit</div>
                            <div class="focus-value">$50 and above • 1–3% Daily</div>
                        </div>
                        <p class="card-desc">Built on long-term capacity and real products. Earn passive income of 1–3% daily with a minimum deposit of $50 and above.</p>
                        <div class="code-copy-box">
                            <span class="code-text" id="plasvitaCodeDisplay">CODE: PV170174</span>
                            <button type="button" class="btn-mini-copy" onclick="copyCurrentPlasvitaCode(this)">Copy Code</button>
                        </div>
                    </div>
                    <a id="link-plasvita" href="https://plasvita.com" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-cyan">Visit Plasvita (<span id="plasvitaBtnCode">PV170174</span>) →</a>
                </article>

                <!-- 4. 1st Finance -->
                <article class="platform-card glass" id="firstfinance">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-emerald">1–2.5% Daily Passive</span>
                            <span class="badge badge-glass">Min Deposit: $100+</span>
                        </div>
                        <h3 class="card-title">1st Finance</h3>
                        <div class="card-tagline c-emerald">Sustainable Online Products & Services</div>
                        <div class="focus-panel">
                            <div class="focus-label">Minimum Deposit</div>
                            <div class="focus-value">$100 and above • 1–2.5% Daily</div>
                        </div>
                        <p class="card-desc">Built on long-term capacity, real products, and services online. Earn passive income of 1–2.5% daily — a new long-term sustainable way to make money.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Minimum deposit: <strong>$100 and above</strong></li>
                            <li><span class="check-dot">✓</span> Earn 1–2.5% daily passive income</li>
                            <li><span class="check-dot">✓</span> Built on real online products & services</li>
                        </ul>
                    </div>
                    <a id="link-firstfinance" href="https://1st.finance/signup?ref=KNR72EL" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-emerald">Sign Up on 1st Finance →</a>
                </article>

                <!-- 5. HyperCodex -->
                <article class="platform-card glass" id="hypercodex">
                    <div>
                        <div class="card-badges">
                            <span class="badge badge-gold">Web3 & AI</span>
                            <span class="badge badge-glass">Min Deposit: $10+</span>
                        </div>
                        <h3 class="card-title">HyperCodex</h3>
                        <div class="card-tagline c-gold">AI Ecosystem & Yield Plans</div>
                        <div class="focus-panel">
                            <div class="focus-label">Minimum Deposit</div>
                            <div class="focus-value">$10 and above</div>
                        </div>
                        <p class="card-desc">HyperCodex presents an AI and Web3-styled dashboard featuring scheduled yield plans, reinvestment options, and multi-tier referral bonuses.</p>
                        <ul class="feature-list">
                            <li><span class="check-dot">✓</span> Minimum deposit: <strong>$10 and above</strong></li>
                            <li><span class="check-dot">✓</span> AI & Web3 dashboard experience</li>
                            <li><span class="check-dot">✓</span> Direct sign-up link ready below</li>
                        </ul>
                    </div>
                    <a id="link-hypercodex" href="https://user.hypercodex.io/auth/sign-up/115774768" target="_blank" rel="noopener noreferrer" class="card-btn btn-fill-gold">Sign Up on HyperCodex →</a>
                </article>
            </div>
        </section>

        <section class="utility-grid">
            <!-- Custom Referral Link Builder -->
            <div class="utility-card glass" id="builder">
                <div>
                    <h3>Add Your Own Referral Links</h3>
                    <p>Paste your own referral link or code for any of the 5 sites below to create your personal shareable my Cashpot hub.</p>
                </div>
                <div>
                    <div class="builder-grid">
                        <div class="input-group">
                            <label for="in-mode">Mode Data Link</label>
                            <input type="url" id="in-mode" class="glass-input" placeholder="https://data.mode.inc/referrals?ref=...">
                        </div>
                        <div class="input-group">
                            <label for="in-myagent">My Agent Studio Link</label>
                            <input type="url" id="in-myagent" class="glass-input" placeholder="https://invest.my-agent.studio/r/...">
                        </div>
                        <div class="input-group">
                            <label for="in-plasvita">Plasvita Invite Code</label>
                            <input type="text" id="in-plasvita" class="glass-input" placeholder="e.g. PV170174">
                        </div>
                        <div class="input-group">
                            <label for="in-firstfinance">1st Finance Link</label>
                            <input type="url" id="in-firstfinance" class="glass-input" placeholder="https://1st.finance/signup?ref=...">
                        </div>
                        <div class="input-group full-span">
                            <label for="in-hypercodex">HyperCodex Link</label>
                            <input type="url" id="in-hypercodex" class="glass-input" placeholder="https://user.hypercodex.io/auth/sign-up/...">
                        </div>
                    </div>
                    <div class="builder-actions">
                        <button type="button" class="btn-generate" onclick="buildCustomHub()">Apply & Copy My Hub Link</button>
                        <button type="button" class="btn-reset" onclick="resetToDefaults()">Reset</button>
                    </div>
                    <div id="promoOutput" class="promo-output"></div>
                </div>
            </div>

            <!-- Community -->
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

    <!-- Android / Desktop PWA Install Banner -->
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

    <!-- iOS Install Guide Modal -->
    <div class="ios-modal-overlay" id="iosModal" onclick="closeIosModal(event)">
        <div class="ios-modal">
            <h4>Install on iPhone / iPad</h4>
            <p>Install my Cashpot directly to your iOS Home Screen in 2 quick steps:</p>
            <ul class="ios-steps">
                <li><strong>1.</strong> Tap the <strong>Share</strong> button (⎋) at the bottom of Safari.</li>
                <li><strong>2.</strong> Scroll down and tap <strong>Add to Home Screen</strong>, then tap <strong>Add</strong>.</li>
            </ul>
            <button type="button" class="btn-generate" style="width:100%;" onclick="document.getElementById('iosModal').classList.remove('show')">Got It</button>
        </div>
    </div>

    <div class="toast" id="installToast"></div>

    <script>
        const DEFAULTS = {
            mode: "https://data.mode.inc/referrals?ref=UcopnrFAz849H1Ht",
            myagent: "https://invest.my-agent.studio/r/DWECJT92",
            plasvita: "PV170174",
            firstfinance: "https://1st.finance/signup?ref=KNR72EL",
            hypercodex: "https://user.hypercodex.io/auth/sign-up/115774768"
        };

        let activePlasvitaCode = DEFAULTS.plasvita;

        function isSafeUrl(val) {
            try {
                const u = new URL(val);
                return u.protocol === 'https:' || u.protocol === 'http:';
            } catch {
                return false;
            }
        }

        function applyCustomLinks(cfg, showBanner) {
            const modeUrl = cfg.mode && isSafeUrl(cfg.mode) ? cfg.mode : DEFAULTS.mode;
            const agentUrl = cfg.myagent && isSafeUrl(cfg.myagent) ? cfg.myagent : DEFAULTS.myagent;
            const plasCode = cfg.plasvita ? cfg.plasvita.trim() : DEFAULTS.plasvita;
            const finUrl = cfg.firstfinance && isSafeUrl(cfg.firstfinance) ? cfg.firstfinance : DEFAULTS.firstfinance;
            const hyperUrl = cfg.hypercodex && isSafeUrl(cfg.hypercodex) ? cfg.hypercodex : DEFAULTS.hypercodex;

            document.getElementById('link-mode').href = modeUrl;
            document.getElementById('link-myagent').href = agentUrl;
            document.getElementById('link-firstfinance').href = finUrl;
            document.getElementById('link-hypercodex').href = hyperUrl;

            activePlasvitaCode = plasCode;
            document.getElementById('plasvitaCodeDisplay').textContent = `CODE: ${plasCode}`;
            document.getElementById('plasvitaBtnCode').textContent = plasCode;

            if (showBanner) {
                document.getElementById('customRefBanner').classList.add('show');
            }
        }

        // Load custom referral links from URL params on startup
        (function initFromUrl() {
            const params = new URLSearchParams(window.location.search);
            const cfg = {
                mode: params.get('mode') || '',
                myagent: params.get('agent') || '',
                plasvita: params.get('plasvita') || '',
                firstfinance: params.get('finance') || '',
                hypercodex: params.get('hyper') || ''
            };
            const hasAny = Object.values(cfg).some(Boolean);
            if (hasAny) {
                applyCustomLinks(cfg, true);
                document.getElementById('in-mode').value = cfg.mode;
                document.getElementById('in-myagent').value = cfg.myagent;
                document.getElementById('in-plasvita').value = cfg.plasvita;
                document.getElementById('in-firstfinance').value = cfg.firstfinance;
                document.getElementById('in-hypercodex').value = cfg.hypercodex;
            }
        })();

        function buildCustomHub() {
            const cfg = {
                mode: document.getElementById('in-mode').value.trim(),
                myagent: document.getElementById('in-myagent').value.trim(),
                plasvita: document.getElementById('in-plasvita').value.trim(),
                firstfinance: document.getElementById('in-firstfinance').value.trim(),
                hypercodex: document.getElementById('in-hypercodex').value.trim()
            };

            applyCustomLinks(cfg, Object.values(cfg).some(Boolean));

            const params = new URLSearchParams();
            if (cfg.mode) params.set('mode', cfg.mode);
            if (cfg.myagent) params.set('agent', cfg.myagent);
            if (cfg.plasvita) params.set('plasvita', cfg.plasvita);
            if (cfg.firstfinance) params.set('finance', cfg.firstfinance);
            if (cfg.hypercodex) params.set('hyper', cfg.hypercodex);

            const base = window.location.origin + window.location.pathname;
            const fullUrl = params.toString() ? `${base}?${params.toString()}` : base;
            const out = document.getElementById('promoOutput');

            navigator.clipboard.writeText(fullUrl).then(() => {
                out.style.display = 'block';
                out.innerHTML = `<strong>✓ Applied & Copied:</strong> ${fullUrl}`;
            }).catch(() => {
                out.style.display = 'block';
                out.innerHTML = `<strong>✓ Applied! Share Link:</strong> ${fullUrl}`;
            });
        }

        function resetToDefaults() {
            ['in-mode', 'in-myagent', 'in-plasvita', 'in-firstfinance', 'in-hypercodex'].forEach((id) => {
                document.getElementById(id).value = '';
            });
            applyCustomLinks({}, false);
            document.getElementById('customRefBanner').classList.remove('show');
            document.getElementById('promoOutput').style.display = 'none';
            window.history.replaceState({}, '', window.location.pathname);
            showToast('Reset to default my Cashpot links.');
        }

        function copyCurrentPlasvitaCode(btnEl) {
            navigator.clipboard.writeText(activePlasvitaCode).then(() => {
                const orig = btnEl.textContent;
                btnEl.textContent = 'Copied ✓';
                setTimeout(() => { btnEl.textContent = orig; }, 1800);
            }).catch(() => {
                btnEl.textContent = activePlasvitaCode;
            });
        }

        // PWA Service Worker & Install Handling (Android, Desktop & iOS)
        if ('serviceWorker' in navigator) {
            window.addEventListener('load', () => {
                navigator.serviceWorker.register('/sw.js').catch(() => {});
            });
        }

        let deferredPrompt = null;
        const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
        const isStandalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;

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
            if (isStandalone) {
                showToast('✓ my Cashpot is already installed!');
                return;
            }
            if (deferredPrompt) {
                deferredPrompt.prompt();
                const { outcome } = await deferredPrompt.userChoice;
                if (outcome === 'accepted') {
                    document.getElementById('pwaBanner').classList.remove('show');
                }
                deferredPrompt = null;
            } else if (isIOS) {
                document.getElementById('iosModal').classList.add('show');
            } else {
                showToast('Open your browser menu (⋮) and tap "Install app" or "Add to Home screen".');
            }
        }

        function closeIosModal(e) {
            if (e.target.id === 'iosModal') {
                document.getElementById('iosModal').classList.remove('show');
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


@app.get("/apple-touch-icon.png")
@app.get("/icon-192.png")
async def serve_icon_192():
    return Response(content=ICON_192, media_type="image/png")


@app.get("/icon-512.png")
async def serve_icon_512():
    return Response(content=ICON_512, media_type="image/png")


@app.get("/health")
async def health():
    return {"status": "ok", "app": "my Cashpot"}
