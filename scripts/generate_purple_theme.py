"""Generate animated cohesive purple cosmic SVG cards, dividers, and section headers."""

from __future__ import annotations

from pathlib import Path

# Type scale for 1200-unit cards and the two 580-unit dashboard panels.
TITLE, BODY, CAPTION = 30, 22, 16
MOBILE_BODY, MOBILE_CAPTION = 24, 20

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def write_svg(name: str, content: str) -> None:
    path = ASSETS_DIR / name
    path.write_text(content, encoding="utf-8")
    print(f"Generated {path.name} ({path.stat().st_size:,} bytes)")


def rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Return an SVG path string for a rounded rectangle (for animateMotion)."""
    return (
        f"M {x + r:.1f} {y:.1f} "
        f"L {x + w - r:.1f} {y:.1f} "
        f"A {r:.1f} {r:.1f} 0 0 1 {x + w:.1f} {y + r:.1f} "
        f"L {x + w:.1f} {y + h - r:.1f} "
        f"A {r:.1f} {r:.1f} 0 0 1 {x + w - r:.1f} {y + h:.1f} "
        f"L {x + r:.1f} {y + h:.1f} "
        f"A {r:.1f} {r:.1f} 0 0 1 {x:.1f} {y + h - r:.1f} "
        f"L {x:.1f} {y + r:.1f} "
        f"A {r:.1f} {r:.1f} 0 0 1 {x + r:.1f} {y:.1f} Z"
    )


def _corner_ornament(cx: float, cy: float, sx: int, sy: int, scale: float, compact: bool) -> str:
    """Build neural dendrites, cosmic crystals, and sci-fi clamps at one corner."""
    s = scale
    # Local coordinate space starts at corner (0, 0) and grows inward by (sx, sy)
    dendrite_d1 = (
        f"M 4 36 C 18 28, 32 18, 56 14 C 76 11, 92 18, 114 9"
        if not compact
        else f"M 4 22 C 16 14, 34 10, 62 7"
    )
    dendrite_d2 = (
        f"M 36 4 C 28 20, 18 38, 13 66 C 9 86, 17 102, 8 124"
        if not compact
        else f"M 24 3 C 18 12, 12 20, 8 34"
    )
    dendrite_d3 = (
        f"M 22 22 C 38 26, 54 32, 72 28"
        if not compact
        else ""
    )

    crystals = f"""
      <!-- Cosmic Crystals -->
      <polygon points="3,18 11,4 19,14 9,25" fill="#a855f7" fill-opacity=".68" stroke="#f5d0fe" stroke-width=".7">
        <animate attributeName="fill-opacity" values=".45;.88;.45" dur="3.4s" repeatCount="indefinite"/>
      </polygon>
      <polygon points="14,6 24,2 22,15 12,13" fill="#e879f9" fill-opacity=".62" stroke="#fae8ff" stroke-width=".6">
        <animate attributeName="fill-opacity" values=".4;.85;.4" dur="2.9s" begin="-0.8s" repeatCount="indefinite"/>
      </polygon>
      <polygon points="4,28 13,22 15,34 6,36" fill="#7c3aed" fill-opacity=".70" stroke="#d8b4fe" stroke-width=".6">
        <animate attributeName="fill-opacity" values=".45;.85;.45" dur="3.8s" begin="-1.4s" repeatCount="indefinite"/>
      </polygon>"""

    clamp = f"""
      <!-- Sci-Fi Observatory Clamp -->
      <path d="M 6 38 L 6 6 L 38 6" fill="none" stroke="#e9d5ff" stroke-width="1.8" stroke-linecap="round" opacity=".85"/>
      <path d="M 13 28 L 13 13 L 28 13" fill="none" stroke="#c084fc" stroke-width="1.1" opacity=".70"/>
      <circle cx="6" cy="6" r="2.6" fill="#f5d0fe">
        <animate attributeName="opacity" values=".45;1;.45" dur="2.2s" repeatCount="indefinite"/>
      </circle>"""

    synapses = (
        """
      <circle cx="56" cy="14" r="2.6" fill="#f5d0fe"><animate attributeName="r" values="2;3.4;2" dur="2.4s" repeatCount="indefinite"/></circle>
      <circle cx="114" cy="9" r="2.2" fill="#c4b5fd"><animate attributeName="r" values="1.8;3.0;1.8" dur="2.8s" begin="-0.7s" repeatCount="indefinite"/></circle>
      <circle cx="13" cy="66" r="2.5" fill="#e879f9"><animate attributeName="r" values="1.9;3.3;1.9" dur="2.6s" begin="-1.1s" repeatCount="indefinite"/></circle>
      <circle cx="8" cy="124" r="2.1" fill="#c4b5fd"><animate attributeName="r" values="1.7;2.9;1.7" dur="3.0s" begin="-1.6s" repeatCount="indefinite"/></circle>
      <circle cx="72" cy="28" r="2.0" fill="#f0abfc"><animate attributeName="opacity" values=".35;1;.35" dur="2.1s" repeatCount="indefinite"/></circle>"""
        if not compact
        else """
      <circle cx="62" cy="7" r="2.2" fill="#f5d0fe"><animate attributeName="r" values="1.6;2.8;1.6" dur="2.4s" repeatCount="indefinite"/></circle>
      <circle cx="8" cy="34" r="2.0" fill="#e879f9"><animate attributeName="opacity" values=".4;1;.4" dur="2.2s" repeatCount="indefinite"/></circle>"""
    )

    d3_el = (
        f'<path d="{dendrite_d3}" fill="none" stroke="#e879f9" stroke-width="1.1" stroke-dasharray="3 6" opacity=".75"/>'
        if dendrite_d3
        else ""
    )

    return f"""
    <g transform="translate({cx:.1f} {cy:.1f}) scale({sx * s:.3f} {sy * s:.3f})">
      <path d="{dendrite_d1}" fill="none" stroke="#c084fc" stroke-width="1.4" stroke-linecap="round" opacity=".82"/>
      <path d="{dendrite_d2}" fill="none" stroke="#a855f7" stroke-width="1.4" stroke-linecap="round" opacity=".82"/>
      {d3_el}
      {synapses}
      {crystals}
      {clamp}
    </g>"""


def build_magical_border(
    width: float,
    height: float,
    rx: float,
    *,
    corner_scale: float = 1.0,
    compact: bool = False,
    firefly_dur: float = 14.0,
) -> str:
    """Build an animated purple border with clamps, dendrites, crystals, and orbiting fireflies."""
    pad = 1.5
    bw = width - 2 * pad
    bh = height - 2 * pad
    orbit_path = rounded_rect_path(pad, pad, bw, bh, rx)
    perim = 2 * (bw + bh)
    dash_len = max(90, int(perim * 0.06))
    gap_len = int(perim)

    corners = "".join([
        _corner_ornament(pad, pad, 1, 1, corner_scale, compact),
        _corner_ornament(width - pad, pad, -1, 1, corner_scale, compact),
        _corner_ornament(pad, height - pad, 1, -1, corner_scale, compact),
        _corner_ornament(width - pad, height - pad, -1, -1, corner_scale, compact),
    ])

    # Top & bottom center sci-fi notches
    mid_x = width / 2.0
    notches = f"""
    <g opacity=".85">
      <path d="M {mid_x - 36:.1f} {pad} L {mid_x - 24:.1f} {pad + 7:.1f} L {mid_x + 24:.1f} {pad + 7:.1f} L {mid_x + 36:.1f} {pad}" fill="#14092b" stroke="#c084fc" stroke-width="1.2"/>
      <circle cx="{mid_x:.1f}" cy="{pad + 3.5:.1f}" r="2.2" fill="#f5d0fe"><animate attributeName="opacity" values=".4;1;.4" dur="2s" repeatCount="indefinite"/></circle>
      <path d="M {mid_x - 36:.1f} {height - pad:.1f} L {mid_x - 24:.1f} {height - pad - 7:.1f} L {mid_x + 24:.1f} {height - pad - 7:.1f} L {mid_x + 36:.1f} {height - pad:.1f}" fill="#14092b" stroke="#c084fc" stroke-width="1.2"/>
      <circle cx="{mid_x:.1f}" cy="{height - pad - 3.5:.1f}" r="2.2" fill="#f5d0fe"><animate attributeName="opacity" values=".4;1;.4" dur="2s" begin="-1s" repeatCount="indefinite"/></circle>
    </g>"""

    # Orbiting cosmic fireflies along the border perimeter
    fireflies = f"""
    <g>
      <circle r="3.4" fill="#fdf4ff" filter="url(#borderGlow)">
        <animateMotion dur="{firefly_dur:.1f}s" repeatCount="indefinite" path="{orbit_path}"/>
      </circle>
      <circle r="2.6" fill="#e879f9" filter="url(#borderGlow)">
        <animateMotion dur="{firefly_dur:.1f}s" begin="-{firefly_dur / 2:.1f}s" repeatCount="indefinite" path="{orbit_path}"/>
      </circle>
    </g>"""

    return f"""
  <defs>
    <filter id="borderGlow" x="-150%" y="-150%" width="400%" height="400%">
      <feGaussianBlur stdDeviation="2.6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect x="{pad}" y="{pad}" width="{bw}" height="{bh}" rx="{rx}" fill="none" stroke="#8b5cf6" stroke-width="1.8" stroke-opacity=".75"/>
  <rect x="{pad}" y="{pad}" width="{bw}" height="{bh}" rx="{rx}" fill="none" stroke="#f5d0fe" stroke-width="2.2" stroke-dasharray="{dash_len} {gap_len}" opacity=".92">
    <animate attributeName="stroke-dashoffset" from="0" to="-{dash_len + gap_len}" dur="{firefly_dur:.1f}s" repeatCount="indefinite"/>
  </rect>
  {corners}
  {notches}
  {fireflies}"""


def build_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="32" viewBox="0 0 1200 32" role="img" aria-label="Animated purple cosmic divider">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0"/>
      <stop offset="20%" stop-color="#7c3aed" stop-opacity=".70"/>
      <stop offset="50%" stop-color="#e879f9" stop-opacity="1"/>
      <stop offset="80%" stop-color="#7c3aed" stop-opacity=".70"/>
      <stop offset="100%" stop-color="#8b5cf6" stop-opacity="0"/>
    </linearGradient>
    <filter id="divGlow" x="-20%" y="-200%" width="140%" height="500%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <line x1="20" y1="16" x2="1180" y2="16" stroke="url(#divGrad)" stroke-width="1.8" filter="url(#divGlow)"/>
  <circle cx="600" cy="16" r="2.8" fill="#f5d0fe" filter="url(#divGlow)">
    <animate attributeName="cx" values="600;1160" dur="3.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0" dur="3.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="600" cy="16" r="2.8" fill="#f5d0fe" filter="url(#divGlow)">
    <animate attributeName="cx" values="600;40" dur="3.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0" dur="3.4s" repeatCount="indefinite"/>
  </circle>
  <g transform="translate(600 16)">
    <path d="M0 -11 L2.2 -2.2 L11 0 L2.2 2.2 L0 11 L-2.2 2.2 L-11 0 L-2.2 -2.2 Z" fill="#f5d0fe" filter="url(#divGlow)">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="10s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>"""


