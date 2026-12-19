"""Generate a 3D Isometric Cosmic Purple Contribution Snake SVG from TanVi3001's real GitHub contributions."""

from __future__ import annotations

import json
import math
import os
import re
import urllib.request
from datetime import date
from pathlib import Path

from generate_purple_theme import CAPTION, build_magical_border

USERNAME = os.environ.get("GITHUB_USER", "TanVi3001")
WIDTH = 1200
HEIGHT = 420
STEP_SECONDS = .13
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

# 3D Oblique-Isometric basis vectors
UX, UY = 17.6, -2.2
# Equal projected edge lengths make SVG paced motion take one beat per cell.
PITCH = math.hypot(UX, UY)
VX = 10.5
VY = math.sqrt(PITCH**2 - VX**2)
FU, FV = .78, .76
BASE_HEIGHT = 4.0
OX, OY = 112.0, 224.0

# Purple cosmic palette for commit levels 0..4: (top, front, side, glow)
LEVEL_COLORS = {
    0: ("#170c30", "#110824", "#0b0419", False),
    1: ("#6d28d9", "#4c1d95", "#3b0764", False),
    2: ("#8b5cf6", "#6d28d9", "#4c1d95", True),
    3: ("#c084fc", "#9333ea", "#6b21a8", True),
    4: ("#f0abfc", "#c026d3", "#86198f", True),
}


