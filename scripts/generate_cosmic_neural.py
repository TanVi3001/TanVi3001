"""Generate a cosmic/astronomical 3D neural network SVG for GitHub profile README."""

from __future__ import annotations

import math
import random
from pathlib import Path

WIDTH = 1280
HEIGHT = 1080
CX = WIDTH / 2.0
CY = 515.0
FOCAL = 1150.0
FRAMES = 8
DURATION = 9.0


def project(x: float, y: float, z: float, yaw: float, pitch: float) -> tuple[float, float, float]:
    """Project a 3D point with yaw/pitch rotation into 2D screen coordinates + scale."""
    cy, sy = math.cos(yaw), math.sin(yaw)
    cp, sp = math.cos(pitch), math.sin(pitch)

    x1 = x * cy + z * sy
    z1 = -x * sy + z * cy
    y2 = y * cp - z1 * sp
    z2 = y * sp + z1 * cp

    scale = FOCAL / (FOCAL + z2)
    return CX + x1 * scale, CY + y2 * scale, scale


def fmt_vals(vals: list[float]) -> str:
    """Format keyframe values for SVG <animate>."""
    return ";".join(f"{v:.2f}" for v in vals)


def build_svg() -> str:
    rng = random.Random(3001)
    parts: list[str] = []

    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">'
    )
    parts.append("<title id=\"title\">Cosmic 3D Neural Observatory — TanVi3001</title>")
    parts.append(
        "<desc id=\"desc\">Procedural astronomical deep-space 3D neural network with "
        "organic nebulae, starfield, orbiting planets, spacetime grid, and neural pulses.</desc>"
    )

    # Definitions
    parts.append("""<defs>
  <radialGradient id="bg" cx="50%" cy="48%" r="85%">
    <stop offset="0" stop-color="#140a30"/>
    <stop offset=".42" stop-color="#09051b"/>
    <stop offset=".78" stop-color="#040310"/>
    <stop offset="1" stop-color="#020107"/>
  </radialGradient>
  <radialGradient id="nebViolet" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#8b5cf6" stop-opacity=".30"/>
    <stop offset=".55" stop-color="#4c1d95" stop-opacity=".11"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebCyan" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#38bdf8" stop-opacity=".24"/>
    <stop offset=".55" stop-color="#1d4ed8" stop-opacity=".08"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebMagenta" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#e879f9" stop-opacity=".22"/>
    <stop offset=".55" stop-color="#86198f" stop-opacity=".08"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebGold" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#fbbf24" stop-opacity=".14"/>
    <stop offset=".6" stop-color="#92400e" stop-opacity=".04"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nodeViolet">
    <stop offset="0" stop-color="#f5f3ff"/><stop offset=".26" stop-color="#c4b5fd"/>
    <stop offset=".66" stop-color="#a855f7"/><stop offset="1" stop-color="#6d28d9"/>
  </radialGradient>
  <radialGradient id="nodeCyan">
    <stop offset="0" stop-color="#f0f9ff"/><stop offset=".28" stop-color="#bae6fd"/>
    <stop offset=".68" stop-color="#38bdf8"/><stop offset="1" stop-color="#0369a1"/>
  </radialGradient>
  <radialGradient id="nodeMagenta">
    <stop offset="0" stop-color="#fdf4ff"/><stop offset=".28" stop-color="#f5d0fe"/>
    <stop offset=".68" stop-color="#e879f9"/><stop offset="1" stop-color="#86198f"/>
  </radialGradient>
  <radialGradient id="planetCyan" cx="32%" cy="30%" r="68%">
    <stop offset="0" stop-color="#e0f2fe"/><stop offset=".45" stop-color="#38bdf8"/><stop offset="1" stop-color="#0f172a"/>
  </radialGradient>
  <radialGradient id="planetGold" cx="32%" cy="30%" r="68%">
    <stop offset="0" stop-color="#fef9c3"/><stop offset=".45" stop-color="#f59e0b"/><stop offset="1" stop-color="#451a03"/>
  </radialGradient>
  <linearGradient id="edgeGrad" x1="0" x2="1">
    <stop stop-color="#38bdf8"/><stop offset=".5" stop-color="#c4b5fd"/><stop offset="1" stop-color="#e879f9"/>
  </linearGradient>
  <linearGradient id="orbitGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity=".65"/>
    <stop offset="50%" stop-color="#e9d5ff" stop-opacity=".85"/>
    <stop offset="100%" stop-color="#e879f9" stop-opacity=".65"/>
  </linearGradient>
  <linearGradient id="meteorGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="68%" stop-color="#bae6fd" stop-opacity=".75"/>
    <stop offset="100%" stop-color="#ffffff" stop-opacity="1"/>
  </linearGradient>
  <filter id="glow" x="-250%" y="-250%" width="600%" height="600%">
    <feGaussianBlur stdDeviation="3.4" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="nebSoft" x="-150%" y="-150%" width="400%" height="400%">
    <feGaussianBlur stdDeviation="38"/>
  </filter>
  <clipPath id="clip"><rect width="1280" height="1080" rx="24"/></clipPath>
</defs>""")

    parts.append("""<style>
  .mono{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;letter-spacing:1.3px}
  .edge{stroke:url(#edgeGrad);stroke-width:.85;stroke-opacity:.20;fill:none}
  .flow{stroke:#bae6fd;stroke-width:1.45;stroke-opacity:.62;fill:none;stroke-dasharray:3 11;animation:dash .75s linear infinite}
  .back{stroke:#f0abfc;stroke-width:1.25;stroke-opacity:.44;fill:none;stroke-dasharray:2 14;animation:back .95s linear infinite}
  @keyframes dash{to{stroke-dashoffset:-42}}
  @keyframes back{to{stroke-dashoffset:48}}
</style>""")

    parts.append('<g clip-path="url(#clip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>')

    # 1. Organic Milky Way / JWST Nebula Clouds
    neb_ids = ["nebViolet", "nebCyan", "nebMagenta", "nebGold"]
    parts.append('<g filter="url(#nebSoft)">')
    for i in range(24):
        t = i / 23.0
        nx = 120 + t * 1040 + rng.uniform(-130, 130)
        ny = 250 + (1.0 - t) * 520 + rng.uniform(-160, 160)
        rx = rng.uniform(160, 320)
        ry = rng.uniform(110, 220)
        rot = rng.uniform(-35, 35)
        nid = neb_ids[i % len(neb_ids)]
        parts.append(
            f'<ellipse cx="{nx:.1f}" cy="{ny:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({rot:.1f} {nx:.1f} {ny:.1f})" fill="url(#{nid})"/>'
        )
    parts.append("</g>")

    # 2. Procedural 180-Star Astronomical Field
    star_colors = ["#ffffff", "#e0f2fe", "#bae6fd", "#fef08a", "#fed7aa", "#e9d5ff"]
    parts.append("<g>")
    for _ in range(180):
        sx = rng.uniform(24, WIDTH - 24)
        sy = rng.uniform(24, HEIGHT - 24)
        sr = rng.choice([0.6, 0.8, 1.0, 1.2, 1.5, 1.9])
        col = rng.choice(star_colors)
        dur = rng.uniform(2.6, 5.8)
        begin = -rng.uniform(0, 5.0)
        lo = rng.uniform(0.18, 0.45)
        hi = rng.uniform(0.72, 1.0)
        parts.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="{col}" opacity="{hi:.2f}">'
            f'<animate attributeName="opacity" values="{lo:.2f};{hi:.2f};{lo:.2f}" '
            f'dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></circle>'
        )

    # 4-point JWST diffraction stars
    bright_stars = [
        (165, 135, 16, "#e0f2fe", 3.1, 0.0),
        (1110, 155, 18, "#fae8ff", 3.7, -1.3),
        (615, 98, 11, "#ffffff", 2.9, -0.7),
        (260, 935, 15, "#fef9c3", 4.0, -1.8),
        (1015, 910, 16, "#bae6fd", 3.4, -2.2),
        (95, 620, 12, "#e9d5ff", 3.8, -0.9),
        (1185, 675, 13, "#fef08a", 4.2, -1.5),
    ]
    for bx, by, br, bcol, bdur, bbeg in bright_stars:
        inner = br * 0.16
        d = (
            f"M{bx} {by - br} L{bx + inner:.1f} {by - inner:.1f} "
            f"L{bx + br} {by} L{bx + inner:.1f} {by + inner:.1f} "
            f"L{bx} {by + br} L{bx - inner:.1f} {by + inner:.1f} "
            f"L{bx - br} {by} L{bx - inner:.1f} {by - inner:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{bcol}" filter="url(#glow)">'
            f'<animate attributeName="opacity" values=".45;1;.45" dur="{bdur}s" begin="{bbeg}s" repeatCount="indefinite"/></path>'
        )

    # 3 Diagonal Shooting Stars
    meteors = [
        (-160, 90, 1420, 560, 120, 48, 5.4, 0.0),
        (-140, 680, 1380, 1080, 110, 42, 6.9, -2.7),
        (280, -80, 1360, 390, 105, 44, 7.6, -4.4),
    ]
    for x0, y0, x1, y1, dx, dy, mdur, mbeg in meteors:
        parts.append(
            f'<line x1="{x0}" y1="{y0}" x2="{x0 + dx}" y2="{y0 + dy}" '
            f'stroke="url(#meteorGrad)" stroke-width="2.2" stroke-linecap="round">'
            f'<animate attributeName="x1" values="{x0};{x1}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="x2" values="{x0 + dx};{x1 + dx}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y1" values="{y0};{y1}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="{y0 + dy};{y1 + dy}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;0" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/></line>'
        )
    parts.append("</g>")

    # 3. 3D Spacetime Gravity Grid (bottom)
    parts.append('<g opacity=".36" stroke="#7c3aed" stroke-width=".9" fill="none">')
    grid_rows = 7
    grid_cols = 14
    for r in range(grid_rows):
        z_depth = -220 + r * 75
        pts = []
        for c in range(grid_cols + 1):
            gx = -560 + c * (1120 / grid_cols)
            dist = math.hypot(gx / 560.0, (z_depth - 40) / 300.0)
            dip = 36.0 * math.exp(-dist * dist * 2.4)
            px, py, _ = project(gx, 305 + dip, z_depth, 0.0, 0.16)
            pts.append(f"{px:.1f},{py:.1f}")
        parts.append(f'<polyline points="{" ".join(pts)}" stroke-opacity="{0.22 + r * 0.05:.2f}"/>')
    for c in range(grid_cols + 1):
        gx = -560 + c * (1120 / grid_cols)
        pts = []
        for r in range(grid_rows):
            z_depth = -220 + r * 75
            dist = math.hypot(gx / 560.0, (z_depth - 40) / 300.0)
            dip = 36.0 * math.exp(-dist * dist * 2.4)
            px, py, _ = project(gx, 305 + dip, z_depth, 0.0, 0.16)
            pts.append(f"{px:.1f},{py:.1f}")
        parts.append(f'<polyline points="{" ".join(pts)}" stroke-opacity=".28"/>')
    parts.append("</g>")

    # 4. Celestial Orbital Rings & Orbiting Planets
    parts.append(f'<g transform="translate({CX:.0f} {CY:.0f}) rotate(-13)">')
    parts.append(
        '<ellipse cx="0" cy="0" rx="575" ry="235" fill="none" stroke="url(#orbitGrad)" '
        'stroke-width="1.6" stroke-dasharray="8 10" opacity=".62"/>'
    )
    parts.append(
        '<ellipse cx="0" cy="0" rx="450" ry="170" fill="none" stroke="#38bdf8" '
        'stroke-width="1.15" stroke-dasharray="3 12" opacity=".46"/>'
    )
    # Orbiting Cyan Ice Giant (16-step smooth orbit)
    orb_steps = 16
    cx_vals = [575 * math.cos(2 * math.pi * k / orb_steps) for k in range(orb_steps + 1)]
    cy_vals = [235 * math.sin(2 * math.pi * k / orb_steps) for k in range(orb_steps + 1)]
    parts.append(
        f'<circle cx="{cx_vals[0]:.1f}" cy="{cy_vals[0]:.1f}" r="12" fill="url(#planetCyan)" filter="url(#glow)">'
        f'<animate attributeName="cx" values="{fmt_vals(cx_vals)}" dur="28s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{fmt_vals(cy_vals)}" dur="28s" repeatCount="indefinite"/></circle>'
    )
    parts.append("</g>")

    # Second tilted orbit with Saturn-like ringed planet
    parts.append(f'<g transform="translate({CX:.0f} {CY:.0f}) rotate(12)">')
    parts.append(
        '<ellipse cx="0" cy="0" rx="615" ry="290" fill="none" stroke="#e879f9" '
        'stroke-width="1.15" stroke-dasharray="4 14" opacity=".42"/>'
    )
    parts.append(
        '<g transform="translate(-520, -155) rotate(-20)">'
        '<ellipse cx="0" cy="0" rx="30" ry="8.5" fill="none" stroke="#fde68a" stroke-width="2.1" opacity=".85"/>'
        '<circle cx="0" cy="0" r="13.5" fill="url(#planetGold)" filter="url(#glow)"/>'
        '</g>'
    )
    parts.append("</g>")

    # 5. 5-Layer 3D Rotating Neural Network
    layer_sizes = [6, 8, 9, 7, 5]
    layer_x = [-430.0, -215.0, 0.0, 215.0, 430.0]
    layer_z_radius = [70.0, 125.0, 155.0, 125.0, 75.0]
    layer_y_span = [470.0, 560.0, 610.0, 530.0, 430.0]
    layer_nodes: list[list[tuple[float, float, float]]] = []

    for li, count in enumerate(layer_sizes):
        nodes = []
        for ni in range(count):
            frac = (ni / (count - 1)) - 0.5 if count > 1 else 0.0
            ny = frac * layer_y_span[li]
            angle = ni * 1.15 + li * 0.7
            nz = math.sin(angle) * layer_z_radius[li]
            nx = layer_x[li] + math.cos(angle) * 26.0
            nodes.append((nx, ny, nz))
        layer_nodes.append(nodes)

    # Precompute 3D camera keyframes (smooth yaw & pitch oscillation)
    cam_frames = []
    for f in range(FRAMES + 1):
        t = 2 * math.pi * f / FRAMES
        yaw = 0.22 * math.sin(t)
        pitch = 0.09 * math.cos(t)
        cam_frames.append((yaw, pitch))

    # Edges + forward/backprop pulses
    parts.append("<g>")
    for li in range(len(layer_nodes) - 1):
        for i, n1 in enumerate(layer_nodes[li]):
            for j, n2 in enumerate(layer_nodes[li + 1]):
                # Keep connections clean and legible (skip a few far diagonal edges in dense middle layers)
                if len(layer_nodes[li]) >= 8 and abs(i - j) > 4:
                    continue
                x1s, y1s, x2s, y2s = [], [], [], []
                for yaw, pitch in cam_frames:
                    px1, py1, _ = project(*n1, yaw, pitch)
                    px2, py2, _ = project(*n2, yaw, pitch)
                    x1s.append(px1)
                    y1s.append(py1)
                    x2s.append(px2)
                    y2s.append(py2)

                cls = "edge"
                if (i + j + li) % 7 == 0:
                    cls = "flow"
                elif (i + j + li) % 11 == 0:
                    cls = "back"

                parts.append(
                    f'<line x1="{x1s[0]:.1f}" y1="{y1s[0]:.1f}" x2="{x2s[0]:.1f}" y2="{y2s[0]:.1f}" class="{cls}">'
                    f'<animate attributeName="x1" values="{fmt_vals(x1s)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y1" values="{fmt_vals(y1s)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="x2" values="{fmt_vals(x2s)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y2" values="{fmt_vals(y2s)}" dur="{DURATION}s" repeatCount="indefinite"/></line>'
                )
    parts.append("</g>")

    # Nodes
    node_styles = [
        ("nodeCyan", "#38bdf8"),
        ("nodeViolet", "#a855f7"),
        ("nodeViolet", "#c4b5fd"),
        ("nodeMagenta", "#e879f9"),
        ("nodeCyan", "#38bdf8"),
    ]
    parts.append("<g>")
    for li, nodes in enumerate(layer_nodes):
        grad_id, stroke_col = node_styles[li]
        for ni, n in enumerate(nodes):
            pxs, pys, r_halo, r_core = [], [], [], []
            for yaw, pitch in cam_frames:
                px, py, sc = project(*n, yaw, pitch)
                pxs.append(px)
                pys.append(py)
                r_halo.append(16.5 * sc)
                r_core.append(8.2 * sc)
            phase = -((li * 0.35 + ni * 0.14) % 1.4)
            parts.append(
                f'<circle cx="{pxs[0]:.1f}" cy="{pys[0]:.1f}" r="{r_halo[0]:.1f}" fill="{stroke_col}" opacity=".14" filter="url(#glow)">'
                f'<animate attributeName="cx" values="{fmt_vals(pxs)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cy" values="{fmt_vals(pys)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                f'<animate attributeName="r" values="{fmt_vals(r_halo)}" dur="{DURATION}s" repeatCount="indefinite"/></circle>'
            )
            parts.append(
                f'<circle cx="{pxs[0]:.1f}" cy="{pys[0]:.1f}" r="{r_core[0]:.1f}" fill="url(#{grad_id})" stroke="{stroke_col}" stroke-width="1" filter="url(#glow)">'
                f'<animate attributeName="cx" values="{fmt_vals(pxs)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cy" values="{fmt_vals(pys)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                f'<animate attributeName="r" values="{fmt_vals(r_core)}" dur="{DURATION}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values=".78;1;.78" dur="1.5s" begin="{phase:.2f}s" repeatCount="indefinite"/></circle>'
            )
    parts.append("</g>")

    # 6. Astronomical Observatory HUD & Corner Reticles
    parts.append("""<g stroke="#a78bfa" stroke-width="1.3" stroke-opacity=".55" fill="none">
  <path d="M 22 46 L 22 22 L 46 22"/>
  <path d="M 1234 22 L 1258 22 L 1258 46"/>
  <path d="M 22 1034 L 22 1058 L 46 1058"/>
  <path d="M 1234 1058 L 1258 1058 L 1258 1034"/>
</g>
<g class="mono" font-size="13" fill="#e9d5ff">
  <text x="58" y="42">COSMIC NEURAL OBSERVATORY • 3D ORBIT</text>
  <text x="1222" y="42" text-anchor="end" opacity=".88">DEEP FIELD TELEMETRY • TANVI3001</text>
</g>
<g class="mono" font-size="12" fill="#e9d5ff">
  <text x="58" y="1044" opacity=".90">INPUT → HIDDEN CONSTELLATIONS → OUTPUT</text>
  <text x="1222" y="1044" text-anchor="end" opacity=".90">CYAN/VIOLET = FORWARD • MAGENTA = BACKPROP</text>
</g>
<rect x="1.5" y="1.5" width="1277" height="1077" rx="24" fill="none" stroke="#8b5cf6" stroke-width="1.8" stroke-opacity=".68"/>
</g>
</svg>""")

    return "\n".join(parts)


if __name__ == "__main__":
    out_path = Path(__file__).resolve().parent.parent / "assets" / "neural-hero-3d.svg"
    out_path.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out_path} ({out_path.stat().st_size:,} bytes)")
