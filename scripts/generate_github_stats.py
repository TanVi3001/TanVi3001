"""Generate animated Cosmic Purple Top Languages & GitHub Stats SVGs from real GitHub data."""

from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

from generate_purple_theme import build_magical_border

USERNAME = os.environ.get("GITHUB_USER", "TanVi3001")
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

LANG_COLORS = {
    "Python": "#a855f7",
    "Jupyter Notebook": "#e879f9",
    "JavaScript": "#facc15",
    "TypeScript": "#38bdf8",
    "C++": "#f472b6",
    "C": "#c084fc",
    "Java": "#fb923c",
    "HTML": "#f87171",
    "CSS": "#818cf8",
    "R": "#60a5fa",
    "Shell": "#34d399",
    "PowerShell": "#38bdf8",
    "Batchfile": "#94a3b8",
    "Rust": "#fdba74",
    "Solidity": "#a78bfa",
    "PLpgSQL": "#c4b5fd",
    "TSQL": "#a855f7",
}


def gh_get(url: str) -> object:
    headers = {"User-Agent": "TanVi3001-Profile-Stats", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_profile_and_langs() -> tuple[dict, list[tuple[str, int, float]]]:
    user = gh_get(f"https://api.github.com/users/{USERNAME}")
    repos = gh_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")

    total_stars = 0
    total_forks = 0
    lang_bytes: dict[str, int] = {}

    for repo in repos:
        if repo.get("fork"):
            continue
        total_stars += int(repo.get("stargazers_count", 0))
        total_forks += int(repo.get("forks_count", 0))
        langs_url = repo.get("languages_url")
        if langs_url:
            try:
                langs = gh_get(langs_url)
                for lang, b in langs.items():
                    lang_bytes[lang] = lang_bytes.get(lang, 0) + int(b)
            except Exception:
                lang = repo.get("language")
                if lang:
                    lang_bytes[lang] = lang_bytes.get(lang, 0) + 1000

    total_b = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:10]
    top_langs = [(name, b, 100.0 * b / total_b) for name, b in sorted_langs]

    summary = {
        "repos": int(user.get("public_repos", len(repos))),
        "followers": int(user.get("followers", 0)),
        "stars": total_stars,
        "forks": total_forks,
    }
    return summary, top_langs


