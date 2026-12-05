"""Generate a fast, multi-branch animated 3D Cosmic XGBoost Ensemble (3 Boosted Trees) SVG."""

from __future__ import annotations

import math
import random
from pathlib import Path

from generate_purple_theme import build_magical_border

WIDTH = 1280
HEIGHT = 960
CX = WIDTH / 2.0
CY = 455.0
FOCAL = 1200.0
FRAMES = 8
DURATION = 5.2  # Faster, snappier 3D orbit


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


def build_tree_nodes(offset_x: float, offset_z: float, tree_idx: int) -> list[dict]:
    """Build a 4-level (15-node: 1->2->4->8) 3D decision tree centered at (offset_x, offset_z)."""
    y_levels = [-265.0, -135.0, 5.0, 145.0]
    spans_x = [0.0, 92.0, 142.0, 166.0]
    z_jitter = [
        [0.0],
        [42.0, -42.0],
        [58.0, -34.0, 38.0, -56.0],
        [64.0, 12.0, -48.0, -10.0, 52.0, 8.0, -54.0, -18.0],
    ]
    nodes: list[dict] = []
    nid = 0
    for lvl in range(4):
        count = 1 << lvl
        span = spans_x[lvl]
        for k in range(count):
            if count == 1:
                dx = 0.0
            else:
                dx = -span + (2.0 * span * k) / (count - 1)
            dz = z_jitter[lvl][k]
            kind = "root" if lvl == 0 else ("split" if lvl < 3 else ("leaf_c" if (k + tree_idx) % 2 == 0 else "leaf_p"))
            nodes.append({
                "local_id": nid,
                "lvl": lvl,
                "pos": (offset_x + dx, y_levels[lvl], offset_z + dz),
                "kind": kind,
            })
            nid += 1
    return nodes


