"""Generate a volumetric 3D Cosmic XGBoost Observatory SVG matching neural-hero-3d.svg aesthetics."""

from __future__ import annotations

import math
import random
from pathlib import Path

from generate_purple_theme import build_magical_border

WIDTH = 1280
HEIGHT = 960
CX = WIDTH / 2.0
CY = 465.0
FOCAL = 940.0
FRAMES = 8
DURATION = 6.4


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


def build_tree_nodes(
    offset_x: float,
    offset_y: float,
    offset_z: float,
    tree_idx: int,
    yaw_phase: float,
) -> list[dict]:
    """Build a compact 5-level (31-node: 1->2->4->8->16) true 3D conical tree that fits cleanly inside the frame."""
    y_levels = [-182.0, -102.0, -18.0, 66.0, 148.0]
    radii = [0.0, 44.0, 82.0, 115.0, 142.0]
    nodes: list[dict] = []
    nid = 0
    for lvl in range(5):
        cnt = 1 << lvl
        rad = radii[lvl]
        for k in range(cnt):
            if cnt == 1:
                dx, dz = 0.0, 0.0
            else:
                ang = yaw_phase + (2.0 * math.pi * k) / cnt + lvl * 0.42
                dx = rad * math.cos(ang)
                dz = rad * math.sin(ang)
            if lvl == 0:
                grad, col, r = "nodeRoot", "#e9d5ff", 8.8
            elif lvl < 4:
                grad = "nodeViolet" if (k + tree_idx) % 2 == 0 else "nodeMagenta"
                col = "#c4b5fd" if (k + tree_idx) % 2 == 0 else "#f0abfc"
                r = max(4.6, 6.8 - lvl * 0.65)
            else:
                grad = "nodeCyan" if (k + tree_idx) % 2 == 0 else "nodeMagenta"
                col = "#bae6fd" if (k + tree_idx) % 2 == 0 else "#f0abfc"
                r = 4.4
            nodes.append({
                "id": nid,
                "lvl": lvl,
                "pos": (offset_x + dx, offset_y + y_levels[lvl], offset_z + dz),
                "grad": grad,
                "col": col,
                "r": r,
            })
            nid += 1
    return nodes


