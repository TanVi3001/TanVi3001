"""Render the profile's animated XGBoost illustration as a standalone SVG."""

from __future__ import annotations

import math
import random
from pathlib import Path

from cosmic_svg import HEIGHT, PALETTE, PERIOD, WIDTH, animate, definitions, flare, sky
from generate_purple_theme import build_magical_border

FRAMES = 24
SUN = (640, 710)
# Root position, tint, and successive left/right decisions for one sample.
TREES = [
    (231, 248, "ice", (1, 0, 1, 0)),
    (640, 196, "iris", (0, 1, 0, 1)),
    (1049, 248, "rose", (0, 1, 1, 0)),
]


def platform(x, y, tint):
    """Draw an inclined orbital plane underneath the leaves."""
    pale, light, _, _ = PALETTE[tint]
    yield f'<g transform="translate({x} {y})">'
    yield flare(0, 0, tint, 245, 84, .66)
    yield f'<path d="M-139 -97 L-110 0 Q0 28 110 0 L139 -97Z" fill="url(#{tint}Beam)" opacity=".5"/>'
    yield f'<g fill="none" stroke="{light}">'
    for r, opacity, dash in [(193, .28, "2 5"), (179, .7, "none"), (171, .5, "1 7"),
                             (139, .4, "none"), (97, .6, "none"), (66, .45, "2 4")]:
        yield f'<ellipse rx="{r}" ry="{r * .18:.1f}" stroke-opacity="{opacity}" stroke-dasharray="{dash}"/>'
    yield (f'<ellipse rx="178" ry="32" stroke="{pale}" stroke-width="2.2" '
           'pathLength="360" stroke-dasharray="32 148">'
           + animate("stroke-dashoffset", [0, -360]) + '</ellipse></g>')
    yield flare(0, 0, tint, 141, 9)
    yield f'<ellipse rx="45" ry="1.6" fill="{pale}"/>'
    # Small motes rise out of the projection plane.
    rng = random.Random(x)
    for i in range(5):
        yield (f'<g fill="{pale}">'
               + animate("translate", ["0 0", "0 -54"], duration=3.6, phase=i * .72)
               + animate("opacity", [0, .94, 0], duration=3.6, phase=i * .72))
        for _ in range(8):
            yield f'<circle cx="{rng.randint(-120, 120)}" cy="{rng.randint(-18, 6)}" r="{rng.choice([.7, 1, 1.4])}"/>'
        yield '</g>'
    yield '</g>'


def node_position(tree, level, index, t):
    """Project each tier along a shallow arc. Motion lags behind the parent tier."""
    x, y, _, _ = TREES[tree]
    u = 0 if level == 0 else 2 * index / (2**level - 1) - 1
    wave = t - level * .52 - tree * 1.35
    span = (0, 79, 126, 153, 166)[level]
    dx = u * span * (1 + .052 * math.sin(wave))
    # Center nodes are closer to the viewer. Alternate leaf pairs in depth.
    depth = (1 - u*u) * level * 14 + (1 if index % 2 else -1) * level * 2.5
    yaw = .29 * math.sin(wave)
    pitch = .48 + .135 * math.cos(wave)
    horizontal = dx * math.cos(yaw) + depth * math.sin(yaw)
    vertical = (depth * math.cos(yaw) - dx * math.sin(yaw)) * math.sin(pitch)
    px = x + horizontal + (16 - level * 3) * math.sin(wave + .6)
    py = y + (0, 81, 148, 206, 261)[level] + vertical + 10 * math.cos(wave + u * 2)
    return round(px, 1), round(py, 1)


def branch(a, b):
    x, y = a
    end_x, end_y = b
    mid = round(y + .44 * (end_y - y), 1)
    return f"M{x} {y}C{x} {mid} {end_x} {mid} {end_x} {end_y}"