def build_top_langs_svg(top_langs: list[tuple[str, int, float]]) -> str:
    w, h = 1200, 360
    border = build_magical_border(w, h, 18, corner_scale=0.92, compact=False, firefly_dur=13.0)

    # Full-width stacked progress bar
    bar_x, bar_y, bar_w, bar_h = 56, 78, 1088, 16
    cur_x = float(bar_x)
    bar_segs: list[str] = []
    for idx, (name, _, pct) in enumerate(top_langs):
        seg_w = max(4.0, bar_w * (pct / 100.0))
        if idx == len(top_langs) - 1:
            seg_w = max(4.0, (bar_x + bar_w) - cur_x)
        col = LANG_COLORS.get(name, "#c084fc")
        bar_segs.append(f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{col}"/>')
        cur_x += seg_w

    # 2-column x 5-row layout for Top 10 languages
    rows_svg: list[str] = []
    for idx, (name, _, pct) in enumerate(top_langs):
        col_idx = idx % 2
        row_idx = idx // 2
        lx = 58 + col_idx * 565
        ly = 132 + row_idx * 42
        col = LANG_COLORS.get(name, "#c084fc")
        bar_len = 515.0
        fill_w = max(10.0, bar_len * (pct / 100.0))
        rows_svg.append(
            f'<g>'
            f'<circle cx="{lx}" cy="{ly}" r="6" fill="{col}"/>'
            f'<text x="{lx + 18}" y="{ly + 5}" font-family="\'Segoe UI\', Inter, sans-serif" font-size="16.5" font-weight="700" fill="#f5f3ff">{name}</text>'
            f'<text x="{lx + bar_len:.0f}" y="{ly + 5}" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="15" font-weight="600" fill="#e9d5ff">{pct:.2f}%</text>'
            f'<rect x="{lx}" y="{ly + 14}" width="{bar_len:.0f}" height="6" rx="3" fill="#1e103b"/>'
            f'<rect x="{lx}" y="{ly + 14}" width="{fill_w:.1f}" height="6" rx="3" fill="{col}" opacity=".92">'
            f'<animate attributeName="opacity" values=".65;1;.65" dur="3.2s" begin="{-idx * 0.35:.2f}s" repeatCount="indefinite"/></rect>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Top 10 Most Used Languages — {USERNAME}">
  <defs>
    <radialGradient id="tlBg" cx="30%" cy="30%" r="85%">
      <stop offset="0%" stop-color="#190b38"/>
      <stop offset="55%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#060310"/>
    </radialGradient>
    <clipPath id="tlBarClip"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="8"/></clipPath>
  </defs>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#tlBg)"/>
  <text x="56" y="50" font-family="'Segoe UI', Inter, sans-serif" font-size="22" font-weight="800" fill="#f5f3ff" letter-spacing="1.0">TOP 10 MOST USED LANGUAGES</text>
  <text x="1144" y="49" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="14" fill="#c4b5fd" opacity=".90">PUBLIC REPOS • {USERNAME.upper()}</text>
  <g clip-path="url(#tlBarClip)">
    {"".join(bar_segs)}
  </g>
  {"".join(rows_svg)}
  {border}
</svg>"""


def build_stats_svg(summary: dict) -> str:
    w, h = 580, 260
    border = build_magical_border(w, h, 16, corner_scale=0.72, compact=False, firefly_dur=11.5)
    items = [
        ("✦", "Public Repositories", str(summary["repos"]), "#c084fc"),
        ("★", "Total Stars Earned", str(summary["stars"]), "#f0abfc"),
        ("⑂", "Total Forks", str(summary["forks"]), "#a855f7"),
        ("◈", "GitHub Followers", str(summary["followers"]), "#e879f9"),
    ]
    rows: list[str] = []
    for idx, (icon, label, val, col) in enumerate(items):
        ry = 98 + idx * 38
        rows.append(
            f'<g>'
            f'<text x="44" y="{ry}" font-family="\'Segoe UI\', Inter, sans-serif" font-size="16" fill="{col}">{icon}</text>'
            f'<text x="72" y="{ry}" font-family="\'Segoe UI\', Inter, sans-serif" font-size="15" font-weight="600" fill="#ede9fe">{label}</text>'
            f'<text x="536" y="{ry}" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="17" font-weight="700" fill="#ffffff">{val}</text>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="GitHub Stats — {USERNAME}">
  <defs>
    <radialGradient id="stBg" cx="70%" cy="30%" r="85%">
      <stop offset="0%" stop-color="#190b38"/>
      <stop offset="55%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#060310"/>
    </radialGradient>
  </defs>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="16" fill="url(#stBg)"/>
  <text x="40" y="46" font-family="'Segoe UI', Inter, sans-serif" font-size="19" font-weight="800" fill="#f5f3ff" letter-spacing="0.8">{USERNAME.upper()} GITHUB STATS</text>
  <text x="540" y="45" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="12" fill="#c4b5fd" opacity=".88">LIVE METRICS</text>
  <line x1="40" y1="62" x2="540" y2="62" stroke="#7c3aed" stroke-width="1.2" opacity=".55"/>
  {"".join(rows)}
  {border}
</svg>"""


def main() -> None:
    summary, top_langs = fetch_profile_and_langs()
    (ASSETS_DIR / "top-langs.svg").write_text(build_top_langs_svg(top_langs), encoding="utf-8")
    (ASSETS_DIR / "github-stats.svg").write_text(build_stats_svg(summary), encoding="utf-8")
    print(f"Generated top-langs.svg & github-stats.svg: {summary}, langs={[l[0] for l in top_langs]}")


if __name__ == "__main__":
    main()