def build_section_header(title: str, subtitle: str, *, mobile: bool = False) -> str:
    width, height = (730, 102) if mobile else (1200, 58)
    border = build_magical_border(width, height, 14, corner_scale=0.65, compact=True, firefly_dur=10.0)
    border = "\n".join(line.rstrip() for line in border.strip().splitlines())
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="hdrBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#15092e"/>
      <stop offset="50%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#15092e"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="{width-4}" height="{height-4}" rx="14" fill="url(#hdrBg)"/>
  <circle cx="52" cy="{34 if mobile else 29}" r="3.2" fill="#e879f9">
    <animate attributeName="r" values="2.6;4.2;2.6" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="68" y="{45 if mobile else 40}" font-family="Segoe UI, Arial, sans-serif" font-size="{TITLE}" font-weight="800" fill="#f5f3ff" letter-spacing="1.2">{title}</text>
  <text x="{68 if mobile else 1142}" y="{77 if mobile else 35}" text-anchor="{"start" if mobile else "end"}" font-family="ui-monospace, Consolas, monospace" font-size="{MOBILE_CAPTION if mobile else CAPTION}" fill="#c4b5fd" opacity=".92" letter-spacing="1.1">{subtitle}</text>
  {border}
</svg>"""


def build_3d_ml_emblem(cx: float = 1020.0, cy: float = 166.0) -> str:
    """Build a NeurIPS-inspired 3D Loss Landscape + Floating 3D Transformer Attention Tensor Cube in cosmic purple."""
    import math

    # 1. 3D Non-Convex Loss Landscape Surface (10x10 isometric wireframe + facets)
    ux, uy = 11.5, -4.4
    vx, vy = 11.5, 4.4
    ox, oy = cx - 103.0, cy + 44.0

    def loss_z(i: int, j: int) -> float:
        # Normalized [-1, 1] with central basin + non-convex ripples
        x = (i - 4.5) / 4.5
        y = (j - 4.5) / 4.5
        basin = 24.0 * (x * x + y * y)
        ripple = 8.5 * math.sin(x * 3.1) * math.cos(y * 3.1)
        return basin + ripple - 16.0

    def proj(i: float, j: float, z: float) -> tuple[float, float]:
        return ox + i * ux + j * vx, oy + i * uy + j * vy - z

    mesh_lines: list[str] = []
    # Draw wireframe rows & cols back-to-front
    for i in range(10):
        pts = [f"{proj(i, j, loss_z(i, j))[0]:.1f},{proj(i, j, loss_z(i, j))[1]:.1f}" for j in range(10)]
        col = "#a855f7" if i % 2 == 0 else "#7c3aed"
        mesh_lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1.0" stroke-opacity=".68"/>')
    for j in range(10):
        pts = [f"{proj(i, j, loss_z(i, j))[0]:.1f},{proj(i, j, loss_z(i, j))[1]:.1f}" for i in range(10)]
        col = "#e879f9" if j % 2 == 0 else "#8b5cf6"
        mesh_lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1.0" stroke-opacity=".62"/>')

    # Optimizer (Adam) trajectory descending into the global minimum (4.5, 4.5)
    traj_coords = [
        (0.5, 1.0), (1.4, 2.2), (2.3, 1.8), (3.1, 3.0), (3.8, 3.6), (4.3, 4.2), (4.5, 4.5)
    ]
    traj_pts = [proj(ti, tj, loss_z(ti, tj) + 3.0) for ti, tj in traj_coords]
    traj_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in traj_pts)
    cx_vals = ";".join(f"{px:.1f}" for px, _ in traj_pts)
    cy_vals = ";".join(f"{py:.1f}" for _, py in traj_pts)
    min_x, min_y = traj_pts[-1]

    # 2. Floating 3D Transformer Attention Tensor Cube (hovering above the basin)
    def cube_pt(dx: float, dy: float, dz: float) -> tuple[float, float]:
        # Isometric cube centered at (cx, cy - 52)
        return cx + (dx - dy) * 0.88, (cy - 52.0) + (dx + dy) * 0.42 - dz

    s = 40.0
    h = 46.0
    # Top & Bottom corners
    t_n = cube_pt(-s, -s, h * 0.5)
    t_e = cube_pt(s, -s, h * 0.5)
    t_s = cube_pt(s, s, h * 0.5)
    t_w = cube_pt(-s, s, h * 0.5)
    b_n = cube_pt(-s, -s, -h * 0.5)
    b_e = cube_pt(s, -s, -h * 0.5)
    b_s = cube_pt(s, s, -h * 0.5)
    b_w = cube_pt(-s, s, -h * 0.5)

    def pstr(pts: list[tuple[float, float]]) -> str:
        return " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)

    # 3 internal attention heatmap slices
    slices_svg: list[str] = []
    slice_cols = [("#7c3aed", "#c4b5fd"), ("#a855f7", "#f0abfc"), ("#38bdf8", "#bae6fd")]
    for idx, z_off in enumerate([-12.0, 0.0, 12.0]):
        sn = cube_pt(-s * 0.82, -s * 0.82, z_off)
        se = cube_pt(s * 0.82, -s * 0.82, z_off)
        ss = cube_pt(s * 0.82, s * 0.82, z_off)
        sw = cube_pt(-s * 0.82, s * 0.82, z_off)
        fcol, scol = slice_cols[idx]
        slices_svg.append(
            f'<polygon points="{pstr([sn, se, ss, sw])}" fill="{fcol}" fill-opacity=".34" '
            f'stroke="{scol}" stroke-width="1.0" stroke-opacity=".85">'
            f'<animate attributeName="fill-opacity" values=".22;.52;.22" dur="2.8s" begin="{-idx * 0.8:.1f}s" repeatCount="indefinite"/>'
            f'</polygon>'
        )

    # A diagonal scan briefly reveals the TV monogram on the top plane.
    monogram = (
        "11111010001",
        "00100010001",
        "00100010001",
        "00100001010",
        "00100001010",
        "00100000100",
        "00100000100",
    )
    weights = []
    for i, row in enumerate(monogram):
        for j, bit in enumerate(row):
            x, y = (j - 5) * 6.45, (i - 3) * 4.1
            color = "#a4fbff" if j < 5 else "#ffc1fc"
            peak = "1" if bit == "1" else ".08"
            delay = .04 * (i + j)
            weights.append(
                f'<rect x="{cx+x-2.7:.1f}" y="{cy-75+y-1.65:.1f}" width="5.4" height="3.3" '
                f'rx="1" fill="{color}" opacity="{peak}">'
                f'<animate attributeName="opacity" values=".12;.65;{peak};{peak};.12;.12" '
                f'keyTimes="0;.06;.12;.39;.5;1" dur="4s" begin="{delay:.2f}s" repeatCount="indefinite"/></rect>'
            )
    # Keep a visible isometric heat map between scans.
    heatmap = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            corners = [cube_pt(i * 9 + a, j * 9 + b, 12)
                       for a, b in [(-3,-3),(3,-3),(3,3),(-3,3)]]
            strength = .82 if i == j or (i + 2*j) % 5 == 0 else .32
            heatmap.append(f'<polygon points="{pstr(corners)}" fill="#a5faff" opacity="{strength}"/>')
    ripples = []
    for delay, color in [(2.8, "#78efff"), (3.02, "#f391ff")]:
        ripples.append(
            f'<ellipse cx="{min_x}" cy="{min_y}" rx="3" ry="1" fill="none" stroke="{color}" opacity="0">'
            f'<animate attributeName="rx" values="3;76;76" begin="{delay}s" dur="4s" keyTimes="0;.34;1" repeatCount="indefinite"/>'
            f'<animate attributeName="ry" values="1;24;24" keyTimes="0;.34;1" begin="{delay}s" dur="4s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.05;.34;1" begin="{delay}s" dur="4s" repeatCount="indefinite"/></ellipse>'
        )
    return f"""
  <g>
    <g transform="translate({cx:.1f} {cy - 10:.1f}) rotate(-16)">
      <ellipse rx="122" ry="43" fill="none" stroke="#b28dff" stroke-width=".75" stroke-dasharray="3 6" opacity=".62"/>
      <circle r="2.6" fill="#b5f7ff" filter="url(#emblemGlow)">
        <animateMotion path="M122 0 A122 43 0 1 1 -122 0 A122 43 0 1 1 122 0" dur="12s" repeatCount="indefinite"/>
      </circle>
    </g>
    <path d="M{cx} 158 V{min_y}" stroke="#e7cdff" stroke-width="1" stroke-dasharray="2 4" opacity=".68"/>
    <circle cx="{cx}" cy="163" opacity="0" r="3" fill="white" filter="url(#emblemGlow)">
      <animate attributeName="cy" values="104;{min_y};{min_y}" keyTimes="0;.22;1" begin="1.92s" dur="4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.03;.2;.23;1" begin="1.92s" dur="4s" repeatCount="indefinite"/>
    </circle>

    <!-- 3D Loss Landscape Mesh -->
    <g filter="url(#emblemGlow)">
      {"".join(mesh_lines)}
      {"".join(ripples)}
      <circle cx="{min_x:.1f}" cy="{min_y:.1f}" r="5.5" fill="#f0abfc" opacity=".45">
        <animate attributeName="r" values="4;11;4" dur="2.4s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values=".65;0;.65" dur="2.4s" repeatCount="indefinite"/>
      </circle>
      <circle cx="{min_x:.1f}" cy="{min_y:.1f}" r="3.0" fill="#ffffff"/>
      <!-- Adam/SGD Optimizer Trajectory -->
      <polyline points="{traj_str}" fill="none" stroke="#38bdf8" stroke-width="1.8" stroke-dasharray="3 4" opacity=".88"/>
      <circle r="4.0" fill="#38bdf8" stroke="#ffffff" stroke-width="1">
        <animate attributeName="cx" values="{cx_vals}" dur="4.2s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{cy_vals}" dur="4.2s" repeatCount="indefinite"/>
      </circle>
    </g>

    <!-- Floating 3D Transformer Attention Tensor Cube -->
    <g filter="url(#emblemGlow)">
      <animateTransform attributeName="transform" type="translate" values="0,0; 0,-7; 0,0" dur="4.5s" repeatCount="indefinite"/>
      <!-- Back wireframe edges -->
      <line x1="{b_n[0]:.1f}" y1="{b_n[1]:.1f}" x2="{b_e[0]:.1f}" y2="{b_e[1]:.1f}" stroke="#7c3aed" stroke-width="1" stroke-dasharray="2 3" opacity=".6"/>
      <line x1="{b_n[0]:.1f}" y1="{b_n[1]:.1f}" x2="{b_w[0]:.1f}" y2="{b_w[1]:.1f}" stroke="#7c3aed" stroke-width="1" stroke-dasharray="2 3" opacity=".6"/>
      <line x1="{t_n[0]:.1f}" y1="{t_n[1]:.1f}" x2="{b_n[0]:.1f}" y2="{b_n[1]:.1f}" stroke="#7c3aed" stroke-width="1" stroke-dasharray="2 3" opacity=".6"/>
      <!-- Internal Multi-Head Attention Slices -->
      {"".join(slices_svg)}
      <g>
        <animate attributeName="opacity" values="1;.08;.08;1;1" keyTimes="0;.18;.47;.68;1" dur="4s" repeatCount="indefinite"/>
        {"".join(heatmap)}
      </g>
      <!-- Front Cube Faces (Translucent Glass) -->
      <polygon points="{pstr([t_n, t_e, t_s, t_w])}" fill="#a855f7" fill-opacity=".14" stroke="#e9d5ff" stroke-width="1.3"/>
      <polygon points="{pstr([t_w, t_s, b_s, b_w])}" fill="#7c3aed" fill-opacity=".16" stroke="#c084fc" stroke-width="1.2"/>
      <polygon points="{pstr([t_s, t_e, b_e, b_s])}" fill="#6d28d9" fill-opacity=".20" stroke="#f0abfc" stroke-width="1.2"/>
      {"".join(weights)}
      <!-- Glowing Tensor Vertex Stars -->
      <circle cx="{t_s[0]:.1f}" cy="{t_s[1]:.1f}" r="2.6" fill="#ffffff"/>
      <circle cx="{t_n[0]:.1f}" cy="{t_n[1]:.1f}" r="2.2" fill="#bae6fd"/>
      <circle cx="{b_s[0]:.1f}" cy="{b_s[1]:.1f}" r="2.2" fill="#f0abfc"/>
    </g>

  </g>"""


def build_about_card(*, mobile: bool = False) -> str:
    import random

    width, height = (730, 982) if mobile else (1200, 540)
    center, middle = (365, 272) if mobile else (942, 264)
    text_top = 546 if mobile else 124
    border = build_magical_border(width, height, 18, corner_scale=1.15, compact=False, firefly_dur=13.0)
    emblem_3d = build_3d_ml_emblem().strip()
    rng = random.Random(3001)
    stars = []
    for _ in range(155):
        x = rng.randrange(24 if mobile else 685, width - 16)
        y = rng.randrange(96 if mobile else 24, middle+172)
        stars.append(f'<circle cx="{x}" cy="{y}" r="{rng.uniform(.4,1.6):.1f}" opacity="{rng.uniform(.18,.8):.2f}" fill="#d5e3ff"/>')
    rows = [
        ("{accent} passionate about AI, Deep Learning,", "Data Science, and real-world ML", "UIT Student"),
        ("Main interests: {accent}", "Data Analytics", "Deep Learning, Computer Vision,"),
        ("Exploring {accent} and", "Fly Brain / Drosophila modeling", "Large Language Models (LLMs)"),
        ("Building &amp; experimenting with {accent} and", "high-performance systems", "SolMEV"),
        ("Strengths: {accent}", "Team Collaboration", "Problem Solving, Logical Thinking,"),
        ("Mission: Build useful projects", "and grow into a strong {accent}", "AI Engineer"),
    ]
    body = []
    for i, (first, second, highlight) in enumerate(rows):
        y = text_top + (72 if mobile else 67) * i
        color = ["#a6eeff", "#b5d4ff", "#cebcff", "#f0aeff", "#d4bcff", "#a6eeff"][i]
        body.append(f'<path transform="translate(64 {y-8})" fill="{color}" d="M0 -10 Q1 -1 10 0 Q1 1 0 10 Q-1 1 -10 0 Q-1 -1 0 -10"/>')
        accent = f'<tspan font-weight="700" fill="{color}">{highlight}</tspan>'
        for offset, line in [(0, first), (30, second)]:
            body.append(f'<text x="88" y="{y+offset}">{line.format(accent=accent)}</text>')
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="About Me — Lê Tấn Vĩ">
  <defs>
    <radialGradient id="cardBg" cx="25%" cy="30%" r="85%">
      <stop offset="0%" stop-color="#190b38"/>
      <stop offset="55%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#060310"/>
    </radialGradient>
    <radialGradient id="orbGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#e879f9" stop-opacity=".48"/>
      <stop offset="45%" stop-color="#7c3aed" stop-opacity=".22"/>
      <stop offset="100%" stop-color="#060310" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="coreStar" cx="40%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#f5d0fe"/>
      <stop offset="75%" stop-color="#a855f7"/>
      <stop offset="100%" stop-color="#4c1d95"/>
    </radialGradient>
    <filter id="orbBlur" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="14"/>
    </filter>
    <filter id="emblemGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.8" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect x="2" y="2" width="{width-4}" height="{height-4}" rx="18" fill="url(#cardBg)"/>
  <ellipse cx="{center-2}" cy="{middle-41}" rx="280" ry="260" fill="url(#orbGlow)" opacity=".7"/>
  <ellipse cx="{center-2}" cy="{middle+115}" rx="196" ry="39" fill="url(#orbGlow)"/>
  {"".join(stars)}
  <g transform="translate({center} {middle}) scale(1.66) translate(-1020 -166)">
    {emblem_3d}
  </g>
  <text x="{center}" y="{middle+193}" text-anchor="middle" font-family="Consolas, monospace" font-size="{MOBILE_CAPTION if mobile else CAPTION}" font-weight="bold" fill="#dbccff" letter-spacing="1">3D LOSS LANDSCAPE • ATTENTION TENSOR</text>
  <g font-family="Segoe UI, Arial, sans-serif">
    <text x="54" y="78" font-size="{TITLE}" font-weight="800" fill="#faf8ff" letter-spacing="1.2">ABOUT ME</text>
    <path d="M244 67 H672" stroke="#9062da" opacity=".8"/>
    <path fill="#debfff" d="M672 55 Q673 66 684 67 Q673 68 672 79 Q671 68 660 67 Q671 66 672 55"/>
    <circle cy="67" cx="244" r="3" fill="white" filter="url(#emblemGlow)">
      <animate attributeName="cx" values="244;672;244" dur="8s" repeatCount="indefinite"/>
    </circle>
    <g font-size="{MOBILE_BODY if mobile else BODY}" fill="#eeeaff">
      {"".join(body)}
    </g>
  </g>
  {border}
</svg>"""
    return "\n".join(line.rstrip() for line in svg.splitlines())


