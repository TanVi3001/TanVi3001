"""Generate a true 3D perspective animated XGBoost Ensemble with faceted 3D nodes."""

from __future__ import annotations

import html
import math
import random
from pathlib import Path

from generate_purple_theme import build_magical_border

WIDTH = 1280
HEIGHT = 920
CX = WIDTH / 2.0
CY = 415.0
FOCAL = 1180.0
FRAMES = 8
ORBIT_DUR = 6.5
LOOP_DUR = 6.0


def project(x: float, y: float, z: float, yaw: float, pitch: float) -> tuple[float, float, float]:
    cy, sy = math.cos(yaw), math.sin(yaw)
    cp, sp = math.cos(pitch), math.sin(pitch)
    x1 = x * cy + z * sy
    z1 = -x * sy + z * cy
    y2 = y * cp - z1 * sp
    z2 = y * sp + z1 * cp
    scale = FOCAL / (FOCAL + z2)
    return CX + x1 * scale, CY + y2 * scale, scale


def fmt_vals(vals: list[float]) -> str:
    return ";".join(f"{v:.1f}" for v in vals)


def build_3d_sphere_node(
    xs: list[float],
    ys: list[float],
    ss: list[float],
    base_r: float,
    label: str,
    *,
    is_leaf: bool,
    active_times: tuple[float, float] | None,
    accent: str,
) -> str:
    """Render a crisp 3D shaded spherical node orbiting in true 3D perspective."""
    tx_vals = ";".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    r = base_r * ss[0]
    grad_id = "sphereLeaf" if is_leaf else "sphereSplit"
    ring_col = "#e9d5ff" if not is_leaf else accent

    active_ring = ""
    if active_times is not None:
        t0, t1 = active_times
        t_on = max(0.01, t0)
        t_peak = min(0.95, t0 + 0.04)
        t_off = min(0.98, t1)
        active_ring = (
            f'<circle cx="0" cy="0" r="{r + 4.5:.1f}" fill="none" stroke="{accent}" stroke-width="2.4" opacity="0" filter="url(#nodeGlow)">'
            f'<animate attributeName="opacity" keyTimes="0;{t_on:.3f};{t_peak:.3f};{t_off:.3f};1" values="0;0;1;0.9;0" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>'
            f'</circle>'
            f'<circle cx="0" cy="0" r="{r:.1f}" fill="{accent}" opacity="0">'
            f'<animate attributeName="opacity" keyTimes="0;{t_on:.3f};{t_peak:.3f};{t_off:.3f};1" values="0;0;.42;.22;0" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    lbl_y = -r - 12 if not is_leaf else r + 18
    lbl_col = "#f5f3ff" if not is_leaf else accent

    return (
        f'<g>'
        f'<animateTransform attributeName="transform" type="translate" values="{tx_vals}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
        f'<circle cx="0" cy="0" r="{r * 1.9:.1f}" fill="{ring_col}" opacity=".13" filter="url(#nodeGlow)"/>'
        f'<circle cx="0" cy="0" r="{r:.1f}" fill="url(#{grad_id})" stroke="{ring_col}" stroke-width="1.1" filter="url(#nodeGlow)"/>'
        f'<circle cx="{-r * 0.25:.1f}" cy="{-r * 0.25:.1f}" r="{r * 0.24:.1f}" fill="#ffffff" opacity=".82"/>'
        f'{active_ring}'
        f'<text x="0" y="{lbl_y:.1f}" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" '
        f'font-size="{11 if not is_leaf else 10.5}" font-weight="700" fill="{lbl_col}">{html.escape(label)}</text>'
        f'</g>'
    )


def build_svg() -> str:
    parts: list[str] = []
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="xgb-title xgb-desc">'
    )
    parts.append('<title id="xgb-title">3D XGBoost Sequential Boosting Nodes — TanVi3001</title>')
    parts.append(
        '<desc id="xgb-desc">True 3D perspective animated XGBoost ensemble with 3 rotating decision trees '
        'made of faceted 3D octahedron split nodes and 3D cube leaf weights, live active routing, and residual reduction.</desc>'
    )
    parts.append("""<defs>
  <radialGradient id="xgbBg" cx="50%" cy="42%" r="85%">
    <stop offset="0" stop-color="#170b36"/>
    <stop offset=".50" stop-color="#09051a"/>
    <stop offset="1" stop-color="#04020c"/>
  </radialGradient>
  <radialGradient id="sphereSplit" cx="34%" cy="32%" r="68%">
    <stop offset="0" stop-color="#f5f3ff"/>
    <stop offset=".32" stop-color="#c084fc"/>
    <stop offset=".72" stop-color="#7c3aed"/>
    <stop offset="1" stop-color="#2e1065"/>
  </radialGradient>
  <radialGradient id="sphereLeaf" cx="34%" cy="32%" r="68%">
    <stop offset="0" stop-color="#ffffff"/>
    <stop offset=".32" stop-color="#f5d0fe"/>
    <stop offset=".72" stop-color="#a855f7"/>
    <stop offset="1" stop-color="#3b0764"/>
  </radialGradient>
  <linearGradient id="lossGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#e879f9"/>
    <stop offset="50%" stop-color="#a855f7"/>
    <stop offset="100%" stop-color="#38bdf8"/>
  </linearGradient>
  <filter id="nodeGlow" x="-80%" y="-80%" width="260%" height="260%">
    <feGaussianBlur stdDeviation="2.6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="xgbClip"><rect width="1280" height="920" rx="24"/></clipPath>
</defs>""")

    parts.append('<g clip-path="url(#xgbClip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#xgbBg)"/>')

    # Subtle twinkling starfield + 4-point cosmic stars (matching neural-hero-3d.svg)
    rng = random.Random(3009)
    star_cols = ["#ffffff", "#e0f2fe", "#bae6fd", "#e9d5ff", "#f5d0fe", "#fef08a"]
    parts.append("<g>")
    for _ in range(130):
        sx = rng.uniform(32, WIDTH - 32)
        sy = rng.uniform(32, HEIGHT - 32)
        sr = rng.choice([0.6, 0.8, 1.0, 1.2, 1.5])
        col = rng.choice(star_cols)
        dur = rng.uniform(2.4, 5.2)
        beg = -rng.uniform(0, 4.5)
        parts.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="{col}">'
            f'<animate attributeName="opacity" values=".18;.92;.18" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>'
        )
    for bx, by, br, bcol in [(130, 130, 12, "#e0f2fe"), (1150, 140, 13, "#fae8ff"), (115, 595, 11, "#f5d0fe"), (1165, 585, 12, "#bae6fd")]:
        inn = br * 0.16
        d = (
            f"M{bx} {by-br} L{bx+inn:.1f} {by-inn:.1f} L{bx+br} {by} L{bx+inn:.1f} {by+inn:.1f} "
            f"L{bx} {by+br} L{bx-inn:.1f} {by+inn:.1f} L{bx-br} {by} L{bx-inn:.1f} {by-inn:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{bcol}" filter="url(#nodeGlow)">'
            f'<animate attributeName="opacity" values=".35;1;.35" dur="3.4s" repeatCount="indefinite"/></path>'
        )
    parts.append("</g>")

    # Smooth 3D orbital camera keyframes
    frame_angles = [
        (0.18 * math.sin(2 * math.pi * f / FRAMES), 0.16 + 0.04 * math.cos(2 * math.pi * f / FRAMES))
        for f in range(FRAMES)
    ]
    frame_angles.append(frame_angles[0])

    # 1. 3D Perspective Floor Grid (gives instant 3D spatial depth!)
    parts.append('<g stroke="#6d28d9" stroke-width="0.9" fill="none" opacity=".36">')
    floor_y = 210.0
    for gz in range(-220, 240, 55):
        pts = [project(gx, floor_y, gz, 0.0, 0.16) for gx in (-540, 540)]
        parts.append(f'<line x1="{pts[0][0]:.1f}" y1="{pts[0][1]:.1f}" x2="{pts[1][0]:.1f}" y2="{pts[1][1]:.1f}"/>')
    for gx in range(-540, 560, 90):
        pts = [project(gx, floor_y, gz, 0.0, 0.16) for gz in (-220, 220)]
        parts.append(f'<line x1="{pts[0][0]:.1f}" y1="{pts[0][1]:.1f}" x2="{pts[1][0]:.1f}" y2="{pts[1][1]:.1f}"/>')
    parts.append("</g>")

    # 2. Define 3 Boosted 3D Trees (general mathematical XGBoost notation)
    trees = [
        {
            "ox": -370.0,
            "oz": 55.0,
            "title": "TREE 1 · f₁(x)",
            "accent": "#38bdf8",
            "t_start": 0.04,
            "active_mid": 0,
            "active_leaf": 0,
            "splits": ["xⱼ ≤ θ₁", "xₖ ≤ θ₂", "xₘ ≤ θ₃"],
            "leaves": ["w₁,₁", "w₁,₂", "w₁,₃", "w₁,₄"],
        },
        {
            "ox": 0.0,
            "oz": -45.0,
            "title": "TREE 2 · η·f₂(x)",
            "accent": "#c084fc",
            "t_start": 0.29,
            "active_mid": 1,
            "active_leaf": 2,
            "splits": ["xₚ ≤ θ₄", "xⱼ ≤ θ₅", "xₖ ≤ θ₆"],
            "leaves": ["w₂,₁", "w₂,₂", "w₂,₃", "w₂,₄"],
        },
        {
            "ox": 370.0,
            "oz": 55.0,
            "title": "TREE 3 · η·f₃(x)",
            "accent": "#f0abfc",
            "t_start": 0.54,
            "active_mid": 0,
            "active_leaf": 0,
            "splits": ["xₘ ≤ θ₇", "xₚ ≤ θ₈", "xⱼ ≤ θ₉"],
            "leaves": ["w₃,₁", "w₃,₂", "w₃,₃", "w₃,₄"],
        },
    ]

    # Relative 3D positions for the 7 nodes of each tree
    rel_pos = [
        (0.0, -235.0, 0.0),        # 0: Root
        (-95.0, -80.0, 48.0),      # 1: Left Split
        (95.0, -80.0, -48.0),      # 2: Right Split
        (-142.0, 82.0, 74.0),      # 3: Leaf 0
        (-48.0, 82.0, 12.0),       # 4: Leaf 1
        (48.0, 82.0, -12.0),       # 5: Leaf 2
        (142.0, 82.0, -74.0),      # 6: Leaf 3
    ]

    # Precompute 3D projections for all 3 trees
    projected_trees = []
    for tr in trees:
        ox, oz = tr["ox"], tr["oz"]
        t_px, t_py, t_ps = [], [], []
        for dx, dy, dz in rel_pos:
            xs, ys, ss = [], [], []
            for yw, pt in frame_angles:
                px, py, sc = project(ox + dx, dy, oz + dz, yw, pt)
                xs.append(px)
                ys.append(py)
                ss.append(sc)
            t_px.append(xs)
            t_py.append(ys)
            t_ps.append(ss)
        projected_trees.append((tr, t_px, t_py, t_ps))

    # 3. 3D Floating Base Platforms under each Tree
    for tr, _, _, _ in projected_trees:
        ox, oz = tr["ox"], tr["oz"]
        corners = [
            (ox - 165, floor_y - 8, oz - 95),
            (ox + 165, floor_y - 8, oz - 95),
            (ox + 165, floor_y - 8, oz + 95),
            (ox - 165, floor_y - 8, oz + 95),
        ]
        p_frames = []
        for yw, pt in frame_angles:
            p_frames.append(" ".join(f"{project(*c, yw, pt)[0]:.1f},{project(*c, yw, pt)[1]:.1f}" for c in corners))
        parts.append(
            f'<polygon points="{p_frames[0]}" fill="#14082d" fill-opacity=".55" stroke="{tr["accent"]}" stroke-opacity=".45" stroke-width="1.2">'
            f'<animate attributeName="points" values="{";".join(p_frames)}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/></polygon>'
        )

    # 4. Sequential Residual Boosting Beams in 3D (Tree 1 -> Tree 2 -> Tree 3)
    for ti in range(2):
        _, px1, py1, _ = projected_trees[ti]
        _, px2, py2, _ = projected_trees[ti + 1]
        r_lbl = "r₁" if ti == 0 else "r₂"
        parts.append(
            f'<line x1="{px1[2][0]:.1f}" y1="{py1[2][0]:.1f}" x2="{px2[0][0]:.1f}" y2="{py2[0][0]:.1f}" '
            f'stroke="#facc15" stroke-width="2.2" stroke-dasharray="7 6" opacity=".85" filter="url(#nodeGlow)">'
            f'<animate attributeName="x1" values="{fmt_vals(px1[2])}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y1" values="{fmt_vals(py1[2])}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="x2" values="{fmt_vals(px2[0])}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="{fmt_vals(py2[0])}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-26" dur="0.55s" repeatCount="indefinite"/></line>'
        )
        # Residual pulse packet
        parts.append(
            f'<circle r="4.8" fill="#fde047" filter="url(#nodeGlow)">'
            f'<animate attributeName="cx" values="{px1[2][0]:.1f};{px2[0][0]:.1f}" dur="1.5s" begin="{-ti*0.6:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{py1[2][0]:.1f};{py2[0][0]:.1f}" dur="1.5s" begin="{-ti*0.6:.1f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
        mx = (px1[2][0] + px2[0][0]) / 2.0
        my = (py1[2][0] + py2[0][0]) / 2.0 - 16
        parts.append(
            f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" '
            f'font-size="12" font-weight="800" fill="#fde047">{r_lbl}</text>'
        )

    # 5. Draw 3D Branches & 3D Faceted Nodes for All 3 Trees
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
    t_end = 0.92
    for tr, t_px, t_py, t_ps in projected_trees:
        accent = tr["accent"]
        t0 = tr["t_start"]
        t_mid = t0 + 0.08
        t_leaf = t0 + 0.16
        act_mid_node = 1 + tr["active_mid"]
        act_leaf_node = 3 + tr["active_leaf"]

        # Floating 3D Tree Title above Root
        title_vals = ";".join(f"{x:.1f},{y - 54:.1f}" for x, y in zip(t_px[0], t_py[0]))
        parts.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="{title_vals}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<rect x="-78" y="-14" width="156" height="24" rx="7" fill="#120729" fill-opacity=".88" stroke="{accent}" stroke-width="1.1"/>'
            f'<text x="0" y="2" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="800" fill="#f5f3ff">{tr["title"]}</text></g>'
        )

        # Branches
        for u, v in edges:
            is_act = (u == 0 and v == act_mid_node) or (u == act_mid_node and v == act_leaf_node)
            x1v, y1v = fmt_vals(t_px[u]), fmt_vals(t_py[u])
            x2v, y2v = fmt_vals(t_px[v]), fmt_vals(t_py[v])
            parts.append(
                f'<line x1="{t_px[u][0]:.1f}" y1="{t_py[u][0]:.1f}" x2="{t_px[v][0]:.1f}" y2="{t_py[v][0]:.1f}" '
                f'stroke="#6d28d9" stroke-width="1.5" opacity=".55">'
                f'<animate attributeName="x1" values="{x1v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y1" values="{y1v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="x2" values="{x2v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y2" values="{y2v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/></line>'
            )
            if is_act:
                et0 = (t0 + 0.03) if u == 0 else (t_mid + 0.03)
                parts.append(
                    f'<line x1="{t_px[u][0]:.1f}" y1="{t_py[u][0]:.1f}" x2="{t_px[v][0]:.1f}" y2="{t_py[v][0]:.1f}" '
                    f'stroke="{accent}" stroke-width="2.8" stroke-dasharray="7 6" opacity="0" filter="url(#nodeGlow)">'
                    f'<animate attributeName="x1" values="{x1v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y1" values="{y1v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="x2" values="{x2v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y2" values="{y2v}" dur="{ORBIT_DUR:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" keyTimes="0;{et0:.3f};{et0+0.04:.3f};{t_end:.3f};1" values="0;0;1;0.92;0" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="stroke-dashoffset" from="0" to="-26" dur="0.55s" repeatCount="indefinite"/></line>'
                )

        # Nodes (3D Faceted Octahedrons for Splits, 3D Cubes for Leaves)
        for nid in range(7):
            is_leaf = nid >= 3
            lbl = tr["splits"][nid] if not is_leaf else tr["leaves"][nid - 3]
            if nid == 0:
                act = (t0, t_end)
                br = 18.0
            elif nid == act_mid_node:
                act = (t_mid, t_end)
                br = 15.0
            elif nid == act_leaf_node:
                act = (t_leaf, t_end)
                br = 14.0
            else:
                act = None
                br = 14.0 if not is_leaf else 12.5
            parts.append(
                build_3d_sphere_node(
                    t_px[nid], t_py[nid], t_ps[nid], br, lbl,
                    is_leaf=is_leaf, active_times=act, accent=accent,
                )
            )

    # 6. Bottom Additive Ensemble & General Mathematical Objective Panel
    parts.append(f"""
  <g>
    <rect x="68" y="672" width="1152" height="176" rx="16" fill="#060212" stroke="#3b0764" stroke-width="1"/>
    <rect x="60" y="664" width="1152" height="176" rx="16" fill="#0e0622" fill-opacity=".92" stroke="#8b5cf6" stroke-width="1.5"/>

    <text x="94" y="704" font-family="ui-monospace, Consolas, monospace" font-size="13" font-weight="700" fill="#c4b5fd" letter-spacing="1.2">GENERAL ADDITIVE ENSEMBLE MODEL (XGBOOST)</text>
    <text x="94" y="748" font-family="ui-monospace, Consolas, monospace" font-size="22" font-weight="800" fill="#ffffff">
      ŷᵢ = <tspan fill="#38bdf8">f₁(xᵢ)</tspan> + <tspan fill="#c084fc">η·f₂(xᵢ)</tspan> + … + <tspan fill="#f0abfc">η·fₖ(xᵢ)</tspan>
    </text>
    <text x="94" y="784" font-family="ui-monospace, Consolas, monospace" font-size="12.5" fill="#b9abc9">L(φ) = Σ l(yᵢ, ŷᵢ) + Σ Ω(fₖ)   ·   Ω(f) = γT + ½λ‖w‖²</text>

    <text x="752" y="704" font-family="ui-monospace, Consolas, monospace" font-size="13" font-weight="700" fill="#f0abfc" letter-spacing="1.1">RESIDUAL GRADIENT REDUCTION (gᵢ = ∂l / ∂ŷᵢ)</text>
    <rect x="752" y="722" width="420" height="22" rx="11" fill="#1b0c3b" stroke="#5b21b6" stroke-width="1"/>
    <rect x="752" y="722" width="420" height="22" rx="11" fill="url(#lossGrad)">
      <animate attributeName="width" keyTimes="0;0.24;0.50;0.76;0.94;1" values="396;200;84;22;22;396" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>
    </rect>
    <text x="752" y="768" font-family="ui-monospace, Consolas, monospace" font-size="11.5" fill="#b9abc9">r₁ = y − ŷ⁽¹⁾   →   r₂ = y − ŷ⁽²⁾   →   rₖ → 0</text>
    <text x="752" y="796" font-family="ui-monospace, Consolas, monospace" font-size="12" font-weight="700" fill="#38bdf8">CONVERGENCE: L⁽ᵗ⁾ ≤ L⁽ᵗ⁻¹⁾ · 2ND-ORDER TAYLOR</text>
  </g>""")

    # Top HUD
    parts.append("""<g font-family="ui-monospace, Consolas, monospace" letter-spacing="1.2">
  <text x="68" y="44" font-size="16" font-weight="700" fill="#f5f3ff">3D XGBOOST · SEQUENTIAL GRADIENT BOOSTING</text>
  <text x="1212" y="44" text-anchor="end" font-size="14" fill="#c4b5fd" opacity=".92">3D SPHERICAL NODES • LIVE ROUTING • TANVI3001</text>
</g>""")

    parts.append(build_magical_border(WIDTH, HEIGHT, 24, corner_scale=1.12, compact=False, firefly_dur=11.0))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "assets" / "decision-tree-3d.svg"
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