def build_svg() -> str:
    rng = random.Random(2026)
    parts: list[str] = []

    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="xgb-title xgb-desc">'
    )
    parts.append('<title id="xgb-title">Cosmic 3D XGBoost Ensemble Observatory — TanVi3001</title>')
    parts.append(
        '<desc id="xgb-desc">Fast animated 3D XGBoost gradient boosting ensemble with 3 multi-branch '
        'decision trees (45 nodes), residual boosting streams, and ensemble prediction core.</desc>'
    )

    parts.append("""<defs>
  <radialGradient id="xgbBg" cx="50%" cy="46%" r="85%">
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
    <stop offset="0" stop-color="#e879f9" stop-opacity=".28"/>
    <stop offset=".55" stop-color="#86198f" stop-opacity=".09"/>
    <stop offset="1" stop-color="#020107" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="nebC" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#38bdf8" stop-opacity=".22"/>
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
  <radialGradient id="ensCore">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".30" stop-color="#bae6fd"/>
    <stop offset=".65" stop-color="#a855f7"/><stop offset="1" stop-color="#4c1d95"/>
  </radialGradient>
  <filter id="glow" x="-200%" y="-200%" width="500%" height="500%">
    <feGaussianBlur stdDeviation="3.0" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="nebSoft" x="-150%" y="-150%" width="400%" height="400%">
    <feGaussianBlur stdDeviation="36"/>
  </filter>
  <clipPath id="xgbClip"><rect width="1280" height="960" rx="24"/></clipPath>
</defs>""")

    parts.append("""<style>
  .mono{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;letter-spacing:1.25px}
  .branch-true{stroke:#38bdf8;stroke-width:1.8;stroke-opacity:.78;fill:none;stroke-dasharray:5 8;animation:flowFast .52s linear infinite}
  .branch-false{stroke:#e879f9;stroke-width:1.8;stroke-opacity:.78;fill:none;stroke-dasharray:5 8;animation:flowFast .58s linear infinite}
  .branch-base{stroke:#7c3aed;stroke-width:1.0;stroke-opacity:.36;fill:none}
  .boost-link{stroke:#facc15;stroke-width:2.2;stroke-opacity:.82;fill:none;stroke-dasharray:7 9;animation:flowFast .48s linear infinite}
  .agg-beam{stroke:#c084fc;stroke-width:1.3;stroke-opacity:.52;fill:none;stroke-dasharray:4 8;animation:flowFast .62s linear infinite}
  @keyframes flowFast{to{stroke-dashoffset:-26}}
</style>""")

    parts.append('<g clip-path="url(#xgbClip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#xgbBg)"/>')

    # 1. Cosmic Nebula Clouds
    parts.append('<g filter="url(#nebSoft)">')
    neb_ids = ["nebA", "nebB", "nebC"]
    for i in range(16):
        nx = rng.uniform(120, WIDTH - 120)
        ny = rng.uniform(120, HEIGHT - 120)
        rx = rng.uniform(170, 310)
        ry = rng.uniform(110, 200)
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
        sr = rng.choice([0.7, 0.9, 1.1, 1.4, 1.7])
        col = rng.choice(star_cols)
        dur = rng.uniform(1.8, 4.0)
        beg = -rng.uniform(0, 3.5)
        parts.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="{col}">'
            f'<animate attributeName="opacity" values=".2;.95;.2" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>'
        )
    for bx, by, br, bcol in [(145, 130, 14, "#e0f2fe"), (1135, 140, 15, "#fae8ff"), (155, 815, 13, "#f5d0fe"), (1125, 815, 14, "#bae6fd")]:
        inn = br * 0.16
        d = (
            f"M{bx} {by-br} L{bx+inn:.1f} {by-inn:.1f} L{bx+br} {by} L{bx+inn:.1f} {by+inn:.1f} "
            f"L{bx} {by+br} L{bx-inn:.1f} {by+inn:.1f} L{bx-br} {by} L{bx-inn:.1f} {by-inn:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{bcol}" filter="url(#glow)">'
            f'<animate attributeName="opacity" values=".4;1;.4" dur="2.6s" repeatCount="indefinite"/></path>'
        )
    parts.append("</g>")

    # 3. 3 Boosted 3D Decision Trees (Left, Center, Right)
    tree_specs = [
        {"idx": 0, "ox": -385.0, "oz": 45.0, "title": "TREE 1 · f₁(x)", "sub": "BASE LEARNER"},
        {"idx": 1, "ox": 0.0, "oz": -35.0, "title": "TREE 2 · +η·f₂(x)", "sub": "RESIDUAL r₁"},
        {"idx": 2, "ox": 385.0, "oz": 45.0, "title": "TREE 3 · +η·f₃(x)", "sub": "RESIDUAL r₂"},
    ]

    frame_angles = [
        (0.18 * math.sin(2 * math.pi * f / FRAMES), 0.12 + 0.04 * math.cos(2 * math.pi * f / FRAMES))
        for f in range(FRAMES)
    ]
    frame_angles.append(frame_angles[0])

    # Ensemble Prediction Core position (bottom center)
    ens_pos = (0.0, 320.0, 0.0)
    ens_x = [project(*ens_pos, yw, pt)[0] for yw, pt in frame_angles]
    ens_y = [project(*ens_pos, yw, pt)[1] for yw, pt in frame_angles]

    all_trees_proj: list[tuple[dict, list[dict], dict[int, list[float]], dict[int, list[float]], dict[int, list[float]]]] = []
    for spec in tree_specs:
        nodes = build_tree_nodes(spec["ox"], spec["oz"], spec["idx"])
        px_map, py_map, ps_map = {}, {}, {}
        for n in nodes:
            xs, ys, ss = [], [], []
            for yaw, pitch in frame_angles:
                px, py, sc = project(*n["pos"], yaw, pitch)
                xs.append(px)
                ys.append(py)
                ss.append(sc)
            px_map[n["local_id"]] = xs
            py_map[n["local_id"]] = ys
            ps_map[n["local_id"]] = ss
        all_trees_proj.append((spec, nodes, px_map, py_map, ps_map))

    # 4. Sequential Residual Boosting Streams (Tree 1 -> Tree 2 -> Tree 3)
    parts.append('<g filter="url(#glow)">')
    for t_i in range(2):
        _, _, px1, py1, _ = all_trees_proj[t_i]
        _, _, px2, py2, _ = all_trees_proj[t_i + 1]
        # Connect right-most mid node of tree i to root of tree i+1
        x1v, y1v = fmt_vals(px1[2]), fmt_vals(py1[2])
        x2v, y2v = fmt_vals(px2[0]), fmt_vals(py2[0])
        parts.append(
            f'<line x1="{px1[2][0]:.1f}" y1="{py1[2][0]:.1f}" x2="{px2[0][0]:.1f}" y2="{py2[0][0]:.1f}" class="boost-link">'
            f'<animate attributeName="x1" values="{x1v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y1" values="{y1v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="x2" values="{x2v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="{y2v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'</line>'
        )
        # Fast residual packet orb shooting between trees
        parts.append(
            f'<circle r="5.2" fill="#fde047">'
            f'<animate attributeName="cx" values="{px1[2][0]:.1f};{px2[0][0]:.1f}" dur="1.4s" begin="{-t_i * 0.6:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{py1[2][0]:.1f};{py2[0][0]:.1f}" dur="1.4s" begin="{-t_i * 0.6:.1f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    parts.append("</g>")

    # 5. Render All 3 Trees (42 branches + 45 nodes + aggregation beams to Ensemble Core)
    for spec, nodes, px_map, py_map, ps_map in all_trees_proj:
        # Tree Title Header Pill hovering above Root
        rx0, ry0 = px_map[0][0], py_map[0][0]
        r_vals = ";".join(f"{x:.1f},{y - 44:.1f}" for x, y in zip(px_map[0], py_map[0]))
        parts.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="{r_vals}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
            f'<rect x="-86" y="-20" width="172" height="34" rx="9" fill="#120729" fill-opacity=".88" stroke="#a855f7" stroke-width="1.1"/>'
            f'<text x="0" y="-4" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700" fill="#f5f3ff">{spec["title"]}</text>'
            f'<text x="0" y="9" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="9.5" fill="#c4b5fd">{spec["sub"]}</text>'
            f'</g>'
        )

        # Branches (parent -> left/right)
        edges = [(i, 2 * i + 1, True) for i in range(7)] + [(i, 2 * i + 2, False) for i in range(7)]
        parts.append("<g>")
        for u, v, is_true in edges:
            cls = "branch-true" if is_true else "branch-false"
            x1v, y1v = fmt_vals(px_map[u]), fmt_vals(py_map[u])
            x2v, y2v = fmt_vals(px_map[v]), fmt_vals(py_map[v])
            for style_cls in ("branch-base", cls):
                parts.append(
                    f'<line x1="{px_map[u][0]:.2f}" y1="{py_map[u][0]:.2f}" '
                    f'x2="{px_map[v][0]:.2f}" y2="{py_map[v][0]:.2f}" class="{style_cls}">'
                    f'<animate attributeName="x1" values="{x1v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y1" values="{y1v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="x2" values="{x2v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y2" values="{y2v}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                    f'</line>'
                )
        parts.append("</g>")

        # Aggregation beams from selected leaves -> Ensemble Core
        parts.append("<g>")
        for leaf_id in (7, 10, 12, 14):
            parts.append(
                f'<line x1="{px_map[leaf_id][0]:.1f}" y1="{py_map[leaf_id][0]:.1f}" '
                f'x2="{ens_x[0]:.1f}" y2="{ens_y[0]:.1f}" class="agg-beam">'
                f'<animate attributeName="x1" values="{fmt_vals(px_map[leaf_id])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y1" values="{fmt_vals(py_map[leaf_id])}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="x2" values="{fmt_vals(ens_x)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y2" values="{fmt_vals(ens_y)}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'</line>'
            )
        parts.append("</g>")

        # Fast Data-Sample Pulses zipping down this tree (2 per tree = 6 total!)
        tree_paths = [
            ([0, 1, 3, 7], "#38bdf8", 1.55, -spec["idx"] * 0.45),
            ([0, 2, 5, 12], "#f0abfc", 1.75, -spec["idx"] * 0.45 - 0.75),
        ]
        parts.append('<g filter="url(#glow)">')
        for p_ids, pcol, pdur, pbeg in tree_paths:
            t_vals = ";".join(f"{px_map[pid][0]:.1f},{py_map[pid][0]:.1f}" for pid in p_ids) + f";{ens_x[0]:.1f},{ens_y[0]:.1f}"
            parts.append(
                f'<g><animateTransform attributeName="transform" type="translate" values="{t_vals}" '
                f'dur="{pdur:.2f}s" begin="{pbeg:.2f}s" repeatCount="indefinite"/>'
                f'<circle cx="0" cy="0" r="5.2" fill="{pcol}"/></g>'
            )
        parts.append("</g>")

        # Nodes
        parts.append("<g>")
        for n in nodes:
            lid = n["local_id"]
            kind = n["kind"]
            if kind == "root":
                fill, stroke, base_r = "url(#nodeRoot)", "#fdf4ff", 12.5
            elif kind == "split":
                fill, stroke, base_r = "url(#nodeSplit)", "#e9d5ff", 9.0
            elif kind == "leaf_c":
                fill, stroke, base_r = "url(#nodeLeafCyan)", "#bae6fd", 7.8
            else:
                fill, stroke, base_r = "url(#nodeLeafPink)", "#fbcfe8", 7.8

            xv, yv = fmt_vals(px_map[lid]), fmt_vals(py_map[lid])
            rv = fmt_vals([base_r * s for s in ps_map[lid]])
            parts.append(
                f'<circle cx="{px_map[lid][0]:.2f}" cy="{py_map[lid][0]:.2f}" r="{base_r:.2f}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="1.2" filter="url(#glow)">'
                f'<animate attributeName="cx" values="{xv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cy" values="{yv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="r" values="{rv}" dur="{DURATION:.1f}s" repeatCount="indefinite"/></circle>'
            )
        parts.append("</g>")

    # 6. Ensemble Prediction Core (Bottom Center: Σ ŷ = f₁ + ηf₂ + ηf₃)
    ens_vals = ";".join(f"{x:.1f},{y:.1f}" for x, y in zip(ens_x, ens_y))
    parts.append(
        f'<g filter="url(#glow)">'
        f'<animateTransform attributeName="transform" type="translate" values="{ens_vals}" dur="{DURATION:.1f}s" repeatCount="indefinite"/>'
        f'<circle cx="0" cy="0" r="24" fill="none" stroke="#38bdf8" stroke-width="1.4">'
        f'<animate attributeName="r" values="20;56" dur="1.8s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values=".8;0" dur="1.8s" repeatCount="indefinite"/></circle>'
        f'<circle cx="0" cy="0" r="26" fill="url(#ensCore)" stroke="#ffffff" stroke-width="1.6"/>'
        f'<text x="0" y="6" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="16" font-weight="800" fill="#ffffff">Σ ŷ</text>'
        f'<rect x="-148" y="34" width="296" height="24" rx="7" fill="#0d0521" fill-opacity=".9" stroke="#c084fc" stroke-width="1.0"/>'
        f'<text x="0" y="50" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700" fill="#f5f3ff">ŷ = f₁(x) + η·f₂(x) + η·f₃(x) · LOSS ↓</text>'
        f'</g>'
    )

    # 7. HUD & Magical Animated Border
    parts.append("""<g class="mono" font-size="16" fill="#e9d5ff">
  <text x="72" y="44">COSMIC 3D XGBOOST ENSEMBLE • GRADIENT BOOSTING</text>
  <text x="1208" y="44" text-anchor="end" opacity=".92">3 BOOSTED TREES • 45 NODES • TANVI3001</text>
</g>
<g class="mono" font-size="15" fill="#e9d5ff">
  <text x="72" y="924" opacity=".92">RESIDUAL BOOSTING (GOLD) → ENSEMBLE SUMMATION (Σ ŷ)</text>
  <text x="1208" y="924" text-anchor="end" opacity=".92">CYAN = TRUE • MAGENTA = FALSE</text>
</g>""")
    parts.append(build_magical_border(WIDTH, HEIGHT, 24, corner_scale=1.18, compact=False, firefly_dur=12.0))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "assets" / "decision-tree-3d.svg"
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