def build_3d_data_analytics_emblem(cx: float = 1042.0, cy: float = 152.0, *, caption_size: float = 10) -> str:
    """Build a 3D Isometric Data Analytics Bar Matrix + Floating Trend Curve + 3D Donut Ring."""
    ux, uy = 24.0, -7.5
    vx, vy = 16.0, 10.5
    ox, oy = cx - 78.0, cy + 32.0

    def iso_pt(col: float, row: float, h: float = 0.0) -> tuple[float, float]:
        return ox + col * ux + row * vx, oy + col * uy + row * vy - h

    def pstr(pts: list[tuple[float, float]]) -> str:
        return " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)

    # 3 rows x 4 cols of 3D analytical bars
    heights = [
        [22, 34, 28, 48],
        [30, 44, 58, 40],
        [18, 38, 50, 68],
    ]
    palettes = [
        ("#8b5cf6", "#6d28d9", "#4c1d95"),
        ("#c084fc", "#9333ea", "#6b21a8"),
        ("#f0abfc", "#c026d3", "#86198f"),
        ("#bae6fd", "#38bdf8", "#1d4ed8"),
    ]

    # Orthographic projection. A square column exposes the same two faces
    # every quarter turn, while its center travels a full orbit.
    import math

    steps = 12
    quarter = 3.6
    period = 4 * quarter
    phase = quarter / 3
    pivot = (cx - 6, cy + 29)

    def project(u: float, v: float, frame: int) -> tuple[float, float]:
        angle = math.pi * frame / (2 * steps)
        co, si = math.cos(angle), math.sin(angle)
        return 28 * (u * co + v * si), 12 * (v * co - u * si)

    def animate(attr, values, duration=period):
        return (f'<animate attributeName="{attr}" values="{";".join(values)}" '
                f'begin="-{phase}s" dur="{duration}s" repeatCount="indefinite"/>')

    def translate(points):
        values = ";".join(f"{x:.2f} {y:.2f}" for x, y in points)
        return (f'<animateTransform attributeName="transform" type="translate" values="{values}" '
                f'begin="-{phase}s" dur="{period}s" repeatCount="indefinite"/>')

    corners = [(-.31, -.31), (.31, -.31), (.31, .31), (-.31, .31)]
    faces = [[project(u, v, k) for u, v in corners] for k in range(steps + 1)]
    cells = [(c, r) for r in range(3) for c in range(4)]
    centers = {}
    columns = []
    for c, r in cells:
        h = heights[r][c]
        centers[c, r] = [project(c - 1.5, r - 1, k) for k in range(4 * steps + 1)]
        top, front, side = palettes[(c + r) % len(palettes)]
        columns.append(f'<g id="bar{c}{r}">{translate(centers[c, r])}')
        for a, b, color in [(0, 3, side), (3, 2, front)]:
            values = []
            for face in faces:
                x, y = face[a]
                u, v = face[b]
                values.append(pstr([(x, y), (u, v), (u, v-h), (x, y-h)]))
            columns.append(f'<polygon fill="{color}" stroke="#36156a" stroke-width=".45">'
                           f'{animate("points", values, quarter)}</polygon>')
        columns.append(f'<polygon transform="translate(0 -{h})" fill="{top}" stroke="white" '
                       f'stroke-opacity=".65" stroke-width=".6">'
                       f'{animate("points", map(pstr, faces), quarter)}</polygon></g>')

    # Change painter order only when the camera crosses a grid axis.
    bars_svg = []
    for quadrant in range(4):
        order = sorted(cells, key=lambda cell: centers[cell][quadrant * steps + steps // 2][1])
        visible = ";".join("1" if i == quadrant else "0" for i in range(4))
        bars_svg.append(f'<g opacity="0"><animate attributeName="opacity" calcMode="discrete" '
                        f'values="{visible}" dur="{period}s" begin="-{phase}s" repeatCount="indefinite"/>')
        bars_svg.extend(f'<use href="#bar{c}{r}"/>' for c, r in order)
        bars_svg.append('</g>')

    # 3D Regression / Trend Spline floating above the bars
    trend_pts = [
        iso_pt(0.3, 2.2, 34),
        iso_pt(1.3, 1.8, 54),
        iso_pt(2.3, 1.3, 72),
        iso_pt(3.3, 0.8, 86),
    ]
    trend_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in trend_pts)
    tx_vals = ";".join(f"{px:.1f}" for px, _ in trend_pts)
    ty_vals = ";".join(f"{py:.1f}" for _, py in trend_pts)

    nodes_svg = "".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="#ffffff" stroke="#38bdf8" stroke-width="1.3"/>'
        for px, py in trend_pts
    )

    # Strike three bar tops in sequence, starting on the tilted ring's near rim.
    strikes = []
    for i, (col, row, sx, sy, color, branch) in enumerate([
        (0, 0, -10, 12, "#54eaff", "l-7 5 2 3 -6 6"),
        (1, 0, 15, 2.5, "#e990ff", "l8 2 -1 4 6 3"),
        (0, 1, 3, 9.5, "#98abff", "l9 5 -2 4 7 5"),
    ]):
        x, y = cx - 66 + sx, cy - 44 + sy
        targets = [(pivot[0] + u - x, pivot[1] + v - heights[row][col] - y)
                   for u, v in centers[col, row]]
        bolts = []
        branches = []
        for dx, dy in targets:
            points = [(dx*t + jitter, dy*t) for t, jitter in
                      [(.22, 5), (.39, -3), (.48, 6), (.65, -2), (.72, 4), (1, 0)]]
            bolts.append("M0 0 L" + pstr(points))
            branches.append(f"M{pstr([points[1]])} {branch}")
        bolt = animate("d", bolts)
        start = i * 1.2 - .12
        strikes.append(f"""
      <g transform="translate({x} {y})" stroke="{color}" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity="0">
        <animate attributeName="opacity" values="0;1;.7;1;.35;0;0" keyTimes="0;.035;.09;.12;.2;.29;1" dur="3.6s" begin="{start:.2f}s" repeatCount="indefinite"/>
        <circle r="3" fill="white" filter="url(#daGlow)"/>
        <path stroke-width="3" filter="url(#daGlow)" pathLength="1" stroke-dasharray="1 1">{bolt}
          <animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;.05;1" dur="3.6s" begin="{start:.2f}s" repeatCount="indefinite"/>
        </path>
        <g opacity="0">
          <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.02;.11;.22;1" dur="3.6s" begin="{start+.16:.2f}s" repeatCount="indefinite"/>
          <path stroke-width="1.1">{animate("d", branches)}</path>
          <path stroke="white" stroke-width="1.25">{bolt}</path>
          <g>{translate(targets)}
            <path d="M-9 0 H9 M0 -5 V5" stroke="white"/>
            <circle r="2.7" fill="white" filter="url(#daGlow)"/>
            <g transform="scale(1 .42)">
              <circle stroke-width="1.6">
                <animate attributeName="r" values="1;14;14" keyTimes="0;.18;1" dur="3.6s" begin="{start+.16:.2f}s" repeatCount="indefinite"/>
              </circle>
            </g>
          </g>
        </g>
      </g>""")

    return f"""
  <!-- 3D Isometric Data Analytics Visualization (Right) -->
  <g>
    <defs>
      <filter id="daGlow" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="2.4" result="b"/>
        <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
      </filter>
    </defs>

    <!-- Tilted 3D Donut / KPI Ring (upper-left accent) -->
    <g transform="translate({cx - 66:.1f} {cy - 44:.1f}) rotate(-18)" opacity=".88">
      <ellipse cx="0" cy="0" rx="22" ry="10" fill="none" stroke="#2e1065" stroke-width="4.5"/>
      <ellipse cx="0" cy="0" rx="22" ry="10" fill="none" stroke="#38bdf8" stroke-width="4.5" stroke-dasharray="36 60" stroke-linecap="round">
        <animate attributeName="stroke-dashoffset" from="0" to="-96" dur="6s" repeatCount="indefinite"/>
      </ellipse>
      <ellipse cx="0" cy="0" rx="22" ry="10" fill="none" stroke="#e879f9" stroke-width="4.5" stroke-dasharray="22 74" stroke-dashoffset="-40" stroke-linecap="round"/>
    </g>

    <defs>{"".join(columns)}</defs>
    <g transform="translate({pivot[0]} {pivot[1]})">
      <ellipse rx="78" ry="33" fill="#120729" stroke="#8b5cf6" stroke-width="1"/>
      <ellipse rx="72" ry="30" fill="none" stroke="#a78bfa" stroke-dasharray="2 4" opacity=".7"/>
      <g filter="url(#daGlow)">
        {"".join(bars_svg)}
      </g>
    </g>

    {"".join(strikes)}

    <!-- Floating 3D Trend Line + Traveling Signal -->
    <g filter="url(#daGlow)">
      <polyline points="{trend_str}" fill="none" stroke="#38bdf8" stroke-width="2.0" stroke-linecap="round" stroke-linejoin="round" opacity=".92"/>
      {nodes_svg}
      <circle r="4.2" fill="#f0abfc" stroke="#ffffff" stroke-width="1.1">
        <animate attributeName="cx" values="{tx_vals}" dur="3.6s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{ty_vals}" dur="3.6s" repeatCount="indefinite"/>
      </circle>
    </g>

    <text x="{cx:.1f}" y="232" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="{caption_size:.3f}" fill="#d8b4fe" opacity=".88" letter-spacing="1.1">3D DATA ANALYTICS • INSIGHT ENGINE</text>
  </g>"""


