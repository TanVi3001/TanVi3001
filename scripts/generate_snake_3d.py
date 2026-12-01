"""Generate a 3D Isometric Cosmic Purple Contribution Snake SVG from TanVi3001's real GitHub contributions."""

from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import date
from pathlib import Path

from generate_purple_theme import build_magical_border

USERNAME = os.environ.get("GITHUB_USER", "TanVi3001")
WIDTH = 1200
HEIGHT = 420
DUR = 32.0
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

# 3D Oblique-Isometric basis vectors
UX, UY = 17.6, -2.2
VX, VY = 10.5, 14.5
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


def build_prism(col: int, row: int, level: int, t_hit: float | None = None) -> str:
    x, y = cell_origin(col, row)
    fu = 0.78
    fv = 0.76
    h = 4.0 + level * 12.5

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
    if level > 0 and t_hit is not None:
        # Clamp keyTimes strictly increasing inside [0, 1]
        t0_k = max(0.002, min(0.91, t_hit))
        t1_k = min(0.925, t0_k + 0.012)
        anim = (
            f'<animate attributeName="opacity" '
            f'keyTimes="0;{t0_k:.4f};{t1_k:.4f};0.945;1" '
            f'values="1;1;0;0;1" dur="{DUR:.1f}s" repeatCount="indefinite"/>'
        )

    return (
        f'<g{glow_attr}>'
        f'{anim}'
        f'<polygon points="{pts_str([p0, p3, t3, t0])}" fill="{side_col}" stroke="#2e1065" stroke-width=".4"/>'
        f'<polygon points="{pts_str([p3, p2, t2, t3])}" fill="{front_col}" stroke="#3b0764" stroke-width=".4"/>'
        f'<polygon points="{pts_str([t0, t1, t2, t3])}" fill="{top_col}" stroke="#e9d5ff" stroke-opacity="{0.45 if level > 0 else 0.12}" stroke-width=".5"/>'
        f'</g>'
    )


def build_cyber_snake_head() -> str:
    """Sleek faceted 3D cyber-crystal serpent head pointing +X (0 deg) so rotate() aligns with velocity."""
    return (
        '<g filter="url(#snakeGlow)">'
        # Outer energy aura
        '<polygon points="15,0 3,-10 -10,-8 -13,0 -10,8 3,10" fill="#a855f7" opacity=".30"/>'
        # Main faceted cyber-armor shell pointing right (+X)
        '<polygon points="13,0 2,-8 -9,-6 -11,0 -9,6 2,8" fill="#1b0938" stroke="#f0abfc" stroke-width="1.35"/>'
        # Top crystal ridge
        '<polygon points="11,0 0,-4.5 -7,0 0,4.5" fill="#9333ea" stroke="#fdf4ff" stroke-width=".8"/>'
        # Twin glowing eyes near the front snout
        '<ellipse cx="3.5" cy="-3.4" rx="2.2" ry="1.3" fill="#ffffff"/>'
        '<ellipse cx="3.5" cy="3.4" rx="2.2" ry="1.3" fill="#ffffff"/>'
        '<circle cx="4.0" cy="-3.4" r="1.1" fill="#38bdf8"/>'
        '<circle cx="4.0" cy="3.4" r="1.1" fill="#38bdf8"/>'
        # Energy snout core
        '<circle cx="9.2" cy="0" r="1.6" fill="#fdf4ff"/>'
        '</g>'
    )


def build_cyber_snake_segment(idx: int, total: int) -> str:
    """Overlapping faceted 3D cyber-scale segment tapering toward the tail."""
    t = idx / max(1, total - 1)
    s = 1.15 - 0.58 * t
    op = 0.98 - 0.48 * t
    fill = "#7c3aed" if idx % 2 == 1 else "#a855f7"
    stroke = "#f5d0fe" if idx < 7 else "#c084fc"
    return (
        f'<g transform="scale({s:.2f})" opacity="{op:.2f}">'
        f'<polygon points="0,-8.5 9.5,0 0,8.5 -9.5,0" fill="#190833" stroke="{stroke}" stroke-width="1.15"/>'
        f'<polygon points="0,-5.2 5.8,0 0,5.2 -5.8,0" fill="{fill}" stroke="#fdf4ff" stroke-opacity=".62" stroke-width=".65"/>'
        f'</g>'
    )