def build_svg() -> str:
    rng = random.Random(3005)
    parts: list[str] = []

    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="xgb-title xgb-desc">'
    )
    parts.append('<title id="xgb-title">Cosmic 3D XGBoost Observatory — TanVi3001</title>')
    parts.append(
        '<desc id="xgb-desc">Volumetric 3D rotating XGBoost gradient boosting observatory with '
        '3 multi-layer decision trees, residual energy streams, starfield, and spacetime gravity grid.</desc>'
    )

    # Exact same ethereal cosmic gradients & shaders as neural-hero-3d.svg
    parts.append("""<defs>
  <radialGradient id="bg" cx="50%" cy="48%" r="85%">
    <stop offset="0" stop-color="#140a30"/>
    <stop offset=".42" stop-color="#09051b"/>
    <stop offset=".78" stop-color="#040310"/>
    <stop offset="1" stop-color="#020107"/>
  </radialGradient>
  <radialGradient id="nebViolet" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#8b5cf6" stop-opacity=".34"/>
    <stop offset=".55" stop-color="#4c1d95" stop-opacity=".13"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebMagenta" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#e879f9" stop-opacity=".26"/>
    <stop offset=".55" stop-color="#86198f" stop-opacity=".09"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebIndigo" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#a855f7" stop-opacity=".28"/>
    <stop offset=".55" stop-color="#5b21b6" stop-opacity=".10"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nodeRoot">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".26" stop-color="#f5d0fe"/>
    <stop offset=".66" stop-color="#a855f7"/><stop offset="1" stop-color="#6d28d9"/>
  </radialGradient>
  <radialGradient id="nodeViolet">
    <stop offset="0" stop-color="#f5f3ff"/><stop offset=".26" stop-color="#c4b5fd"/>
    <stop offset=".66" stop-color="#a855f7"/><stop offset="1" stop-color="#6d28d9"/>
  </radialGradient>
  <radialGradient id="nodeCyan">
    <stop offset="0" stop-color="#f0f9ff"/><stop offset=".28" stop-color="#bae6fd"/>
    <stop offset=".68" stop-color="#38bdf8"/><stop offset="1" stop-color="#1e3a8a"/>
  </radialGradient>
  <radialGradient id="nodeMagenta">
    <stop offset="0" stop-color="#fdf4ff"/><stop offset=".28" stop-color="#f5d0fe"/>
    <stop offset=".68" stop-color="#e879f9"/><stop offset="1" stop-color="#86198f"/>
  </radialGradient>
  <radialGradient id="ensSun">
    <stop offset="0" stop-color="#fffbeb"/><stop offset=".35" stop-color="#fde047"/>
    <stop offset=".75" stop-color="#a855f7"/><stop offset="1" stop-color="#4c1d95"/>
  </radialGradient>
  <linearGradient id="edgeGrad" x1="0" x2="1">
    <stop stop-color="#7c3aed"/><stop offset=".5" stop-color="#c4b5fd"/><stop offset="1" stop-color="#e879f9"/>
  </linearGradient>
  <linearGradient id="orbitGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#7c3aed" stop-opacity=".60"/>
    <stop offset="50%" stop-color="#e9d5ff" stop-opacity=".88"/>
    <stop offset="100%" stop-color="#e879f9" stop-opacity=".60"/>
  </linearGradient>
  <linearGradient id="meteorGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="68%" stop-color="#d8b4fe" stop-opacity=".80"/>
    <stop offset="100%" stop-color="#ffffff" stop-opacity="1"/>
  </linearGradient>
  <filter id="glow" x="-250%" y="-250%" width="600%" height="600%">
    <feGaussianBlur stdDeviation="3.4" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="nebSoft" x="-150%" y="-150%" width="400%" height="400%">
    <feGaussianBlur stdDeviation="38"/>
  </filter>
  <clipPath id="clip"><rect width="1280" height="960" rx="24"/></clipPath>
</defs>""")

    parts.append("""<style>
  .mono{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;letter-spacing:1.3px}
  .edge{stroke:url(#edgeGrad);stroke-width:.85;stroke-opacity:.24;fill:none}
  .flow-t{stroke:#bae6fd;stroke-width:1.4;stroke-opacity:.64;fill:none;stroke-dasharray:3 11;animation:dash .68s linear infinite}
  .flow-f{stroke:#f0abfc;stroke-width:1.3;stroke-opacity:.52;fill:none;stroke-dasharray:2 13;animation:dash .76s linear infinite}
  .flow-r{stroke:#fde047;stroke-width:1.4;stroke-opacity:.68;fill:none;stroke-dasharray:3 10;animation:dash .60s linear infinite}
  @keyframes dash{to{stroke-dashoffset:-38}}
</style>""")

    parts.append('<g clip-path="url(#clip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>')

    # 1. Organic Milky Way Nebula Clouds (identical style to neural-hero-3d.svg)
    neb_ids = ["nebViolet", "nebMagenta", "nebIndigo"]
    parts.append('<g filter="url(#nebSoft)">')
    for i in range(20):
        t = i / 19.0
        nx = 120 + t * 1040 + rng.uniform(-120, 120)
        ny = 200 + (1.0 - t) * 480 + rng.uniform(-140, 140)
        rx = rng.uniform(160, 310)
        ry = rng.uniform(110, 210)
        rot = rng.uniform(-35, 35)
        parts.append(
            f'<ellipse cx="{nx:.1f}" cy="{ny:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({rot:.1f} {nx:.1f} {ny:.1f})" fill="url(#{neb_ids[i % 3]})"/>'
        )
    parts.append("</g>")

    # 2. 170-Star Astronomical Field + 4-Point Diffraction Stars + Shooting Stars
    star_colors = ["#ffffff", "#e0f2fe", "#bae6fd", "#fef08a", "#e9d5ff", "#f5d0fe"]
    parts.append("<g>")
    for _ in range(170):
        sx = rng.uniform(26, WIDTH - 26)
        sy = rng.uniform(26, HEIGHT - 26)
        sr = rng.choice([0.6, 0.8, 1.0, 1.2, 1.5, 1.8])
        col = rng.choice(star_colors)
        dur = rng.uniform(2.4, 5.4)
        beg = -rng.uniform(0, 4.5)
        parts.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="{col}">'
            f'<animate attributeName="opacity" values=".18;.95;.18" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>'
        )
    for bx, by, br, bcol in [
        (145, 130, 15, "#e0f2fe"), (1135, 140, 16, "#fae8ff"),
        (640, 96, 11, "#ffffff"), (170, 810, 14, "#fef9c3"), (1110, 800, 15, "#bae6fd"),
    ]:
        inn = br * 0.16
        d = (
            f"M{bx} {by-br} L{bx+inn:.1f} {by-inn:.1f} L{bx+br} {by} L{bx+inn:.1f} {by+inn:.1f} "
            f"L{bx} {by+br} L{bx-inn:.1f} {by+inn:.1f} L{bx-br} {by} L{bx-inn:.1f} {by-inn:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{bcol}" filter="url(#glow)">'
            f'<animate attributeName="opacity" values=".4;1;.4" dur="3.4s" repeatCount="indefinite"/></path>'
        )
    # 2 Shooting stars
    for x0, y0, x1, y1, dx, dy, mdur, mbeg in [
        (-150, 95, 1400, 520, 115, 44, 5.8, 0.0),
        (240, -70, 1360, 380, 100, 40, 7.2, -3.1),
    ]:
        parts.append(
            f'<line x1="{x0}" y1="{y0}" x2="{x0+dx}" y2="{y0+dy}" stroke="url(#meteorGrad)" stroke-width="2.0" stroke-linecap="round">'
            f'<animate attributeName="x1" values="{x0};{x1}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="x2" values="{x0+dx};{x1+dx}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y1" values="{y0};{y1}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="{y0+dy};{y1+dy}" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;0" dur="{mdur}s" begin="{mbeg}s" repeatCount="indefinite"/></line>'
        )
    parts.append("</g>")

    # 3. Curved 3D Spacetime Gravity Grid (Bottom — identical to neural-hero-3d.svg)
    parts.append('<g opacity=".36" stroke="#7c3aed" stroke-width=".9" fill="none">')
    for r in range(7):
        z_d = -200 + r * 70
        pts = []
        for c in range(15):
            gx = -560 + c * (1120 / 14)
            dist = math.hypot(gx / 560.0, (z_d - 30) / 280.0)
            dip = 34.0 * math.exp(-dist * dist * 2.4)
            px, py, _ = project(gx, 285 + dip, z_d, 0.0, 0.16)
            pts.append(f"{px:.1f},{py:.1f}")
        parts.append(f'<polyline points="{" ".join(pts)}" stroke-opacity="{0.22 + r * 0.05:.2f}"/>')
    for c in range(15):
        gx = -560 + c * (1120 / 14)
        pts = []
        for r in range(7):
            z_d = -200 + r * 70
            dist = math.hypot(gx / 560.0, (z_d - 30) / 280.0)
            dip = 34.0 * math.exp(-dist * dist * 2.4)
            px, py, _ = project(gx, 285 + dip, z_d, 0.0, 0.16)
            pts.append(f"{px:.1f},{py:.1f}")
        parts.append(f'<polyline points="{" ".join(pts)}" stroke-opacity=".28"/>')
    parts.append("</g>")

    # 4. Celestial Orbital Ring enveloping the 3D XGBoost Ensemble
    parts.append(f'<g transform="translate({CX:.0f} {CY:.0f}) rotate(-11)">')
    parts.append('<ellipse cx="0" cy="0" rx="580" ry="225" fill="none" stroke="url(#orbitGrad)" stroke-width="1.3" stroke-dasharray="7 11" opacity=".48"/>')
    parts.append('<ellipse cx="0" cy="0" rx="455" ry="165" fill="none" stroke="#c084fc" stroke-width="1.0" stroke-dasharray="3 12" opacity=".34"/>')
    parts.append("</g>")

    # 5. Volumetric 3D Orbiting XGBoost Ensemble (3 Staggered 5-Level Conical Trees = 93 Nodes)
    frame_angles = [
        (0.32 * math.sin(2 * math.pi * f / FRAMES), 0.21 + 0.06 * math.cos(2 * math.pi * f / FRAMES))
        for f in range(FRAMES)
    ]
    frame_angles.append(frame_angles[0])

    # Compactly staggered in X, Y, and Z so all 93 nodes stay safely inside the border
    tree_specs = [
        {"idx": 0, "ox": -248.0, "oy": 24.0, "oz": -135.0, "phase": 0.2, "title": "f₁(x)"},
        {"idx": 1, "ox": 8.0, "oy": -52.0, "oz": 25.0, "phase": 1.1, "title": "η·f₂(x)"},
        {"idx": 2, "ox": 265.0, "oy": -6.0, "oz": 175.0, "phase": 2.0, "title": "η·f₃(x)"},
    ]

    ens_pos = (0.0, 260.0, -15.0)
    ens_x = [project(*ens_pos, yw, pt)[0] for yw, pt in frame_angles]
    ens_y = [project(*ens_pos, yw, pt)[1] for yw, pt in frame_angles]
    ens_s = [project(*ens_pos, yw, pt)[2] for yw, pt in frame_angles]

    projected_trees = []
    for spec in tree_specs:
        nodes = build_tree_nodes(spec["ox"], spec["oy"], spec["oz"], spec["idx"], spec["phase"])
        px_m, py_m, ps_m = {}, {}, {}
        for n in nodes:
            xs, ys, ss = [], [], []
            for yw, pt in frame_angles:
                px, py, sc = project(*n["pos"], yw, pt)
                xs.append(px)
                ys.append(py)
                ss.append(sc)
            px_m[n["id"]] = xs
            py_m[n["id"]] = ys
            ps_m[n["id"]] = ss
        projected_trees.append((spec, nodes, px_m, py_m, ps_m))

    # Draw delicate synaptic branches + dense cross-tree & lateral inter-node propagation!
    parts.append("<g>")
    # Dense cross-tree residual & inter-node propagation mesh (Tree 1 -> Tree 2 -> Tree 3)
    cross_pairs = [
        (0, 0, "flow-r"), (2, 0, "flow-r"), (2, 1, "flow-t"),
        (6, 1, "flow-r"), (5, 3, "flow-f"), (6, 4, "flow-r"),
        (13, 3, "flow-t"), (14, 7, "flow-r"), (12, 8, "flow-f"),
        (28, 15, "flow-r"), (30, 17, "flow-t"), (26, 19, "flow-f"),
    ]
    for ti in range(2):
        _, _, px1, py1, _ = projected_trees[ti]
        _, _, px2, py2, _ = projected_trees[ti + 1]
        for u, v, fcls in cross_pairs:
            parts.append(
                f'<line x1="{px1[u][0]:.1f}" y1="{py1[u][0]:.1f}" x2="{px2[v][0]:.1f}" y2="{py2[v][0]:.1f}" class="{fcls}" opacity=".75">'
                f'<animate attributeName="x1" values="{fmt_vals(px1[u])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y1" values="{fmt_vals(py1[u])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="x2" values="{fmt_vals(px2[v])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y2" values="{fmt_vals(py2[v])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></line>'
            )

    # Tree 3D conical depth-rings + lateral sibling propagation + internal branches + leaf-to-ensemble hairlines
    edges = [(i, 2 * i + 1, True) for i in range(15)] + [(i, 2 * i + 2, False) for i in range(15)]
    y_lvls = [-182.0, -102.0, -18.0, 66.0, 148.0]
    r_lvls = [0.0, 44.0, 82.0, 115.0, 142.0]
    for spec, nodes, px_m, py_m, ps_m in projected_trees:
        # Lateral propagation links between sibling nodes on levels 2, 3, 4
        for start_id, count in ((3, 4), (7, 8), (15, 16)):
            for k in range(count):
                u = start_id + k
                v = start_id + ((k + 1) % count)
                lcls = "flow-t" if k % 2 == 0 else "flow-f"
                parts.append(
                    f'<line x1="{px_m[u][0]:.1f}" y1="{py_m[u][0]:.1f}" x2="{px_m[v][0]:.1f}" y2="{py_m[v][0]:.1f}" class="{lcls}" opacity=".42">'
                    f'<animate attributeName="x1" values="{fmt_vals(px_m[u])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y1" values="{fmt_vals(py_m[u])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="x2" values="{fmt_vals(px_m[v])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y2" values="{fmt_vals(py_m[v])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></line>'
                )
        # Projected 3D circular level hoops around each tree cone (makes 3D volume unmistakable!)
        for lvl_i in (2, 3, 4):
            rad = r_lvls[lvl_i]
            ring_frames = []
            for yw, pt in frame_angles:
                rpts = []
                for k in range(21):
                    a = 2.0 * math.pi * k / 20.0
                    rx, ry, _ = project(spec["ox"] + rad * math.cos(a), spec["oy"] + y_lvls[lvl_i], spec["oz"] + rad * math.sin(a), yw, pt)
                    rpts.append(f"{rx:.1f},{ry:.1f}")
                ring_frames.append(" ".join(rpts))
            parts.append(
                f'<polyline points="{ring_frames[0]}" fill="none" stroke="#a855f7" stroke-width=".9" stroke-dasharray="3 6" stroke-opacity=".30">'
                f'<animate attributeName="points" values="{";".join(ring_frames)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></polyline>'
            )

        for u, v, is_true in edges:
            cls = "flow-t" if is_true else "flow-f"
            for sc in ("edge", cls):
                parts.append(
                    f'<line x1="{px_m[u][0]:.2f}" y1="{py_m[u][0]:.2f}" x2="{px_m[v][0]:.2f}" y2="{py_m[v][0]:.2f}" class="{sc}">'
                    f'<animate attributeName="x1" values="{fmt_vals(px_m[u])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y1" values="{fmt_vals(py_m[u])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="x2" values="{fmt_vals(px_m[v])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y2" values="{fmt_vals(py_m[v])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></line>'
                )
        # Fine convergence hairlines from 16 leaves -> Ensemble Star Core
        for leaf_id in range(15, 31):
            sc = "flow-t" if leaf_id % 4 == 0 else "edge"
            parts.append(
                f'<line x1="{px_m[leaf_id][0]:.1f}" y1="{py_m[leaf_id][0]:.1f}" x2="{ens_x[0]:.1f}" y2="{ens_y[0]:.1f}" class="{sc}">'
                f'<animate attributeName="x1" values="{fmt_vals(px_m[leaf_id])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y1" values="{fmt_vals(py_m[leaf_id])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="x2" values="{fmt_vals(ens_x)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y2" values="{fmt_vals(ens_y)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></line>'
            )
    parts.append("</g>")

    # Draw delicate neural-hero-3d style star-nodes (zero plastic specular dots!)
    parts.append("<g>")
    for spec, nodes, px_m, py_m, ps_m in projected_trees:
        # Subtle minimal tree label above Root (no box!)
        t_vals = ";".join(f"{x:.1f},{y - 28:.1f}" for x, y in zip(px_m[0], py_m[0]))
        parts.append(
            f'<text x="0" y="0" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="#e9d5ff" opacity=".88">'
            f'<animateTransform attributeName="transform" type="translate" values="{t_vals}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'{spec["title"]}</text>'
        )
        for n in nodes:
            nid = n["id"]
            xv, yv = fmt_vals(px_m[nid]), fmt_vals(py_m[nid])
            rv = fmt_vals([n["r"] * s for s in ps_m[nid]])
            hrv = fmt_vals([n["r"] * 2.1 * s for s in ps_m[nid]])
            # Soft cosmic aura
            parts.append(
                f'<circle cx="{px_m[nid][0]:.2f}" cy="{py_m[nid][0]:.2f}" r="{n["r"] * 2.1:.2f}" '
                f'fill="{n["col"]}" opacity=".14" filter="url(#glow)">'
                f'<animate attributeName="cx" values="{xv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cy" values="{yv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="r" values="{hrv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></circle>'
            )
            # Glowing star-node core (exact neural-hero-3d shader)
            parts.append(
                f'<circle cx="{px_m[nid][0]:.2f}" cy="{py_m[nid][0]:.2f}" r="{n["r"]:.2f}" '
                f'fill="url(#{n["grad"]})" stroke="{n["col"]}" stroke-width=".9" filter="url(#glow)">'
                f'<animate attributeName="cx" values="{xv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cy" values="{yv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="r" values="{rv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values=".55;1;.55" dur="1.6s" begin="{-(spec["idx"] * 0.45 + n["lvl"] * 0.22):.2f}s" repeatCount="indefinite"/></circle>'
            )

    # Radiant Ensemble Summation Star Core (Σ ŷ) at bottom center
    ens_vals = ";".join(f"{x:.1f},{y:.1f}" for x, y in zip(ens_x, ens_y))
    parts.append(
        f'<g filter="url(#glow)">'
        f'<animateTransform attributeName="transform" type="translate" values="{ens_vals}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
        f'<circle cx="0" cy="0" r="26" fill="#a855f7" opacity=".20">'
        f'<animate attributeName="r" values="22;36;22" dur="3.0s" repeatCount="indefinite"/></circle>'
        f'<circle cx="0" cy="0" r="14" fill="url(#ensSun)" stroke="#fdf4ff" stroke-width="1.2"/>'
        f'<text x="0" y="34" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="#f5f3ff">Σ ŷᵢ</text>'
        f'</g>'
    )
    parts.append("</g>")

    # 6. Minimal Cosmic Observatory HUD & Magical Animated Border (zero boxes!)
    parts.append("""<g class="mono" font-size="15.5" fill="#e9d5ff">
  <text x="72" y="44">COSMIC 3D XGBOOST OBSERVATORY • 3D ORBIT</text>
  <text x="1208" y="44" text-anchor="end" opacity=".90">3 BOOSTED TREES • 93 NODES • TANVI3001</text>
</g>
<g class="mono" font-size="13.5" fill="#e9d5ff">
  <text x="72" y="924" opacity=".90">ŷᵢ = f₁(xᵢ) + η·f₂(xᵢ) + … + η·fₖ(xᵢ)  ·  L(φ) = Σ l(yᵢ,ŷᵢ) + Σ Ω(fₖ)</text>
  <text x="1208" y="924" text-anchor="end" opacity=".90">CYAN = TRUE • MAGENTA = FALSE • GOLD = RESIDUAL</text>
</g>""")
    parts.append(build_magical_border(WIDTH, HEIGHT, 24, corner_scale=1.18, compact=False, firefly_dur=15.0))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "assets" / "decision-tree-3d.svg"
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
