"""
ALEXIOS (@bkzz4444) — Xianxia GitHub Profile Stats & Top Languages SVG Generator
Fetches live public repository metrics from the GitHub REST API and renders
matching dark obsidian/crimson/gold SVG cards directly into ./assets/.
Copyright (c) 2026 ALEXIOS (bkzz4444)
"""

import json
import os
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = "bkzz4444"
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

LANG_COLORS = {
    "HTML": "#dc2626",
    "JavaScript": "#f3d285",
    "CSS": "#94a3b8",
    "Python": "#3b82f6",
    "Dart": "#06b6d4",
    "TypeScript": "#60a5fa",
    "GLSL": "#c084fc",
    "Shell": "#4ade80",
}


def api_get(url: str):
    headers = {
        "User-Agent": f"{USERNAME}-profile-stats",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_kb(total_bytes: int) -> str:
    if total_bytes >= 1_048_576:
        return f"{total_bytes / 1_048_576:.1f} MB"
    return f"{max(1, round(total_bytes / 1024))} KB"


def build_stats_svg(public_repos: int, stars: int, demos: int, total_bytes: int) -> str:
    code_label = format_kb(total_bytes)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 485 175" width="485" height="175" role="img" aria-label="ALEXIOS GitHub Stats">
  <defs>
    <linearGradient id="s-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#14080c" />
      <stop offset="55%" stop-color="#09070c" />
      <stop offset="100%" stop-color="#050508" />
    </linearGradient>
    <radialGradient id="s-glow" cx="85%" cy="52%" r="48%">
      <stop offset="0%" stop-color="#dc2626" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#dc2626" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="s-ring" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f3d285" />
      <stop offset="55%" stop-color="#dc2626" />
      <stop offset="100%" stop-color="#c6933d" />
    </linearGradient>
    <clipPath id="s-clip">
      <rect x="0" y="0" width="485" height="175" rx="12" />
    </clipPath>
  </defs>
  <g clip-path="url(#s-clip)">
    <rect width="485" height="175" fill="url(#s-bg)" />
    <rect width="485" height="175" fill="url(#s-glow)" />
    <rect x="0.75" y="0.75" width="483.5" height="173.5" rx="11.5" fill="none" stroke="#c6933d" stroke-opacity="0.32" stroke-width="1" />

    <!-- Header -->
    <text x="26" y="34" fill="#f3d285" font-family="Georgia, 'Times New Roman', serif" font-size="15.5" font-weight="700" letter-spacing="1.2">ALEXIOS · GitHub Stats</text>
    <line x1="26" y1="45" x2="320" y2="45" stroke="#c6933d" stroke-opacity="0.24" stroke-width="1" />

    <!-- Stat Rows -->
    <g font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif" font-size="13">
      <!-- Stars -->
      <circle cx="33" cy="68" r="3.5" fill="#dc2626" />
      <text x="48" y="72.5" fill="#d4d4d8">Total Stars Earned</text>
      <text x="315" y="72.5" text-anchor="end" fill="#f8fafc" font-family="'Consolas', 'Courier New', monospace" font-weight="700">{stars}</text>

      <!-- Public Repos -->
      <circle cx="33" cy="95" r="3.5" fill="#dc2626" />
      <text x="48" y="99.5" fill="#d4d4d8">Public Repositories</text>
      <text x="315" y="99.5" text-anchor="end" fill="#f8fafc" font-family="'Consolas', 'Courier New', monospace" font-weight="700">{public_repos}</text>

      <!-- Live Interactive Demos -->
      <circle cx="33" cy="122" r="3.5" fill="#dc2626" />
      <text x="48" y="126.5" fill="#d4d4d8">Interactive Web Demos</text>
      <text x="315" y="126.5" text-anchor="end" fill="#f8fafc" font-family="'Consolas', 'Courier New', monospace" font-weight="700">{demos}</text>

      <!-- Tracked Codebase -->
      <circle cx="33" cy="149" r="3.5" fill="#dc2626" />
      <text x="48" y="153.5" fill="#d4d4d8">Tracked Codebase</text>
      <text x="315" y="153.5" text-anchor="end" fill="#f8fafc" font-family="'Consolas', 'Courier New', monospace" font-weight="700">{escape(code_label)}</text>
    </g>

    <!-- Xianxia Seal Emblem -->
    <g transform="translate(405, 92)">
      <circle r="44" fill="#0c070a" stroke="#c6933d" stroke-opacity="0.2" stroke-width="6" />
      <circle r="44" fill="none" stroke="url(#s-ring)" stroke-width="5" stroke-dasharray="224 276" stroke-linecap="round" transform="rotate(-115)" />
      <circle r="34" fill="none" stroke="#c6933d" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="3 4" />
      <text x="0" y="7" text-anchor="middle" fill="#f3d285" font-family="Georgia, serif" font-size="24" font-weight="700">道</text>
      <text x="0" y="24" text-anchor="middle" fill="#a1a1aa" font-family="'Consolas', monospace" font-size="8.5" letter-spacing="1.6">@{USERNAME.upper()}</text>
    </g>
  </g>
</svg>
"""


def build_langs_svg(lang_totals: dict) -> str:
    sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)[:6]
    total = sum(v for _, v in sorted_langs) or 1

    bar_x = 26.0
    bar_w = 433.0
    bar_segments = []
    cursor = bar_x
    for idx, (lang, val) in enumerate(sorted_langs):
        pct = (val / total) * 100.0
        seg_w = (bar_x + bar_w - cursor) if idx == len(sorted_langs) - 1 else (val / total) * bar_w
        color = LANG_COLORS.get(lang, "#c6933d")
        bar_segments.append(
            f'      <rect x="{cursor:.2f}" y="58" width="{max(2.0, seg_w):.2f}" height="10" fill="{color}" />'
        )
        cursor += seg_w

    legend_items = []
    for idx, (lang, val) in enumerate(sorted_langs):
        pct = (val / total) * 100.0
        col = idx % 2
        row = idx // 2
        lx = 26 + col * 224
        ly = 96 + row * 26
        color = LANG_COLORS.get(lang, "#c6933d")
        legend_items.append(
            f'      <circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}" />\n'
            f'      <text x="{lx + 18}" y="{ly}" fill="#e4e4e7">{escape(lang)}</text>\n'
            f'      <text x="{lx + 204}" y="{ly}" text-anchor="end" fill="#a1a1aa" font-family="\'Consolas\', \'Courier New\', monospace">{pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 485 175" width="485" height="175" role="img" aria-label="Top Languages">
  <defs>
    <linearGradient id="l-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#14080c" />
      <stop offset="55%" stop-color="#09070c" />
      <stop offset="100%" stop-color="#050508" />
    </linearGradient>
    <clipPath id="l-clip">
      <rect x="0" y="0" width="485" height="175" rx="12" />
    </clipPath>
    <clipPath id="l-bar-clip">
      <rect x="26" y="58" width="433" height="10" rx="5" />
    </clipPath>
  </defs>
  <g clip-path="url(#l-clip)">
    <rect width="485" height="175" fill="url(#l-bg)" />
    <rect x="0.75" y="0.75" width="483.5" height="173.5" rx="11.5" fill="none" stroke="#c6933d" stroke-opacity="0.32" stroke-width="1" />

    <!-- Header -->
    <text x="26" y="34" fill="#f3d285" font-family="Georgia, 'Times New Roman', serif" font-size="15.5" font-weight="700" letter-spacing="1.2">Most Used Languages</text>
    <text x="459" y="34" text-anchor="end" fill="#71717a" font-family="'Consolas', monospace" font-size="10.5">LIVE REPOS</text>

    <!-- Stacked Proportion Bar -->
    <rect x="26" y="58" width="433" height="10" rx="5" fill="#18181b" />
    <g clip-path="url(#l-bar-clip)">
{chr(10).join(bar_segments)}
    </g>

    <!-- Legend Grid -->
    <g font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif" font-size="12.5">
{chr(10).join(legend_items)}
    </g>
  </g>
</svg>
"""


def main():
    user = api_get(f"https://api.github.com/users/{USERNAME}")
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100")

    public_repos = int(user.get("public_repos", len(repos)))
    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    demos = sum(1 for r in repos if r.get("name", "").lower() != USERNAME.lower() and not r.get("fork"))

    lang_totals = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        langs = api_get(lang_url)
        for lang_name, byte_count in langs.items():
            lang_totals[lang_name] = lang_totals.get(lang_name, 0) + int(byte_count)

    total_bytes = sum(lang_totals.values())
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / "stats-card.svg").write_text(
        build_stats_svg(public_repos, stars, demos, total_bytes), encoding="utf-8"
    )
    (ASSETS_DIR / "langs-card.svg").write_text(
        build_langs_svg(lang_totals), encoding="utf-8"
    )
    print(f"Updated stats-card.svg & langs-card.svg ({public_repos} repos, {stars} stars, {format_kb(total_bytes)})")


if __name__ == "__main__":
    main()
