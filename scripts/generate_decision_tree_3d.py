"""Generate an intuitive, engineering-grade animated 3D XGBoost Pipeline SVG (no generic glow balls)."""

from __future__ import annotations

from pathlib import Path
import html

from generate_purple_theme import build_magical_border

WIDTH = 1280
HEIGHT = 860
LOOP_DUR = 6.0  # Snappy, intuitive 6s boosting cycle


def build_bevel_box(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    *,
    is_leaf: bool = False,
    active_times: tuple[float, float] | None = None,
    accent: str = "#a855f7",
) -> str:
    """Render a crisp 3D extruded isometric-style node box (split condition or leaf weight)."""
    depth = 6.0
    bg = "#160a30" if not is_leaf else "#1d0c3f"
    stroke = "#7c3aed" if not is_leaf else "#c084fc"
    text_col = "#f5f3ff" if not is_leaf else "#e9d5ff"
    rx = 7

    # 3D bottom-right extruded shadow slab
    slab = (
        f'<rect x="{x - w/2 + depth:.1f}" y="{y - h/2 + depth:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx}" fill="#070214" stroke="#3b0764" stroke-width="1"/>'
    )
    # Main crisp front face
    face = (
        f'<rect x="{x - w/2:.1f}" y="{y - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx}" fill="{bg}" stroke="{stroke}" stroke-width="1.4"/>'
    )

    # Active path highlight overlay (lights up crisply when sample passes through!)
    highlight = ""
    if active_times is not None:
        t0, t1 = active_times
        t_on = max(0.01, t0)
        t_peak = min(0.96, t0 + 0.04)
        t_off = min(0.98, t1)
        highlight = (
            f'<rect x="{x - w/2:.1f}" y="{y - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{rx}" fill="{accent}" fill-opacity="0" stroke="{accent}" stroke-width="2.4" opacity="0">'
            f'<animate attributeName="opacity" keyTimes="0;{t_on:.3f};{t_peak:.3f};{t_off:.3f};1" '
            f'values="0;0;1;0.85;0" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="fill-opacity" keyTimes="0;{t_on:.3f};{t_peak:.3f};{t_off:.3f};1" '
            f'values="0;0;.24;.16;0" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )

    txt = (
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" text-anchor="middle" '
        f'font-family="ui-monospace, Consolas, monospace" font-size="{11.5 if not is_leaf else 11}" '
        f'font-weight="700" fill="{text_col}">{html.escape(label)}</text>'
    )
    return f"<g>{slab}{face}{highlight}{txt}</g>"


def build_edge(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    tag: str = "",
    active_times: tuple[float, float] | None = None,
    accent: str = "#38bdf8",
) -> str:
    """Crisp orthogonal/curved decision branch with optional animated active-path trace."""
    mid_y = (y1 + y2) / 2.0
    d = f"M {x1:.1f} {y1:.1f} C {x1:.1f} {mid_y:.1f}, {x2:.1f} {mid_y:.1f}, {x2:.1f} {y2:.1f}"
    base = f'<path d="{d}" fill="none" stroke="#4c1d95" stroke-width="1.6" opacity=".75"/>'

    active_el = ""
    if active_times is not None:
        t0, t1 = active_times
        t_on = max(0.01, t0)
        t_peak = min(0.96, t0 + 0.04)
        t_off = min(0.98, t1)
        active_el = (
            f'<path d="{d}" fill="none" stroke="{accent}" stroke-width="2.8" opacity="0" '
            f'stroke-dasharray="8 6">'
            f'<animate attributeName="opacity" keyTimes="0;{t_on:.3f};{t_peak:.3f};{t_off:.3f};1" '
            f'values="0;0;1;0.9;0" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-28" dur="0.6s" repeatCount="indefinite"/>'
            f'</path>'
        )

    tag_el = ""
    if tag:
        tx = x1 * 0.42 + x2 * 0.58
        ty = y1 * 0.45 + y2 * 0.55 - 4
        tag_el = (
            f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" '
            f'font-family="ui-monospace, Consolas, monospace" font-size="9.5" font-weight="700" '
            f'fill="{"#7dd3fc" if tag == "YES" else "#f0abfc"}" opacity=".82">{tag}</text>'
        )
    return f"<g>{base}{active_el}{tag_el}</g>"


def build_tree_panel(
    cx: float,
    title: str,
    subtitle: str,
    splits: list[str],
    leaves: list[str],
    active_path: tuple[int, int],  # (mid_idx 0|1, leaf_idx 0..3)
    t_start: float,
    accent: str,
    leaf_weight_str: str,
) -> str:
    """Build one clean 3D-framed Decision Tree card (3 levels: 1 -> 2 -> 4 leaves) with active path."""
    pw, ph = 356.0, 445.0
    px, py = cx - pw / 2.0, 118.0
    t_end = 0.92

    # Node coordinates inside the panel
    r0 = (cx, py + 96)
    l1 = [(cx - 88, py + 216), (cx + 88, py + 216)]
    l2 = [
        (cx - 132, py + 344),
        (cx - 44, py + 344),
        (cx + 44, py + 344),
        (cx + 132, py + 344),
    ]

    mid_act, leaf_act = active_path
    t_mid = t_start + 0.08
    t_leaf = t_start + 0.16

    elems: list[str] = [
        # 3D extruded card shadow
        f'<rect x="{px + 8:.1f}" y="{py + 8:.1f}" width="{pw}" height="{ph}" rx="16" fill="#060212" stroke="#3b0764" stroke-width="1"/>',
        # Main tree glass stage
        f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw}" height="{ph}" rx="16" fill="#0e0622" fill-opacity=".92" stroke="#6d28d9" stroke-width="1.4"/>',
        # Header strip
        f'<rect x="{px + 12:.1f}" y="{py + 12:.1f}" width="{pw - 24:.1f}" height="38" rx="9" fill="#180a36" stroke="#7c3aed" stroke-opacity=".5"/>',
        f'<text x="{px + 26:.1f}" y="{py + 35:.1f}" font-family="ui-monospace, Consolas, monospace" font-size="13" font-weight="800" fill="#f5f3ff">{title}</text>',
        f'<text x="{px + pw - 26:.1f}" y="{py + 35:.1f}" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="11" fill="{accent}">{subtitle}</text>',
    ]

    # Branches Level 0 -> Level 1
    for i in range(2):
        act = (t_start + 0.03, t_end) if i == mid_act else None
        elems.append(
            build_edge(
                r0[0], r0[1] + 17, l1[i][0], l1[i][1] - 17,
                tag="YES" if i == 0 else "NO",
                active_times=act,
                accent=accent,
            )
        )

    # Branches Level 1 -> Level 2
    for i in range(2):
        for j in range(2):
            leaf_i = i * 2 + j
            act = (t_mid + 0.03, t_end) if (i == mid_act and leaf_i == leaf_act) else None
            elems.append(
                build_edge(
                    l1[i][0], l1[i][1] + 17, l2[leaf_i][0], l2[leaf_i][1] - 16,
                    tag="YES" if j == 0 else "NO",
                    active_times=act,
                    accent=accent,
                )
            )

    # Root Split Box
    elems.append(build_bevel_box(r0[0], r0[1], 124, 34, splits[0], active_times=(t_start, t_end), accent=accent))
    # Level 1 Split Boxes
    for i in range(2):
        act = (t_mid, t_end) if i == mid_act else None
        elems.append(build_bevel_box(l1[i][0], l1[i][1], 116, 34, splits[1 + i], active_times=act, accent=accent))
    # Level 2 Leaf Weight Boxes
    for i in range(4):
        act = (t_leaf, t_end) if i == leaf_act else None
        elems.append(build_bevel_box(l2[i][0], l2[i][1], 74, 32, leaves[i], is_leaf=True, active_times=act, accent=accent))

    # Output Weight Footer inside panel
    elems.append(
        f'<rect x="{px + 20:.1f}" y="{py + ph - 46:.1f}" width="{pw - 40:.1f}" height="30" rx="7" fill="#14082d" stroke="#5b21b6" stroke-width="1"/>'
        f'<text x="{cx:.1f}" y="{py + ph - 27:.1f}" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="11.5" font-weight="700" fill="{accent}">{leaf_weight_str}</text>'
    )
    return "\n".join(elems)