def build_focus_card(*, mobile: bool = False) -> str:
    """Keep the original chart and stack it above the focus list on narrow screens."""
    import random

    width, height = (730, 792) if mobile else (1200, 402)
    cx, cy, scale = (365, 277, 1.9) if mobile else (945, 202, 1.65)
    border = build_magical_border(width, height, 18, corner_scale=1.08, compact=False, firefly_dur=12.0)
    # Counteract the chart transform so both captions render at the same size.
    caption = MOBILE_CAPTION if mobile else CAPTION
    emblem = build_3d_data_analytics_emblem(caption_size=caption / scale).strip()
    rng = random.Random(3001)
    stars = "".join(
        f'<circle cx="{cx + rng.randrange(-200, 201)}" cy="{cy + rng.randrange(-103, 111)}" '
        f'r="{rng.uniform(.5, 1.65):.1f}" fill="#d7e3ff" opacity="{rng.uniform(.2,.85):.2f}"/>'
        for _ in range(82)
    )
    rows = [
        ('Strengthening <tspan font-weight="700">Deep Learning &amp; ML fundamentals</tspan>', '(end-to-end pipeline)'),
        ('Practicing <tspan font-weight="700">feature engineering</tspan>, neural architectures,', 'and <tspan font-weight="700">model evaluation</tspan>'),
        ('Building <tspan font-weight="700">portfolio projects</tspan> with clean structure', ''),
        ('Learning <tspan font-weight="700">MLOps basics</tspan> and model deployment', ''),
    ]
    colors = ("#93eaff", "#b8c6ff", "#d6b4ff", "#f8adf5")
    baselines = (495, 579, 663, 728) if mobile else (139, 218, 296, 350)
    body = []
    for idx, ((line, extra), y) in enumerate(zip(rows, baselines)):
        color = colors[idx]
        body.append(f'<g transform="translate(65 {y-8})" fill="{color}">'
                    f'<path d="M0 -10 L10 0 0 10 -10 0Z" stroke="{color}" stroke-width="1.6" fill="#11082b"/>'
                    f'<path d="M0 -5 L5 0 0 5 -5 0Z"/>'
                    f'<circle r="13" fill="none" stroke="{color}" opacity="0">'
                    f'<animate attributeName="opacity" values="0;.95;0;0" keyTimes="0;.1;.25;1" dur="6s" begin="{idx*1.5}s" repeatCount="indefinite"/>'
                    f'</circle></g>')
        for offset, content in [(0, line), (31, extra)]:
            if content:
                body.append(f'<text x="95" y="{y + offset}" style="--accent:{color}">{content}</text>')
    subtitle_x, subtitle_y = (365, 118) if mobile else (cx, 69)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Current Focus — TanVi3001">
  <defs>
    <radialGradient id="focusBg" cx="28%" cy="22%" r="90%">
      <stop stop-color="#1c0d3b"/><stop offset="1" stop-color="#060412"/>
    </radialGradient>
    <radialGradient id="chartLight">
      <stop stop-color="#7144f4" stop-opacity=".48"/><stop offset="1" stop-color="#872afa" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rail" gradientUnits="userSpaceOnUse" x1="65" x2="65" y1="{baselines[0]-8}" y2="{baselines[-1]-8}">
      <stop stop-color="#83f0ff"/><stop offset="1" stop-color="#ee90ff"/>
    </linearGradient>
  </defs>
  <style>tspan {{fill:var(--accent, #ddc5ff)}}</style>
  <rect x="2" y="2" width="{width-4}" height="{height-4}" rx="18" fill="url(#focusBg)"/>
  <ellipse cx="{cx}" cy="{cy+22}" rx="244" ry="155" fill="url(#chartLight)"/>
  {stars}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-1042 -143)">
    {emblem}
  </g>
  <g font-family="Segoe UI, Arial, sans-serif">
    <text x="54" y="76" font-size="{TITLE}" font-weight="800" fill="#faf8ff" letter-spacing="1.2">CURRENT FOCUS</text>
    <path d="M354 65 H674" stroke="#976bea"/>
    <circle cy="65" cx="354" r="3" fill="#fff">
      <animate attributeName="cx" values="354;674;354" dur="6.5s" repeatCount="indefinite"/>
    </circle>
    <path d="M674 54 Q675 64 685 65 Q675 66 674 76 Q673 66 663 65 Q673 64 674 54" fill="#dec7ff"/>
    <text x="{subtitle_x}" y="{subtitle_y}" font-family="Consolas, monospace" font-size="{MOBILE_CAPTION if mobile else CAPTION}" letter-spacing="1.4" text-anchor="middle" fill="#d0baff">PIPELINE • ARCHITECTURE • MLOPS</text>
    <path d="M65 {baselines[0]-8} V{baselines[-1]-8}" stroke="url(#rail)" stroke-width="2" opacity=".64"/>
    <g font-size="{MOBILE_BODY if mobile else BODY}" fill="#eeeaff">{"".join(body)}</g>
  </g>
  {border}
</svg>"""
    return "\n".join(line.rstrip() for line in svg.splitlines())


def build_profile_footer() -> str:
    border = build_magical_border(1200, 176, 18, corner_scale=0.82, compact=False, firefly_dur=12.5)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="176" viewBox="0 0 1200 176" role="img" aria-label="Code in silence. Let your results make the noise. — TanVi3001 / UIT">
  <defs>
    <radialGradient id="ftrBg" cx="50%" cy="35%" r="85%">
      <stop offset="0%" stop-color="#1b0c3b"/>
      <stop offset="55%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#060310"/>
    </radialGradient>
    <linearGradient id="ftrLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c3aed" stop-opacity="0"/>
      <stop offset="25%" stop-color="#a855f7" stop-opacity=".8"/>
      <stop offset="50%" stop-color="#f0abfc" stop-opacity="1"/>
      <stop offset="75%" stop-color="#a855f7" stop-opacity=".8"/>
      <stop offset="100%" stop-color="#7c3aed" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="waveGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6d28d9" stop-opacity=".18"/>
      <stop offset="50%" stop-color="#c084fc" stop-opacity=".38"/>
      <stop offset="100%" stop-color="#6d28d9" stop-opacity=".18"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="1196" height="172" rx="18" fill="url(#ftrBg)"/>
  <!-- Subtle Cosmic Horizon Wave -->
  <path d="M 30 144 Q 300 118 600 138 T 1170 134 L 1170 168 L 30 168 Z" fill="url(#waveGrad)" opacity=".55">
    <animate attributeName="d" values="M 30 144 Q 300 118 600 138 T 1170 134 L 1170 168 L 30 168 Z;M 30 138 Q 300 152 600 130 T 1170 142 L 1170 168 L 30 168 Z;M 30 144 Q 300 118 600 138 T 1170 134 L 1170 168 L 30 168 Z" dur="7s" repeatCount="indefinite"/>
  </path>
  <!-- Twinkling Stars -->
  <circle cx="150" cy="48" r="1.7" fill="#e9d5ff"><animate attributeName="opacity" values=".25;1;.25" dur="3.1s" repeatCount="indefinite"/></circle>
  <circle cx="290" cy="122" r="1.5" fill="#f5d0fe"><animate attributeName="opacity" values=".25;1;.25" dur="3.6s" begin="-1.1s" repeatCount="indefinite"/></circle>
  <circle cx="910" cy="46" r="1.8" fill="#c4b5fd"><animate attributeName="opacity" values=".25;1;.25" dur="2.9s" begin="-0.7s" repeatCount="indefinite"/></circle>
  <circle cx="1045" cy="118" r="1.6" fill="#f0abfc"><animate attributeName="opacity" values=".25;1;.25" dur="3.4s" begin="-1.8s" repeatCount="indefinite"/></circle>
  <!-- Motto -->
  <text x="600" y="68" text-anchor="middle" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="{BODY}" font-style="italic" font-weight="600" fill="#f5f3ff" letter-spacing="0.6">
    <tspan fill="#e879f9" font-style="normal">✦ </tspan>"Code in silence. Let your results make the noise."<tspan fill="#e879f9" font-style="normal"> ✦</tspan>
  </text>
  <!-- Glowing Divider + Traveling Pulse -->
  <line x1="180" y1="96" x2="1020" y2="96" stroke="url(#ftrLine)" stroke-width="1.5"/>
  <circle cx="600" cy="96" r="2.6" fill="#fdf4ff">
    <animate attributeName="cx" values="180;1020;180" dur="5.5s" repeatCount="indefinite"/>
  </circle>
  <!-- Bottom Telemetry Signature -->
  <text x="600" y="132" text-anchor="middle" font-family="ui-monospace, Consolas, monospace" font-size="{CAPTION}" font-weight="600" fill="#d8b4fe" letter-spacing="2.2">
    LEARN • BUILD • TEST • REPEAT   <tspan fill="#a855f7">|</tspan>   TANVI3001 • UIT • DEEP LEARNING &amp; SOLMEV
  </text>
  {border}
</svg>"""


def main() -> None:
    write_svg("divider-purple.svg", build_divider())
    write_svg("about-card.svg", build_about_card())
    write_svg("about-card-mobile.svg", build_about_card(mobile=True))
    write_svg("focus-card.svg", build_focus_card())
    write_svg("focus-card-mobile.svg", build_focus_card(mobile=True))
    for slug, title, subtitle in (
        ("dashboard", "PERFORMANCE DASHBOARD", "GITHUB TELEMETRY • STREAK"),
        ("techstack", "TECH STACK &amp; TOOLS", "AI • SYSTEMS • SOLMEV"),
        ("snake", "CONTRIBUTION SNAKE", "COMMIT ACTIVITY GRID"),
        ("connect", "CONNECT &amp; LINKS", "TANVI3001 • UIT"),
    ):
        write_svg(f"section-{slug}.svg", build_section_header(title, subtitle))
        write_svg(f"section-{slug}-mobile.svg", build_section_header(title, subtitle, mobile=True))
    write_svg("profile-footer.svg", build_profile_footer())


if __name__ == "__main__":
    main()