def signal(paths, start, end, color):
    """Trace a single decision path, then hold the highlight until summation."""
    motion = animate("d", paths) if len(paths) > 1 else ""
    # A short round dash rides the same changing curve as the lit branch.
    yield (f'<path d="{paths[0]}" fill="none" stroke="#fffed7" stroke-width="10" '
           'stroke-linecap="round" pathLength="1" stroke-dasharray=".001 2" opacity="0">'
           + motion
           + animate("stroke-dashoffset", [0, 0, -1, -1], [0, start, end, PERIOD])
           + animate("opacity", [0, 0, 1, 1, 0, 0], [0, start, start+.06, end-.06, end, PERIOD])
           + '</path>')
    for width, opacity, stroke in [(11, .31, color), (3.2, 1, "#ffeaab")]:
        yield (f'<path d="{paths[0]}" fill="none" stroke="{stroke}" stroke-width="{width}" '
               'stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" opacity="0">'
               + motion
               + animate("stroke-dashoffset", [1, 1, 0, 0], [0, start, end, PERIOD])
               + animate("opacity", [0, 0, opacity, opacity * .7, 0, 0],
                         [0, start, start + .10, 6.3, 7, PERIOD]) + '</path>')


def tree_svg(tree):
    x, y, tint, decisions = TREES[tree]
    pale, light, _, _ = PALETTE[tint]
    base = (x, y + 356)
    yield from platform(*base, tint)
    # Edges and spheres share the same keyframes so even the interpolated
    # endpoints stay together. Draw nodes last to mask branch junctions.
    frames = [math.tau * i / FRAMES for i in range(FRAMES + 1)]
    nodes = []
    previous = []
    chosen = 0
    arrival = .16 + tree * .85
    for level in range(5):
        if level:
            chosen = 2 * chosen + decisions[level - 1]
            arrival += .55
        tier = []
        for index in range(2**level):
            positions = [node_position(tree, level, index, t) for t in frames]
            tier.append(positions)
            active = index == chosen
            if level:
                paths = [branch(a, b) for a, b in zip(previous[index // 2], positions)]
                yield (f'<path fill="none" stroke="{light}" stroke-width="{2.6 - level * .24:.2f}" '
                       f'opacity=".72" d="{paths[0]}">' + animate("d", paths) + '</path>')
                if active:
                    yield from signal(paths, arrival - .55, arrival, light)
            nodes.append((positions, level, active, arrival))
        previous = tier

    paths = [branch(pos, base) for pos in previous[chosen]]
    yield (f'<path d="{paths[0]}" fill="none" stroke="{light}" stroke-width="2" opacity=".5">'
           + animate("d", paths) + '</path>')
    yield from signal(paths, arrival, arrival + .45, light)
    bx, by = base
    sx, sy = SUN
    output = f"M{bx} {by} C{bx} {by+84} {sx} {sy-84} {sx} {sy}"
    yield (f'<path d="{output}" stroke="{light}" fill="none" stroke-width="2.5" opacity=".8"/>')
    yield from signal([output], arrival + .45, 6.15, light)

    for positions, level, active, arrival in nodes:
        points = [f"{px} {py}" for px, py in positions]
        yield f'<g transform="translate({points[0]})">' + animate("translate", points)
        radius = (19, 12, 9, 7.4, 6)[level]
        if level == 0:
            label = ("f₁(x)", "f₂(x)", "f₃(x)")[tree]
            yield f'<text y="-49" class="math" fill="{pale}">{label}</text>'
            yield flare(0, 0, tint, 104, 96, .65)
            yield (f'<g transform="rotate(-19)" fill="none" stroke="{light}">'
                   '<ellipse rx="45" ry="13" stroke-width="1.6"/>'
                   '<ellipse rx="54" ry="16" stroke-dasharray="2 5" opacity=".6"/></g>')
        if active:
            yield ('<g opacity="0">'
                   + animate("opacity", [0, 0, 1, .5, .5, 0, 0],
                             [0, arrival - .12, arrival, arrival + .4, 6.3, 7, PERIOD])
                   + flare(0, 0, "sun", radius * 4.8, radius * 4.8)
                   + f'<circle r="{radius+4}" fill="none" stroke="#fff6c7" stroke-width="2">'
                   + animate("r", [radius, radius, radius+10, radius+5, radius+5],
                             [0, arrival - .12, arrival + .17, arrival + .6, PERIOD]) + '</circle></g>')
        yield f'<use href="#{tint}Node" transform="scale({radius/10})">'
        if active:
            scale = radius / 10
            yield animate("scale", [scale, scale, round(scale * 1.24, 2), scale, scale],
                          [0, arrival - .12, arrival, arrival + .35, PERIOD])
        yield '</use>'
        if level == 0:
            yield (f'<path d="M-45 0 A45 13 0 0 0 45 0" fill="none" transform="rotate(-19)" '
                   f'stroke="{pale}" stroke-width="2.2"/>')
            yield (f'<g transform="rotate(-19)"><circle r="3.6" fill="{pale}">'
                   f'<animateMotion dur="{PERIOD}s" begin="{-tree*1.8}s" repeatCount="indefinite" '
                   'path="M-54 0 A54 16 0 1 0 54 0 A54 16 0 1 0 -54 0"/></circle></g>')
        yield '</g>'


def prediction():
    yield f'<g transform="translate({SUN[0]} {SUN[1]})">'
    yield flare(0, 0, "sun", 152, 136, .78)
    yield flare(0, 0, "sun", 338, 11)
    yield flare(0, 0, "sun", 4, 86)
    yield '<g fill="none" stroke="#ffdd98">'
    for r, opacity in [(42, .86), (49, .34), (63, .28)]:
        yield f'<circle r="{r}" opacity="{opacity}"/>'
    yield '<circle r="55" stroke-width="4" stroke-dasharray="1 6" opacity=".65"/>'
    yield ('<circle r="40" opacity="0" stroke-width="2">'
           + animate("r", [40, 40, 102, 102], [0, 6, 7.1, PERIOD])
           + animate("opacity", [0, 0, 1, 0, 0], [0, 6, 6.18, 7.1, PERIOD])
           + '</circle></g>')
    yield '<use href="#sunNode" transform="scale(2.85)"/>'
    yield ('<g>' + animate("opacity", [.16, .16, .96, .16], [0, 5.8, 6.15, PERIOD])
           + flare(0, 0, "sun", 210, 166)
           + '<use href="#star" fill="#fffbea" transform="scale(12 3.8)"/></g>')
    yield '</g>'


def captions():
    yield """<g fill="#d6ccff">
      <text class="small" x="188" y="66">COSMIC OBSERVATORY</text>
      <text class="small" x="1092" y="66">3 TREES · 93 NODES</text>
      <text x="640" y="83" font-size="62" letter-spacing="-2.2" font-weight="700" fill="url(#title)">XGBoost</text>
      <path d="M341 60H478 M802 60H939" stroke="#a691fc" opacity=".55"/>
      <use href="#star" x="478" y="60"/><use href="#star" x="802" y="60"/>
      <text class="small" x="156" y="815">TANVI3001</text>
      <path d="M994 810H1042" stroke="#ffe9ad" stroke-width="3"/>
      <circle cx="1018" cy="810" r="5" fill="#fffed7"/>
      <text class="small" x="1126" y="815" fill="#ffdf9e">ACTIVE PATH</text>
      <text class="small" x="640" y="792" fill="#ffdf9e">PREDICTION</text>
      <text x="640" y="828" class="math" fill="#fff3dc">ŷ = b + η [<tspan fill="#91f5ff">f₁(x)</tspan> + <tspan fill="#d2adff">f₂(x)</tspan> + <tspan fill="#ffb0ed">f₃(x)</tspan>]</text>
    </g>"""


def build_svg() -> str:
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="xgb-title xgb-desc">',
        '<title id="xgb-title">XGBoost · Cosmic Observatory · TanVi3001</title>',
        '<desc id="xgb-desc">A sample follows one path through each of three floating '
        'decision trees. The selected leaves contribute to the final prediction.</desc>',
        *definitions(), '<g clip-path="url(#clip)">', *sky(),
    ]
    for tree in range(len(TREES)):
        parts.extend(tree_svg(tree))
    parts.extend(prediction())
    parts.extend(captions())
    parts.append(build_magical_border(WIDTH, HEIGHT, 24, corner_scale=1, firefly_dur=PERIOD * 2))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "decision-tree-3d.svg"
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out} ({out.stat().st_size:,} bytes)")