def build_svg() -> str:
    parts: list[str] = []
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="xgb-title xgb-desc">'
    )
    parts.append('<title id="xgb-title">XGBoost 3D Gradient Boosting Pipeline — TanVi3001</title>')
    parts.append(
        '<desc id="xgb-desc">Intuitive animated 3D XGBoost ensemble showing 3 sequential decision trees, '
        'active split path routing, residual error reduction, and additive final prediction.</desc>'
    )
    parts.append("""<defs>
  <radialGradient id="xgbBg" cx="50%" cy="42%" r="85%">
    <stop offset="0" stop-color="#170b36"/>
    <stop offset=".52" stop-color="#09051a"/>
    <stop offset="1" stop-color="#04020c"/>
  </radialGradient>
  <linearGradient id="lossGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#e879f9"/>
    <stop offset="50%" stop-color="#a855f7"/>
    <stop offset="100%" stop-color="#38bdf8"/>
  </linearGradient>
  <pattern id="bgGrid" width="36" height="36" patternUnits="userSpaceOnUse">
    <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#261347" stroke-width="0.7" opacity=".45"/>
  </pattern>
  <clipPath id="xgbClip"><rect width="1280" height="860" rx="24"/></clipPath>
</defs>""")

    parts.append('<g clip-path="url(#xgbClip)">')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#xgbBg)"/>')
    parts.append(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bgGrid)"/>')

    # Top HUD
    parts.append("""<g font-family="ui-monospace, Consolas, monospace" letter-spacing="1.2">
  <text x="68" y="44" font-size="16" font-weight="700" fill="#f5f3ff">XGBOOST · SEQUENTIAL GRADIENT BOOSTING</text>
  <text x="1212" y="44" text-anchor="end" font-size="14" fill="#c4b5fd" opacity=".92">3 BOOSTED TREES • LIVE PATH ROUTING • TANVI3001</text>
  <text x="68" y="88" font-size="12.5" fill="#b9abc9">INPUT SAMPLE x = [f₁: 0.31, f₂: 1.45, f₃: 0.82]  →  ROUTING THROUGH 3 SEQUENTIAL TREES</text>
</g>""")

    # 3 Sequential Decision Trees (Left -> Center -> Right)
    parts.append(
        build_tree_panel(
            cx=240.0,
            title="TREE 1 · f₁(x)",
            subtitle="BASE LEARNER",
            splits=["f₁ < 0.50", "f₂ < 1.80", "f₃ < 0.60"],
            leaves=["+0.42", "+0.18", "-0.25", "-0.40"],
            active_path=(0, 0),
            t_start=0.05,
            accent="#38bdf8",
            leaf_weight_str="ACTIVE LEAF: w₁ = +0.42  →  r₁ = 0.30",
        )
    )
    parts.append(
        build_tree_panel(
            cx=640.0,
            title="TREE 2 · η·f₂(x)",
            subtitle="FIT RESIDUAL r₁",
            splits=["f₃ < 0.70", "f₁ < 0.20", "f₂ < 2.10"],
            leaves=["-0.12", "+0.08", "+0.21", "-0.09"],
            active_path=(1, 2),
            t_start=0.30,
            accent="#c084fc",
            leaf_weight_str="ACTIVE LEAF: η·w₂ = +0.21  →  r₂ = 0.09",
        )
    )
    parts.append(
        build_tree_panel(
            cx=1040.0,
            title="TREE 3 · η·f₃(x)",
            subtitle="FIT RESIDUAL r₂",
            splits=["f₂ < 1.60", "f₃ < 0.90", "f₁ < 0.40"],
            leaves=["+0.09", "+0.02", "-0.04", "+0.05"],
            active_path=(0, 0),
            t_start=0.55,
            accent="#f0abfc",
            leaf_weight_str="ACTIVE LEAF: η·w₃ = +0.09  →  r₃ ≈ 0.00",
        )
    )

    # Residual Arrows connecting Tree 1 -> Tree 2 -> Tree 3
    for ax, r_lbl, t_arr in [(420, "r₁", 0.25), (820, "r₂", 0.50)]:
        parts.append(f"""
  <g>
    <line x1="{ax}" y1="340" x2="{ax + 40}" y2="340" stroke="#facc15" stroke-width="2.4" stroke-dasharray="5 4">
      <animate attributeName="stroke-dashoffset" from="0" to="-18" dur="0.5s" repeatCount="indefinite"/>
    </line>
    <polygon points="{ax + 42},340 {ax + 33},334 {ax + 33},346" fill="#facc15"/>
    <rect x="{ax + 6}" y="308" width="28" height="20" rx="5" fill="#180a36" stroke="#facc15" stroke-width="1"/>
    <text x="{ax + 20}" y="322" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="11" font-weight="700" fill="#fde047">{r_lbl}</text>
  </g>""")

    # Bottom Additive Ensemble & Live Residual Reduction Panel
    parts.append(f"""
  <g>
    <!-- 3D Extruded Bottom Panel -->
    <rect x="70" y="608" width="1152" height="192" rx="16" fill="#060212" stroke="#3b0764" stroke-width="1"/>
    <rect x="62" y="600" width="1152" height="192" rx="16" fill="#0e0622" fill-opacity=".94" stroke="#8b5cf6" stroke-width="1.5"/>

    <!-- Converging Connectors from 3 Trees to Ensemble Formula -->
    <path d="M 240 563 L 240 600" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5 5">
      <animate attributeName="stroke-dashoffset" from="0" to="-20" dur="0.55s" repeatCount="indefinite"/>
    </path>
    <path d="M 640 563 L 640 600" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5">
      <animate attributeName="stroke-dashoffset" from="0" to="-20" dur="0.55s" repeatCount="indefinite"/>
    </path>
    <path d="M 1040 563 L 1040 600" stroke="#f0abfc" stroke-width="2" stroke-dasharray="5 5">
      <animate attributeName="stroke-dashoffset" from="0" to="-20" dur="0.55s" repeatCount="indefinite"/>
    </path>

    <!-- Left: Additive Prediction Equation -->
    <text x="96" y="640" font-family="ui-monospace, Consolas, monospace" font-size="13" font-weight="700" fill="#c4b5fd" letter-spacing="1.2">ADDITIVE ENSEMBLE OUTPUT (LIVE SUMMATION)</text>
    <text x="96" y="686" font-family="ui-monospace, Consolas, monospace" font-size="24" font-weight="800" fill="#ffffff">
      ŷ = <tspan fill="#38bdf8">0.42</tspan> + <tspan fill="#c084fc">0.21</tspan> + <tspan fill="#f0abfc">0.09</tspan> = <tspan fill="#fde047">0.72</tspan>
    </text>
    <text x="96" y="720" font-family="ui-monospace, Consolas, monospace" font-size="12.5" fill="#b9abc9">Objective:  L(φ) = Σ l(yᵢ, ŷᵢ) + Σ Ω(fₖ)   ·   Regularized 2nd-Order Gradient Boosting</text>

    <!-- Right: Live Animated Residual Error Shrink Bar -->
    <text x="770" y="640" font-family="ui-monospace, Consolas, monospace" font-size="13" font-weight="700" fill="#f0abfc" letter-spacing="1.1">RESIDUAL ERROR REDUCTION (r₁ → r₂ → r₃)</text>
    <rect x="770" y="658" width="404" height="22" rx="11" fill="#1b0c3b" stroke="#5b21b6" stroke-width="1"/>
    <rect x="770" y="658" width="404" height="22" rx="11" fill="url(#lossGrad)">
      <animate attributeName="width" keyTimes="0;0.24;0.50;0.76;0.94;1" values="380;190;76;18;18;380" dur="{LOOP_DUR:.1f}s" repeatCount="indefinite"/>
    </rect>
    <text x="770" y="704" font-family="ui-monospace, Consolas, monospace" font-size="11.5" fill="#b9abc9">Tree 1: 0.30 err   →   Tree 2: 0.09 err   →   Tree 3: ~0.00 err</text>
    <text x="770" y="732" font-family="ui-monospace, Consolas, monospace" font-size="12" font-weight="700" fill="#38bdf8">CONVERGENCE: 97.8% ACCURACY · DEPTH = 3</text>

    <!-- Bottom Caption inside Panel -->
    <line x1="96" y1="752" x2="1174" y2="752" stroke="#3b0764" stroke-width="1"/>
    <text x="96" y="776" font-family="ui-monospace, Consolas, monospace" font-size="11.5" fill="#c4b5fd" opacity=".88">YES / NO SPLIT ROUTING • EXTRUDED 3D DECISION CARDS • LIVE RESIDUAL CORRECTION</text>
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