def build_snake_svg(grid: list[list[int]]) -> str:
    cols = len(grid)
    parts: list[str] = []
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="3D Isometric Contribution Snake — {USERNAME}">'
    )
    parts.append("""<defs>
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

    # Precompute serpentine visit order so each cell knows its exact t_hit
    visit_order: dict[tuple[int, int], int] = {}
    path_coords: list[tuple[float, float]] = []
    step = 0
    for col in range(cols):
        rows_iter = range(7) if col % 2 == 0 else range(6, -1, -1)
        for row in rows_iter:
            visit_order[(col, row)] = step
            step += 1
            lvl = grid[col][row]
            h = 4.0 + lvl * 12.5
            cx, cy = cell_origin(col, row)
            top_cx = cx + UX * 0.39 + VX * 0.38
            top_cy = cy + UY * 0.39 + VY * 0.38 - h - 7.0
            path_coords.append((top_cx, top_cy))
    path_coords.append(path_coords[0])
    total_steps = max(1, step)

    # Compute heading angles (in degrees) at each step so the head always faces forward
    import math as _math
    angles: list[float] = []
    for i in range(len(path_coords)):
        x0, y0 = path_coords[i]
        x1, y1 = path_coords[min(i + 1, len(path_coords) - 1)]
        if i == len(path_coords) - 1:
            x0, y0 = path_coords[-2]
            x1, y1 = path_coords[-1]
        deg = _math.degrees(_math.atan2(y1 - y0, x1 - x0))
        angles.append(deg)

    path_pts = [f"{px:.1f},{py:.1f}" for px, py in path_coords]
    angle_vals = ";".join(f"{a:.1f}" for a in angles)

    # Painter's order: draw flat dark base sockets first, then active 3D prisms that get eaten!
    parts.append("<g>")
    for row in range(7):
        for col in range(cols - 1, -1, -1):
            lvl = grid[col][row]
            if lvl == 0:
                parts.append(build_prism(col, row, 0))
            else:
                # Base socket remains visible after block is eaten
                parts.append(build_prism(col, row, 0))
                t_hit = (visit_order[(col, row)] / total_steps) * 0.92
                parts.append(build_prism(col, row, lvl, t_hit=t_hit))
    parts.append("</g>")

    # Scale animation so the snake sweeps in 0.92 of DUR and pauses briefly at respawn
    vals_str = ";".join(path_pts)
    n_pts = len(path_pts)
    # Uniform keyTimes from 0 to 0.92, then hold at start until 1.0
    key_times = ";".join(
        f"{(0.92 * i / (n_pts - 2)):.4f}" for i in range(n_pts - 1)
    ) + ";1"

    # Render 18-segment tight, continuous 3D Cyber-Crystal Serpent (tail to head)
    parts.append("<g>")
    num_segs = 18
    for seg in range(num_segs - 1, -1, -1):
        delay = -seg * 0.042
        if seg == 0:
            inner = build_cyber_snake_head()
            rot_anim = (
                f'<animateTransform attributeName="transform" type="rotate" additive="sum" '
                f'keyTimes="{key_times}" values="{angle_vals}" '
                f'dur="{DUR:.1f}s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
            )
        else:
            inner = build_cyber_snake_segment(seg, num_segs)
            rot_anim = ""
        parts.append(
            f'<g>'
            f'<animateTransform attributeName="transform" type="translate" '
            f'keyTimes="{key_times}" values="{vals_str}" '
            f'dur="{DUR:.1f}s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
            f'{rot_anim}'
            f'{inner}'
            f'</g>'
        )
    parts.append("</g>")

    # HUD labels
    total_active = sum(1 for c in grid for v in c if v > 0)
    parts.append(
        f'<text x="54" y="42" font-family="ui-monospace, Consolas, monospace" font-size="13" '
        f'fill="#e9d5ff" opacity=".88" letter-spacing="1.2">3D ISOMETRIC CONTRIBUTION TERRAIN • {USERNAME.upper()}</text>'
    )
    parts.append(
        f'<text x="1146" y="42" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="13" '
        f'fill="#d8b4fe" opacity=".88" letter-spacing="1.2">ACTIVE DAYS: {total_active} • LIVE GRAPH</text>'
    )
    parts.append(
        '<text x="600" y="392" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="12" '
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
