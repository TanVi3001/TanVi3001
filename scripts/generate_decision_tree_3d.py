"""Generate a large animated 3D Cosmic Decision Tree SVG matching neural-hero-3d.svg."""

from __future__ import annotations

import math
import random
from pathlib import Path

from generate_purple_theme import build_magical_border

WIDTH = 1280
HEIGHT = 960
CX = WIDTH / 2.0
CY = 465.0
FOCAL = 1150.0
FRAMES = 8
DURATION = 10.0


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
    return ";".join(f"{v:.2f}" for v in vals)


def build_svg() -> str:
    rng = random.Random(4201)
    parts: list[str] = []

    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="dt-title dt-desc">'
    )
    parts.append('<title id="dt-title">Cosmic 3D Decision Tree Observatory — TanVi3001</title>')
    parts.append(
        '<desc id="dt-desc">Animated 3D rotating Decision Tree with glowing split branches, '
        'live inference data-sample pulses, and a 3D feature-space partition plane.</desc>'
    )

    parts.append("""<defs>
  <radialGradient id="dtBg" cx="50%" cy="46%" r="85%">
    <stop offset="0" stop-color="#170b36"/>
    <stop offset=".45" stop-color="#0a051d"/>
    <stop offset=".80" stop-color="#040310"/>
    <stop offset="1" stop-color="#020107"/>
  </radialGradient>
  <radialGradient id="nebA" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#8b5cf6" stop-opacity=".34"/>
    <stop offset=".55" stop-color="#4c1d95" stop-opacity=".12"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebB" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#e879f9" stop-opacity=".26"/>
    <stop offset=".55" stop-color="#86198f" stop-opacity=".09"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebC" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#38bdf8" stop-opacity=".20"/>
    <stop offset=".55" stop-color="#312e81" stop-opacity=".08"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nodeRoot">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".30" stop-color="#f5d0fe"/>
    <stop offset=".70" stop-color="#a855f7"/><stop offset="1" stop-color="#581c87"/>
  </radialGradient>
  <radialGradient id="nodeSplit">
    <stop offset="0" stop-color="#f5f3ff"/><stop offset=".28" stop-color="#c4b5fd"/>
    <stop offset=".68" stop-color="#8b5cf6"/><stop offset="1" stop-color="#4c1d95"/>
  </radialGradient>
  <radialGradient id="nodeLeafCyan">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".30" stop-color="#bae6fd"/>
    <stop offset=".70" stop-color="#38bdf8"/><stop offset="1" stop-color="#1e3a8a"/>
  </radialGradient>
  <radialGradient id="nodeLeafPink">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".30" stop-color="#fbcfe8"/>
    <stop offset=".70" stop-color="#e879f9"/><stop offset="1" stop-color="#86198f"/>
  </radialGradient>
  <filter id="glow" x="-200%" y="-200%" width="500%" height="500%">
    <feGaussianBlur stdDeviation="3.2" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="nebSoft" x="-150%" y="-150%" width="400%" height="400%">
    <feGaussianBlur stdDeviation="36"/>
  </filter>
  <clipPath id="dtClip"><rect width="1280" height="960" rx="24"/></clipPath>
</defs>""")

    parts.append("""<style>
  .mono{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;letter-spacing:1.25px}
  .branch-true{stroke:#38bdf8;stroke-width:2.0;stroke-opacity:.72;fill:none;stroke-dasharray:6 10;animation:flowDown 1.05s linear infinite}
  .branch-false{stroke:#e879f9;stroke-width:2.0;stroke-opacity:.72;fill:none;stroke-dasharray:6 10;animation:flowDown 1.15s linear infinite}
  .branch-base{stroke:#7c3aed;stroke-width:1.2;stroke-opacity:.38;fill:none}
  @keyframes flowDown{to{stroke-dashoffset:-32}}
</style>""")

    parts.append('<g clip-path="url(#dtClip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#dtBg)"/>')

    # 1. Cosmic Nebula Clouds
    parts.append('<g filter="url(#nebSoft)">')
    neb_ids = ["nebA", "nebB", "nebC"]
    for i in range(16):
        nx = rng.uniform(120, WIDTH - 120)
        ny = rng.uniform(120, HEIGHT - 120)
        rx = rng.uniform(170, 320)
        ry = rng.uniform(110, 210)
        rot = rng.uniform(-30, 30)
        parts.append(
            f'<ellipse cx="{nx:.1f}" cy="{ny:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({rot:.1f} {nx:.1f} {ny:.1f})" fill="url(#{neb_ids[i % 3]})"/>'
        )
    parts.append("</g>")

    # 2. Starfield & 4-Point Diffraction Stars
    star_cols = ["#ffffff", "#e0f2fe", "#bae6fd", "#e9d5ff", "#f5d0fe", "#fef08a"]
    parts.append("<g>")
    for _ in range(135):
        sx = rng.uniform(28, WIDTH - 28)
        sy = rng.uniform(28, HEIGHT - 28)
        sr = rng.choice([0.7, 0.9, 1.1, 1.4, 1.8])
        col = rng.choice(star_cols)
        dur = rng.uniform(2.5, 5.5)
        beg = -rng.uniform(0, 4.5)
        parts.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="{col}">'
            f'<animate attributeName="opacity" values=".2;.95;.2" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>'
        )
    for bx, by, br, bcol in [(155, 130, 14, "#e0f2fe"), (1120, 145, 16, "#fae8ff"), (170, 815, 13, "#f5d0fe"), (1110, 805, 15, "#bae6fd")]:
        inn = br * 0.16
        d = (
            f"M{bx} {by-br} L{bx+inn:.1f} {by-inn:.1f} L{bx+br} {by} L{bx+inn:.1f} {by+inn:.1f} "
            f"L{bx} {by+br} L{bx-inn:.1f} {by+inn:.1f} L{bx-br} {by} L{bx-inn:.1f} {by-inn:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{bcol}" filter="url(#glow)">'
            f'<animate attributeName="opacity" values=".4;1;.4" dur="3.4s" repeatCount="indefinite"/></path>'
        )
    parts.append("</g>")

    # 3. 3D Feature-Space Partition Plane (Bottom — visualizes axis-aligned Decision Tree splits)
    parts.append('<g opacity=".78">')
    y_plane = 285.0
    # Base partition quad corners in 3D
    plane_quads = [
        ((-420, y_plane, -180), (-40, y_plane, -180), (-40, y_plane, 10), (-420, y_plane, 10), "#38bdf8", ".12"),
        ((-40, y_plane, -180), (420, y_plane, -180), (420, y_plane, 40), (-40, y_plane, 40), "#a855f7", ".14"),
        ((-420, y_plane, 10), (110, y_plane, 10), (110, y_plane, 200), (-420, y_plane, 200), "#e879f9", ".13"),
        ((110, y_plane, 40), (420, y_plane, 40), (420, y_plane, 200), (110, y_plane, 200), "#38bdf8", ".12"),
    ]
    for p0, p1, p2, p3, qcol, qop in plane_quads:
        pts = [project(*pt, 0.0, 0.16) for pt in (p0, p1, p2, p3)]
        pstr = " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in pts)
        parts.append(f'<polygon points="{pstr}" fill="{qcol}" fill-opacity="{qop}" stroke="{qcol}" stroke-opacity=".55" stroke-width="1.2"/>')
    # Classified sample dots scattered on the 3D partition plane
    for _ in range(34):
        dx = rng.uniform(-390, 390)
        dz = rng.uniform(-160, 180)
        px, py, _ = project(dx, y_plane - 4.0, dz, 0.0, 0.16)
        cls_col = "#38bdf8" if (dx < -40 and dz < 10) or (dx > 110 and dz > 40) else "#f0abfc"
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="{cls_col}" opacity=".82"/>')
    parts.append("</g>")

    # 4. 3D Rotating 4-Level Decision Tree (15 nodes: 1 -> 2 -> 4 -> 8)
    # Build tree nodes with 3D coordinates (x, y, z)
    nodes: list[dict] = [
        # Level 0 (Root)
        {"id": 0, "lvl": 0, "pos": (0.0, -315.0, 0.0), "label": "x₁ ≤ 0.42", "kind": "root"},
        # Level 1
        {"id": 1, "lvl": 1, "pos": (-245.0, -145.0, 75.0), "label": "x₂ ≤ 1.80", "kind": "split"},
        {"id": 2, "lvl": 1, "pos": (245.0, -145.0, -75.0), "label": "x₃ ≤ 0.65", "kind": "split"},
        # Level 2
        {"id": 3, "lvl": 2, "pos": (-380.0, 35.0, 130.0), "label": "x₄ ≤ 0.21", "kind": "split"},
        {"id": 4, "lvl": 2, "pos": (-120.0, 35.0, -90.0), "label": "x₁ ≤ 0.18", "kind": "split"},
        {"id": 5, "lvl": 2, "pos": (120.0, 35.0, 110.0), "label": "x₅ ≤ 0.90", "kind": "split"},
        {"id": 6, "lvl": 2, "pos": (380.0, 35.0, -125.0), "label": "x₂ ≤ 2.40", "kind": "split"},
        # Level 3 (8 Leaves)
        {"id": 7, "lvl": 3, "pos": (-455.0, 205.0, 155.0), "label": "C1 · 96%", "kind": "leaf_c"},
        {"id": 8, "lvl": 3, "pos": (-315.0, 205.0, 30.0), "label": "C2 · 88%", "kind": "leaf_p"},
        {"id": 9, "lvl": 3, "pos": (-195.0, 205.0, -140.0), "label": "C1 · 91%", "kind": "leaf_c"},
        {"id": 10, "lvl": 3, "pos": (-55.0, 205.0, -25.0), "label": "C2 · 94%", "kind": "leaf_p"},
        {"id": 11, "lvl": 3, "pos": (55.0, 205.0, 145.0), "label": "C2 · 89%", "kind": "leaf_p"},
        {"id": 12, "lvl": 3, "pos": (195.0, 205.0, 35.0), "label": "C1 · 93%", "kind": "leaf_c"},
        {"id": 13, "lvl": 3, "pos": (315.0, 205.0, -155.0), "label": "C2 · 86%", "kind": "leaf_p"},
        {"id": 14, "lvl": 3, "pos": (455.0, 205.0, -55.0), "label": "C1 · 97%", "kind": "leaf_c"},
    ]

    # Smooth 3D orbital camera keyframes (yaw oscillation + slight pitch breathing)
    frame_angles = [
        (0.24 * math.sin(2 * math.pi * f / FRAMES), 0.14 + 0.05 * math.cos(2 * math.pi * f / FRAMES))
        for f in range(FRAMES)
    ]
    frame_angles.append(frame_angles[0])

    # Precompute projected trajectories for every node
    proj_x: dict[int, list[float]] = {}
    proj_y: dict[int, list[float]] = {}
    proj_s: dict[int, list[float]] = {}
    for n in nodes:
        xs, ys, ss = [], [], []
        for yaw, pitch in frame_angles:
            px, py, sc = project(*n["pos"], yaw, pitch)
            xs.append(px)
            ys.append(py)
            ss.append(sc)
        proj_x[n["id"]] = xs
        proj_y[n["id"]] = ys
        proj_s[n["id"]] = ss

    # Draw 3D Decision Tree Branches (parent -> left/right child)
    edges = [(i, 2 * i + 1, True) for i in range(7)] + [(i, 2 * i + 2, False) for i in range(7)]
    parts.append("<g>")
    for u, v, is_true in edges:
        cls = "branch-true" if is_true else "branch-false"
        x1v, y1v = fmt_vals(proj_x[u]), fmt_vals(proj_y[u])
        x2v, y2v = fmt_vals(proj_x[v]), fmt_vals(proj_y[v])
        for style_cls in ("branch-base", cls):
            parts.append(
                f'<line x1="{proj_x[u][0]:.2f}" y1="{proj_y[u][0]:.2f}" '
                f'x2="{proj_x[v][0]:.2f}" y2="{proj_y[v][0]:.2f}" class="{style_cls}">'
                f'<animate attributeName="x1" values="{x1v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y1" values="{y1v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="x2" values="{x2v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y2" values="{y2v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'</line>'
            )
    parts.append("</g>")

    # Vertical projection drop-lines from Leaves down to the 3D Feature-Space Plane
    parts.append('<g stroke="#8b5cf6" stroke-width="1" stroke-dasharray="3 5" opacity=".42">')
    for n in nodes:
        if n["lvl"] == 3:
            lx, _, lz = n["pos"]
            px_bot_list, py_bot_list = [], []
            for yaw, pitch in frame_angles:
                bx, by, _ = project(lx, y_plane, lz, yaw, pitch)
                px_bot_list.append(bx)
                py_bot_list.append(by)
            parts.append(
                f'<line x1="{proj_x[n["id"]][0]:.1f}" y1="{proj_y[n["id"]][0]:.1f}" '
                f'x2="{px_bot_list[0]:.1f}" y2="{py_bot_list[0]:.1f}">'
                f'<animate attributeName="x1" values="{fmt_vals(proj_x[n["id"]])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y1" values="{fmt_vals(proj_y[n["id"]])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="x2" values="{fmt_vals(px_bot_list)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y2" values="{fmt_vals(py_bot_list)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'</line>'
            )
    parts.append("</g>")

    # 5. Live Animated Inference Data-Sample Pulses (traversing Root -> Leaf)
    sample_paths = [
        ([0, 1, 3, 7], "#38bdf8", 3.4, 0.0),
        ([0, 2, 5, 12], "#f0abfc", 3.8, -1.3),
        ([0, 1, 4, 10], "#fdf4ff", 3.6, -2.4),
    ]
    parts.append('<g filter="url(#glow)">')
    for path_ids, scol, sdur, sbeg in sample_paths:
        # Use frame 0 positions for crisp smooth pulse traversal
        t_vals = ";".join(f"{proj_x[nid][0]:.1f},{proj_y[nid][0]:.1f}" for nid in path_ids)
        parts.append(
            f'<g>'
            f'<animateTransform attributeName="transform" type="translate" values="{t_vals}" '
            f'dur="{sdur:.1f}s" begin="{sbeg:.1f}s" repeatCount="indefinite"/>'
            f'<circle cx="0" cy="0" r="6.5" fill="{scol}" opacity=".95"/>'
            f'<circle cx="0" cy="0" r="12" fill="{scol}" opacity=".25"/>'
            f'</g>'
        )
    parts.append("</g>")

    # 6. Draw 3D Decision Tree Nodes + Floating Split/Class Pills
    parts.append("<g>")
    for n in nodes:
        nid = n["id"]
        kind = n["kind"]
        if kind == "root":
            fill, stroke, base_r = "url(#nodeRoot)", "#fdf4ff", 17.0
        elif kind == "split":
            fill, stroke, base_r = "url(#nodeSplit)", "#e9d5ff", 13.0
        elif kind == "leaf_c":
            fill, stroke, base_r = "url(#nodeLeafCyan)", "#bae6fd", 11.5
        else:
            fill, stroke, base_r = "url(#nodeLeafPink)", "#fbcfe8", 11.5

        xv = fmt_vals(proj_x[nid])
        yv = fmt_vals(proj_y[nid])
        rv = fmt_vals([base_r * s for s in proj_s[nid]])
        halo_rv = fmt_vals([base_r * 2.0 * s for s in proj_s[nid]])
        tx_vals = ";".join(f"{x:.1f},{y:.1f}" for x, y in zip(proj_x[nid], proj_y[nid]))

        # Node glow + orb
        parts.append(
            f'<circle cx="{proj_x[nid][0]:.2f}" cy="{proj_y[nid][0]:.2f}" r="{base_r * 2.0:.2f}" '
            f'fill="{stroke}" opacity=".14" filter="url(#glow)">'
            f'<animate attributeName="cx" values="{xv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{yv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="{halo_rv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></circle>'
        )
        parts.append(
            f'<circle cx="{proj_x[nid][0]:.2f}" cy="{proj_y[nid][0]:.2f}" r="{base_r:.2f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.4" filter="url(#glow)">'
            f'<animate attributeName="cx" values="{xv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{yv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="{rv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></circle>'
        )
        # Floating decision condition / leaf label pill
        pill_w = 88 if kind in ("root", "split") else 74
        pill_y = -32 if kind == "root" else (24 if n["lvl"] == 3 else -24)
        parts.append(
            f'<g>'
            f'<animateTransform attributeName="transform" type="translate" values="{tx_vals}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<rect x="{-pill_w/2:.1f}" y="{pill_y - 11}" width="{pill_w}" height="20" rx="6" '
            f'fill="#0c051e" fill-opacity=".86" stroke="{stroke}" stroke-opacity=".55" stroke-width=".9"/>'
            f'<text x="0" y="{pill_y + 3}" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" '
            f'font-size="11" font-weight="600" fill="#f5f3ff">{n["label"]}</text>'
            f'</g>'
        )
    parts.append("</g>")

    # 7. HUD & Magical Animated Border
    parts.append("""<g class="mono" font-size="16" fill="#e9d5ff">
  <text x="72" y="44">COSMIC DECISION TREE • 3D ORBIT</text>
  <text x="1208" y="44" text-anchor="end" opacity=".92">GINI / ENTROPY SPLITS • TANVI3001</text>
</g>
<g class="mono" font-size="15" fill="#e9d5ff">
  <text x="72" y="924" opacity=".92">ROOT → SPLIT HYPERPLANES → LEAF PREDICTIONS</text>
  <text x="1208" y="924" text-anchor="end" opacity=".92">CYAN = TRUE BRANCH • MAGENTA = FALSE BRANCH</text>
</g>""")
    parts.append(build_magical_border(WIDTH, HEIGHT, 24, corner_scale=1.18, compact=False, firefly_dur=16.0))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "assets" / "decision-tree-3d.svg"
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