def fetch_contributions_graphql(token: str) -> list[list[int]] | None:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            weeks {
              contributionDays {
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    level_map = {
        "NONE": 0,
        "FIRST_QUARTILE": 1,
        "SECOND_QUARTILE": 2,
        "THIRD_QUARTILE": 3,
        "FOURTH_QUARTILE": 4,
    }
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": USERNAME}}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "TanVi3001-Snake3D",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    weeks = (
        data.get("data", {})
        .get("user", {})
        .get("contributionsCollection", {})
        .get("contributionCalendar", {})
        .get("weeks", [])
    )
    if not weeks:
        return None
    grid: list[list[int]] = []
    for w in weeks[-53:]:
        col = [level_map.get(d.get("contributionLevel", "NONE"), 0) for d in w.get("contributionDays", [])]
        while len(col) < 7:
            col.append(0)
        grid.append(col[:7])
    return grid


def fetch_contributions_html() -> list[list[int]]:
    req = urllib.request.Request(
        f"https://github.com/users/{USERNAME}/contributions",
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode("utf-8", errors="ignore")

    matches = re.findall(
        r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html
    )
    if not matches:
        matches = re.findall(
            r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', html
        )
        matches = [(d, lvl) for lvl, d in matches]

    if not matches:
        raise RuntimeError("Could not parse contribution cells from GitHub HTML.")

    by_date = sorted((date.fromisoformat(d), int(lvl)) for d, lvl in matches)
    grid: list[list[int]] = []
    cur_col: list[int] = []
    for dt, lvl in by_date:
        dow = dt.isoweekday() % 7
        if dow == 0 and cur_col:
            while len(cur_col) < 7:
                cur_col.append(0)
            grid.append(cur_col[:7])
            cur_col = []
        while len(cur_col) < dow:
            cur_col.append(0)
        cur_col.append(lvl)
    if cur_col:
        while len(cur_col) < 7:
            cur_col.append(0)
        grid.append(cur_col[:7])
    return grid[-53:]


def get_grid() -> list[list[int]]:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        try:
            g = fetch_contributions_graphql(token)
            if g:
                return g
        except Exception as exc:
            print(f"GraphQL fallback ({exc})")
    return fetch_contributions_html()


def cell_origin(col: int, row: int) -> tuple[float, float]:
    return OX + col * UX + row * VX, OY + col * UY + row * VY


def build_prism(col: int, row: int, level: int, hits: list[int], duration: float) -> str:
    x, y = cell_origin(col, row)
    fu = FU
    fv = FV
    h = BASE_HEIGHT + level * 12.5

    p0 = (x, y)
    p1 = (x + UX * fu, y + UY * fu)
    p2 = (x + UX * fu + VX * fv, y + UY * fu + VY * fv)
    p3 = (x + VX * fv, y + VY * fv)

    t0 = (p0[0], p0[1] - h)
    t1 = (p1[0], p1[1] - h)
    t2 = (p2[0], p2[1] - h)
    t3 = (p3[0], p3[1] - h)

    top_col, front_col, side_col, has_glow = LEVEL_COLORS.get(level, LEVEL_COLORS[0])

    def pts_str(pts: list[tuple[float, float]]) -> str:
        return " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)

    glow_attr = ' filter="url(#cubeGlow)"' if has_glow else ""
    anim = ""
    if level:
        # One repeating timeline per bar. On the outer columns two visits can
        # be close together, so finish recharging before the next arrival.
        times = []
        values = []
        arrivals = [(step - hits[0]) * STEP_SECONDS for step in hits]
        for hit, following in zip(arrivals, arrivals[1:] + [duration]):
            span = min(4.0, .9 * (following - hit))
            times.extend([hit, hit + min(.12, span / 4), hit + span / 2, hit + span])
            values.extend(["1", ".24", ".24", "1"])
        key_times = ";".join(f"{t / duration:.6f}" for t in times)
        begin = hits[0] * STEP_SECONDS - duration
        anim = (
            f'<animate attributeName="opacity" begin="{begin:.3f}s" '
            f'keyTimes="{key_times};1" values="{";".join(values)};1" '
            f'dur="{duration:.3f}s" repeatCount="indefinite"/>'
        )

    return (
        f'<g{glow_attr}>'
        f'{anim}'
        f'<polygon points="{pts_str([p0, p3, t3, t0])}" fill="{side_col}" stroke="#2e1065" stroke-width=".4"/>'
        f'<polygon points="{pts_str([p3, p2, t2, t3])}" fill="{front_col}" stroke="#3b0764" stroke-width=".4"/>'
        f'<polygon points="{pts_str([t0, t1, t2, t3])}" fill="{top_col}" stroke="#e9d5ff" stroke-opacity="{0.45 if level > 0 else 0.12}" stroke-width=".5"/>'
        f'</g>'
    )


def serpent_route(cols: int) -> list[tuple[int, int]]:
    """Sweep all seven rows, climb the edge, then mirror the sweep to close the loop."""
    cells = []
    for mirror in (False, True):
        for row in range(7):
            for col in range(cols):
                x = cols - 1 - col if (row % 2 == 1) != mirror else col
                cells.append((x, row))
        edge = 0 if mirror else cols - 1
        cells.extend((edge, row) for row in range(5, 0, -1))
    return cells


def cell_center(col: int, row: int) -> tuple[float, float]:
    # Follow the sockets, independent of the height of the contribution bars.
    x, y = cell_origin(col + FU / 2, row + FV / 2)
    return x, y - BASE_HEIGHT


def build_serpent(duration: float) -> str:
    def follow(distance: float, shape: str) -> str:
        begin = distance / PITCH * STEP_SECONDS - duration
        return (f'<g><animateMotion dur="{duration:.3f}s" begin="{begin:.5f}s" rotate="auto" '
                f'repeatCount="indefinite"><mpath xlink:href="#trail"/></animateMotion>{shape}</g>')

    shadow = []
    body = []
    for i in range(54, 0, -1):
        t = i / 54
        size = .49 * (1 - .9 * t ** 2.4) * (1 + .12 * math.sin(t * math.pi * 2))
        # Cool neck plates grade into an amethyst tail.
        accent = f'rgb({int(83 + 166*t)},{int(246 - 133*t)},255)'
        shadow.append(follow(4 * i, f'<circle r="{size*12:.2f}" fill="#231049"/>'))
        body.append(follow(4 * i, f"""
        <g transform="scale(.62 {size:.3f})">
          <path d="M6 -11 Q-5 -11 -13 0 Q-5 11 6 11 L11 0Z" fill="url(#armor)" stroke="#261a5f" stroke-width=".8"/>
          <path d="M6 -9 Q-4 -9 -11 0 Q-4 9 6 9" fill="none" stroke="{accent}" stroke-width="1.2" opacity=".74"/>
          <path d="M-11 0L1 -4 9 0 1 4Z" fill="{accent}"/>
          <path d="M-7 0L2 -1.2 6 0 2 1.2Z" fill="#fff"/>
          <path d="M-3 -6L3 -9 6 -6Z" fill="white" opacity=".7"/>
        </g>"""))

    head = """
    <g transform="scale(.55)" stroke-linejoin="round">
      <g stroke="#ff62bc" stroke-width="1.8" fill="none" stroke-linecap="round">
        <path d="M14 0 Q24 2 29 0 L37 -4 M29 0 L37 4">
          <animateTransform attributeName="transform" type="scale" values=".75 1;1.15 1;.82 1;1.15 1;.75 1;.75 1" keyTimes="0;.13;.2;.26;.4;1" dur="1.65s" repeatCount="indefinite"/>
        </path>
      </g>
      <path d="M-16 -8 Q-13 -17 -4 -15 L12 -9 Q23 -7 21 0 Q23 7 12 9 L-4 15 Q-13 17 -16 8 L-10 0Z" fill="url(#armor)" stroke="#abfaff" stroke-width="1.4"/>
      <path d="M-15 -9L-3 -6 12 0 -3 6 -15 9 -8 0Z" fill="#3534ad"/>
      <path d="M-13 0L-4 -4 10 0 -4 4Z" fill="#53faff"/>
      <path d="M-9 0L-4 -2 4 0 -4 2Z" fill="white"/>
      <g id="eye">
        <path d="M-9 -12 L13 -8 9 -4 0 -5Z" fill="#070428"/>
        <path d="M-2 -10 Q6 -11 10 -6 Q2 -5 -2 -10" fill="#ffbf35" filter="url(#snakeGlow)"/>
        <path d="M4 -10L6 -6 3 -7Z" fill="#240832"/>
        <path d="M-12 -10 L-6 -14 8 -10 -5 -11 0 -6Z" fill="#93efff"/>
        <ellipse cx="16" cy="-3.5" rx="2" ry="1.3" fill="#120934"/>
      </g>
      <use xlink:href="#eye" transform="scale(1 -1)"/>
    </g>"""
    return ('<g transform="translate(0 1.5)" opacity=".82">' + ''.join(shadow) + '</g>'
            + ''.join(body) + follow(0, head))


def build_snake_svg(grid: list[list[int]]) -> str:
    cols = len(grid)
    route = serpent_route(cols)
    duration = len(route) * STEP_SECONDS
    hits: dict[tuple[int, int], list[int]] = {}
    for step, cell in enumerate(route):
        hits.setdefault(cell, []).append(step)
    centers = (cell_center(*cell) for cell in route)
    path = "M" + " ".join(f"{x:.4f},{y:.4f}" for x, y in centers) + "Z"

    parts: list[str] = []
    parts.append(
        f'<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="3D Isometric Contribution Snake — {USERNAME}">'
    )
    parts.append(f"""<defs>
  <path id="trail" d="{path}"/>
  <linearGradient id="armor" x1="0" x2="0" y1="0" y2="1">
    <stop stop-color="#8eefff"/><stop offset=".24" stop-color="#5865e5"/>
    <stop offset=".52" stop-color="#1c1465"/><stop offset=".8" stop-color="#471b91"/>
    <stop offset="1" stop-color="#f377ff"/>
  </linearGradient>
  <radialGradient id="snkBg" cx="50%" cy="48%" r="85%">
    <stop offset="0%" stop-color="#190b38"/>
    <stop offset="55%" stop-color="#0a0518"/>
    <stop offset="100%" stop-color="#05020e"/>
  </radialGradient>
  <filter id="cubeGlow" x="-40%" y="-40%" width="180%" height="180%">
    <feGaussianBlur stdDeviation="2.0" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="snakeGlow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="2.8" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="snkClip"><rect width="1200" height="420" rx="18"/></clipPath>
</defs>""")

    parts.append('<g clip-path="url(#snkClip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#snkBg)"/>')

    # Subtle background stars
    stars = [(95, 70, 1.5), (260, 56, 1.2), (980, 62, 1.6), (1110, 130, 1.4), (140, 355, 1.4), (1055, 360, 1.5)]
    for idx, (sx, sy, sr) in enumerate(stars):
        parts.append(
            f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#e9d5ff">'
            f'<animate attributeName="opacity" values=".25;.95;.25" dur="{2.8 + idx * 0.4:.1f}s" repeatCount="indefinite"/></circle>'
        )

    # 3D Isometric base platform shadow
    p_bl = cell_origin(0, 7)
    p_br = cell_origin(cols, 7)
    p_tr = cell_origin(cols, 0)
    p_tl = cell_origin(0, 0)
    parts.append(
        f'<polygon points="{p_tl[0]-8:.1f},{p_tl[1]+6:.1f} {p_tr[0]+8:.1f},{p_tr[1]+6:.1f} '
        f'{p_br[0]+8:.1f},{p_br[1]+6:.1f} {p_bl[0]-8:.1f},{p_bl[1]+6:.1f}" '
        f'fill="#120729" stroke="#7c3aed" stroke-opacity=".35" stroke-width="1.2"/>'
    )

    # Painter's order: draw flat dark base sockets first, then active 3D prisms that get eaten!
    parts.append("<g>")
    for row in range(7):
        for col in range(cols - 1, -1, -1):
            lvl = grid[col][row]
            parts.append(build_prism(col, row, 0, [], duration))
            if lvl:
                parts.append(build_prism(col, row, lvl, hits[col, row], duration))
    parts.append("</g>")

    parts.append(build_serpent(duration))

    # HUD labels
    total_active = sum(1 for c in grid for v in c if v > 0)
    parts.append(
        f'<text x="54" y="42" font-family="ui-monospace, Consolas, monospace" font-size="{CAPTION}" '
        f'fill="#e9d5ff" opacity=".88" letter-spacing="1.2">3D ISOMETRIC CONTRIBUTION TERRAIN • {USERNAME.upper()}</text>'
    )
    parts.append(
        f'<text x="1146" y="42" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="{CAPTION}" '
        f'fill="#d8b4fe" opacity=".88" letter-spacing="1.2">ACTIVE DAYS: {total_active} • LIVE GRAPH</text>'
    )
    parts.append(
        f'<text x="600" y="392" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="{CAPTION}" '
        'fill="#c4b5fd" opacity=".78" letter-spacing="1.5">HEIGHT = COMMIT INTENSITY • CYBER SERPENT EATS TERRAIN</text>'
    )

    parts.append(build_magical_border(WIDTH, HEIGHT, 18, corner_scale=0.88, compact=False, firefly_dur=14.0))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


def main() -> None:
    grid = get_grid()
    svg = build_snake_svg(grid)
    out = ASSETS_DIR / "contribution-snake-3d.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"Generated {out.name} ({len(grid)} weeks, {out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
