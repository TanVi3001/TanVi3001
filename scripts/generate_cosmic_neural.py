"""Project a rotating five-layer network into a standalone animated SVG."""

from __future__ import annotations

import math
import random
from pathlib import Path

from cosmic_svg import HEIGHT, PALETTE, PERIOD, WIDTH, animate, definitions, flare, sky
from generate_purple_theme import build_magical_border

CX, CY = WIDTH // 2, 411
FOCAL = 4800
ROTATION = round(3 * PERIOD, 1)
STEPS = 48
HOP = .78
FORWARD = .25
BACKWARD = FORWARD + PERIOD / 2
# Neuron count, location along the network axis, orbit radius and material.
LAYERS = [
    (6, -515, 165, "ice"),
    (8, -265, 211, "blue"),
    (9, 0, 244, "iris"),
    (7, 265, 211, "rose"),
    (5, 515, 165, "coral"),
]
COLORS = {
    **PALETTE,
    "silver": ("#ffffff", "#ecebff", "#a9b5db", "#565577"),
    "blue": ("#d6eaff", "#889aff", "#5042ff", "#221478"),
    "coral": ("#ffeada", "#ff9c92", "#ff4276", "#780951"),
}


def project(x, y, z, t):
    """Orbit the camera around the network and project through a long lens."""
    yaw = .365 + .034 * math.sin(t)
    pitch = .12 * math.cos(t)
    lateral = x * math.cos(yaw) + z * math.sin(yaw)
    depth = z * math.cos(yaw) - x * math.sin(yaw)
    vertical = y * math.cos(pitch) - depth * math.sin(pitch)
    depth = y * math.sin(pitch) + depth * math.cos(pitch)
    scale = FOCAL / (FOCAL + depth)
    return CX + lateral * scale, CY + vertical * scale, scale


def orbit(layer, angle, t):
    _, x, radius, _ = LAYERS[layer]
    return project(x, radius * math.sin(angle), radius * math.cos(angle), t)


def point(position):
    return f"{position[0]:.1f} {position[1]:.1f}"


def motion(attr, values):
    return animate(attr, values, duration=ROTATION)


def trajectory(layer, index):
    count = LAYERS[layer][0]
    track = []
    for frame in range(STEPS + 1):
        t = math.tau * frame / STEPS
        angle = math.tau * index / count + .43 * layer + t
        x, y, scale = orbit(layer, angle, t)
        # The near side of each orbit catches more light and appears larger.
        depth = math.cos(angle)
        track.append((x, y, scale * (1.33 - .43 * depth), .81 - .19 * depth))
    return track


def hoop(layer):
    """The projected circle is a conic. Fit its two halves with cubic arcs."""
    _, x, r, tint = LAYERS[layer]
    light = COLORS[tint][1]
    for side in (0, 1):
        paths = []
        for frame in range(STEPS + 1):
            t = math.tau * frame / STEPS
            a = (side - .5) * math.pi
            # Four 45-degree arcs per half. Controls lie along the 3D tangent.
            arc = math.pi / 4
            k = 4 / 3 * math.tan(arc / 4)
            path = 'M' + point(orbit(layer, a, t))
            for _ in range(4):
                controls = []
                for theta, slope in ((a, k), (a + arc, -k)):
                    y = r * (math.sin(theta) + slope * math.cos(theta))
                    z = r * (math.cos(theta) - slope * math.sin(theta))
                    controls.append(point(project(x, y, z, t)))
                a += arc
                path += 'C' + ' '.join(controls + [point(orbit(layer, a, t))])
            paths.append(path)
        yield (f'<path id="arc{layer}-{side}" fill="none" stroke="{light}" stroke-width="1.9" '
               f'opacity="{.27 if side == 0 else .73}" d="{paths[0]}">'
               + motion("d", paths) + '</path>')
        yield (f'<use href="#arc{layer}-{side}" stroke-dasharray="2 8" '
               f'transform="translate({5 if side == 0 else -5} 0)" opacity=".65"/>')


def animated_links(layer, tracks):
    """Draw the bundle in one path and trace individual signals on top."""
    source, target = tracks[layer:layer + 2]
    links = []
    for i, src in enumerate(source):
        anchor = round(i * len(target) / len(source))
        for offset in (-2, -1, 0, 1):
            links.append((src, target[(anchor + offset) % len(target)]))

    frames = [''.join(f'M{point(a[k])}L{point(b[k])}' for a, b in links)
              for k in range(STEPS + 1)]
    yield (f'<path class="bundle" stroke="url(#bridge{layer})" fill="none" '
           f'stroke-width="1.35" opacity=".36" d="{frames[0]}">'
           + motion("d", frames) + '</path>')

    # Both passes travel on the same synapse in opposite directions.
    start = FORWARD + layer * HOP
    back = BACKWARD + (len(LAYERS) - 2 - layer) * HOP
    times = [0, start, start + HOP, back, back + HOP, PERIOD]
    for i, (a, b) in enumerate(links):
        if i % 4 != (i // 4 + layer) % 4:
            continue
        line = [f'M{point(p)}L{point(q)}' for p, q in zip(a, b)]
        yield (f'<path class="signal" pathLength="1" stroke-linecap="round" stroke-width="4.5" '
               f'stroke="#aaffff" stroke-dasharray=".062 2" opacity="0" d="{line[0]}">'
               + motion("d", line)
               + animate("stroke-dashoffset", [.062, .062, -1, -1, .062, .062], times)
               + animate("stroke", ["#c0ffff", "#c0ffff", "#ff97e9", "#ff97e9", "#c0ffff"],
                         [0, 3.4, 3.8, 7, PERIOD])
               + animate("opacity", [0, 0, 1, 1, 0, 0, 1, 1, 0, 0],
                         [0, start, start + .07, start + HOP - .07, start + HOP,
                          back, back + .07, back + HOP - .07, back + HOP, PERIOD]) + '</path>')


# Closest approaches in seconds along the paced shuttle course, indexed by
# layer and neuron. Recheck these cues when changing the route or camera.
PASS_TIMES = (
    {3: 16.4, 4: 17.9, 5: 19.6},
    {4: 14.3, 5: 0, 6: .2},
    {5: 1.8},
    {3: 3.6, 4: 10.8},
    {1: 5.7, 2: 7.3, 3: 8.5},
)


def electric_pulse(arrival):
    phase = (ROTATION - arrival) % ROTATION
    yield ('<g class="charge" opacity="0">'
           + animate("opacity", [0, 1, .65, 0, 0], [0, .11, .28, .72, ROTATION], ROTATION, phase)
           + flare(0, 0, "ice", 36, 36)
           + '<circle r="10" fill="#edffff" opacity=".7"/>')
    for angle in (0, 180):
        yield (f'<g transform="rotate({angle})"><g>'
               + animate("scale", [.74, 1, 1.42, 1.42], [0, .12, .72, ROTATION], ROTATION, phase)
               + '<path d="M-16 1L-12 -5 -14 -9 -6 -10 -2 -17 4 -12 10 -13 11 -8 17 -4" '
                 'fill="none" stroke="#a1ffff" stroke-width="1.6" stroke-linejoin="round"/></g></g>')
    yield '</g>'


def neurons(layer, tracks):
    tint = LAYERS[layer][3]
    forward = FORWARD + layer * HOP
    back = BACKWARD + (len(LAYERS) - 1 - layer) * HOP
    for index, track in enumerate(tracks):
        points = [point(p) for p in track]
        sizes = [round(p[2], 3) for p in track]
        yield (f'<g class="neuron" transform="translate({points[0]})">'
               + motion("translate", points)
               + f'<g transform="scale({sizes[0]})">' + motion("scale", sizes)
               + motion("opacity", [round(p[3], 2) for p in track])
               + f'<circle r="10" fill="#0b0a2a"/><use href="#{tint}Node"/>')
        for arrival, color in ((forward, "#c0ffff"), (back, "#ff97e9")):
            yield (f'<circle r="12" stroke="{color}" stroke-width="1.5" fill="none" opacity="0">'
                   + animate("opacity", [0, 0, 1, 0, 0],
                             [0, arrival-.14, arrival, arrival+.22, PERIOD])
                   + animate("r", [11, 11, 21, 21], [0, arrival-.14, arrival+.22, PERIOD])
                   + '</circle>')
        if index in PASS_TIMES[layer]:
            yield from electric_pulse(PASS_TIMES[layer][index])
        yield '</g></g>'


# Orbit radius, revolutions per camera cycle, initial angle, globe radius, tint.
PLANETS = [
    (43, 6, .35, 4, "silver"),
    (60, 4, 5.24, 5.5, "sun"),
    (78, 3, 3.0, 7, "ice"),
    (97, 2, 1.56, 6, "coral"),
    (118, 1, .16, 9, "sun"),
]
TILT = -75
FLATTENING = .36


def planet_half(index, front):
    """Render half an orbit on each side of the Sun for correct occlusion."""
    radius, laps, phase, size, tint = PLANETS[index]
    duration = ROTATION / laps
    offset = 0 if front else math.pi
    shift = duration * (phase + offset) / math.tau
    angles = [offset + math.pi * i / 32 for i in range(33)]
    points = [f"{radius*math.cos(a):.2f} {radius*FLATTENING*math.sin(a):.2f}" for a in angles]
    times = [duration * i / 64 for i in range(33)] + [duration]
    yield ('<g class="world" opacity="0">'
           + animate("translate", points + [points[-1]], times, duration, shift)
           + f'<animate attributeName="opacity" calcMode="discrete" values="1;0" '
             f'dur="{duration}s" begin="{-shift}s" repeatCount="indefinite"/>')
    yield f'<g transform="rotate({-TILT})">'
    scales = [round(1 + .13 * math.sin(a), 3) for a in angles]
    yield '<g>' + animate("scale", scales + [1], times, duration, shift)
    if index == 4:
        yield '<ellipse rx="16" ry="4" transform="rotate(-20)" fill="none" stroke="#ffdf92" stroke-width="2"/>'
    yield f'<use href="#{tint}Node" transform="scale({size/10})"/>'
    if index == 4:
        yield '<path d="M-16 0 A16 4 0 0 0 16 0" transform="rotate(-20)" fill="none" stroke="#fff2bb" stroke-width="2"/>'
    elif index == 2:
        yield ('<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" '
               'dur="2.4s" repeatCount="indefinite"/><circle cx="12" r="2.3" fill="white"/></g>')
    yield '</g></g></g>'


def solar_system():
    """Give the Sun and its five orbits a shared, gently drifting center."""
    angles = [math.tau * i / STEPS for i in range(STEPS + 1)]
    drift = [f"{CX + 6*math.sin(a):.2f} {CY + 17*math.cos(a):.2f}" for a in angles]
    yield (f'<g id="solar-system" transform="translate({CX} {CY+17})">'
           + animate("translate", drift, duration=ROTATION / 2))
    yield flare(0, 0, "sun", 164, 153, .84)
    yield flare(0, 0, "sun", 203, 5)
    yield f'<g transform="rotate({TILT})">'
    for radius, *_ in PLANETS:
        yield (f'<ellipse rx="{radius}" ry="{radius*FLATTENING}" fill="none" '
               'stroke="#ffe9ce" stroke-width="1.1" stroke-dasharray="2 5" opacity=".58"/>')
    for front in (False, True):
        if front:
            yield '<g id="sun">' + animate("scale", [1, 1.07, 1], duration=3.6)
            yield '<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14.4s" repeatCount="indefinite"/>'
            rng = random.Random(42)
            for angle in range(0, 360, 10):
                yield (f'<path d="M-4 -25 Q0 -31 2 -{rng.randint(33, 46)} L3 -25Z" '
                       f'transform="rotate({angle})" fill="#ffad32" opacity=".46"/>')
            yield '</g>'
            yield flare(0, 0, "sun", 76, 76)
            yield '<circle r="26" fill="url(#sun-core)" stroke="#fff8bd" stroke-width="2"/></g>'
        for index in range(len(PLANETS)):
            yield from planet_half(index, front)
    yield '</g></g>'


def meteor_showers():
    """Scatter brief clusters across a long, reproducible SVG loop."""
    rng = random.Random(301)
    duration = 4 * ROTATION
    for burst in range(12):
        start = burst * PERIOD + rng.uniform(.1, 3.6)
        origin = rng.randint(400, 1250)
        angle = rng.randint(143, 159)
        for _ in range(rng.randint(3, 5)):
            delay = start + rng.uniform(0, 1.4)
            length = rng.randint(43, 104)
            travel = rng.randint(210, 440)
            life = rng.uniform(.88, 1.65)
            x = origin + rng.randint(-105, 105)
            y = rng.randint(106, 230)
            yield (f'<g transform="translate({x} {y}) rotate({angle})"><g class="comet" opacity="0">'
                   + animate("translate", ["0 0", f"{travel} 0", f"{travel} 0"],
                             [0, life, duration], duration, duration - delay)
                   + animate("opacity", [0, .93, .55, 0, 0],
                             [0, life*.3, life*.68, life, duration], duration, duration - delay)
                   + f'<path d="M-{length} 0 L0 -1.25 V1.25Z" fill="url(#trail)"/>'
                   + flare(0, 0, "ice", 12, 8)
                   + '<circle r="1.75" fill="white"/></g></g>')


def black_hole():
    """Draw the distant and near portions of a lensed accretion disk."""
    yield '<g id="black-hole" transform="translate(196 158) rotate(-16)">'
    yield flare(0, 0, "iris", 116, 85)
    yield flare(0, 0, "rose", 94, 25)
    yield """<defs>
      <linearGradient id="plasma">
        <stop stop-color="#906bff" stop-opacity="0"/><stop offset=".24" stop-color="#8ae4ff"/>
        <stop offset=".43" stop-color="#fff5ff"/><stop offset=".7" stop-color="#ffa1e0"/>
        <stop offset="1" stop-color="#e651ff" stop-opacity="0"/>
      </linearGradient></defs>
      <g stroke="url(#plasma)" fill="none">
        <path d="M-86 0 C-19 0 -36 -34 0 -34 S19 0 86 0" opacity=".36" stroke-width="3"/>
        <path d="M-86 0 C-18 0 -32 -28 0 -28 S18 0 86 0" stroke-width="3.6"/>
        <path d="M-83 1 C-24 1 -28 27 0 27 S24 1 83 1" opacity=".6" stroke-width="2"/>
        <circle r="23" fill="#02010b" stroke-width="2.8"/>
        <circle r="21.5" stroke="#fff4ed" stroke-width=".85"/>
      </g>"""
    for i in range(6):
        size = 51 + i * 7
        yield (f'<path d="M-{size} 0 Q0 {4+i*2} {size} 0" fill="none" stroke="url(#plasma)" '
               f'stroke-width="{2.5-i*.3:.1f}" opacity="{1-i*.12:.2f}" pathLength="100" '
               'stroke-dasharray="26 2 14 1 7 2 36 2 8 2">'
               + animate("stroke-dashoffset", [0, -100], duration=round(2.4 + i*.6, 1))
               + '</path>')
    yield flare(-30, 0, "ice", 32, 9, .72)
    yield '</g>'


def background():
    stars = [(67, 214, .9, "ice"), (362, 135, .9, "ice"), (934, 148, 1.1, "rose"),
             (1212, 223, .8, "rose"), (88, 658, 1.12, "ice"), (1222, 642, 1.25, "iris")]
    yield from sky(seed=35, stars=stars, horizon=False, drift=True)
    yield from meteor_showers()
    yield flare(CX, 715, "iris", 995, 146, .61)
    yield """<path d="M-5 743 Q640 628 1285 743 V895 H-5Z" fill="url(#horizon)" stroke="#beadff" stroke-width="2"/>
    <g stroke="#b092ff" fill="none" opacity=".34">
      <path d="M0 719 Q640 620 1280 719"/>
      <path d="M0 696 Q640 610 1280 696" stroke-dasharray="2 8"/>
    </g>"""
    rng = random.Random(35)
    yield from black_hole()
    x, y, tilt, tint = 1084, 165, 25, "rose"
    yield f'<g transform="translate({x} {y}) rotate({tilt}) scale(1 .45)">'
    yield flare(0, 0, tint, 99, 97, .84)
    yield '<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="43.2s" repeatCount="indefinite"/>'
    for i in range(230):
        radius = 73 * rng.random()**1.55
        a = i * math.pi + radius * .11 + rng.gauss(0, .24)
        yield (f'<circle cx="{radius*math.cos(a):.1f}" cy="{radius*math.sin(a):.1f}" '
               f'r="{rng.uniform(.6, 2):.1f}" fill="{COLORS[tint][0]}" opacity="{1-radius/88:.2f}"/>')
    yield '<circle r="6" fill="white"/></g></g>'

    # Reflect each orbit on a common surface above the planetary horizon.
    for (_, x, radius, tint), label in zip(LAYERS, ("INPUT", "HIDDEN 01", "HIDDEN 02", "HIDDEN 03", "OUTPUT")):
        px = round(project(x, 0, 0, 0)[0])
        pale, light, _, _ = COLORS[tint]
        yield f'<g transform="translate({px} 694)">'
        yield flare(0, 0, tint, 155, 42, .85)
        yield (f'<path d="M-48 0 L-88 {-300+radius//2} H88 L48 0Z" '
               f'fill="url(#{tint}Beam)" opacity=".45"/>')
        yield (f'<g fill="none" stroke="{light}"><ellipse rx="103" ry="17" opacity=".7"/>'
               '<ellipse rx="93" ry="14" stroke-dasharray="2 5"/>'
               '<ellipse rx="67" ry="10" opacity=".5"/></g>')
        yield flare(0, 0, tint, 72, 5)
        yield f'<text y="69" class="small" fill="{pale}">{label}</text></g>'


def materials():
    yield '<defs>'
    for i in range(len(LAYERS)-1):
        yield (f'<linearGradient id="bridge{i}"><stop stop-color="{COLORS[LAYERS[i][3]][1]}"/>'
               f'<stop offset="1" stop-color="{COLORS[LAYERS[i+1][3]][1]}"/></linearGradient>')
    yield """<radialGradient id="sun-core" cx=".45" cy=".43" r=".61">
        <stop stop-color="#fffef0"/><stop offset=".25" stop-color="#fff6c6"/>
        <stop offset=".57" stop-color="#ffcb52"/><stop offset=".8" stop-color="#ff8034"/>
        <stop offset=".96" stop-color="#ff671c"/><stop offset="1" stop-color="#ffbd45"/>
      </radialGradient></defs>"""


def flyby():
    """Keep the shuttle on a closed tangent-continuous course around the layers."""
    course = ("M640 120 C930 120 1230 79 1230 365 "
              "C1230 670 1150 699 640 699 "
              "C130 699 50 670 50 365 C50 79 350 120 640 120Z")
    yield f"""<defs>
      <linearGradient id="hull" x2="0" y2="1">
        <stop stop-color="#fff"/><stop offset=".38" stop-color="#f3f8ff"/>
        <stop offset=".7" stop-color="#c1cafa"/><stop offset="1" stop-color="#6350bd"/>
      </linearGradient>
      <linearGradient id="jet">
        <stop stop-color="#586aff" stop-opacity="0"/><stop offset=".62" stop-color="#00edff"/>
        <stop offset="1" stop-color="#fff"/>
      </linearGradient>
      <linearGradient id="fire">
        <stop stop-color="#ff4682" stop-opacity="0"/><stop offset=".7" stop-color="#ff8053"/>
        <stop offset="1" stop-color="#fff6a3"/>
      </linearGradient>
      <linearGradient id="canopy" x1=".2" x2=".6" y2="1">
        <stop stop-color="#fff"/><stop offset=".32" stop-color="#52faff"/>
        <stop offset=".68" stop-color="#168edd"/><stop offset="1" stop-color="#252876"/>
      </linearGradient>
      <g id="wing">
        <path d="M14 -4 L-17 -20 -23 -20 -15 -9 -19 -3Z"
              fill="url(#hull)" stroke="#d2ddff" stroke-width="1.4" stroke-linejoin="round"/>
        <path d="M-20 -18 L-12 -8 6 -5 -9 -12Z" fill="#6255b1"/>
        <path d="M-22 -20L-14 -19 -8 -14 -19 -16Z" fill="#ff587a"/>
        <path d="M-19 -20L12 -5" stroke="#f6ffff" stroke-width="2" stroke-dasharray="10 40">
          <animate attributeName="stroke-dashoffset" values="10;10;-35;-35" keyTimes="0;.43;.65;1"
                   dur="{ROTATION / 4}s" begin="-3.6s" repeatCount="indefinite"/>
        </path>
        <g transform="translate(-21 -6)">
          {flare(-4, 0, "ice", 17, 8)}
          <path d="M0 -3.5L-23 0 0 3.5Z" fill="url(#jet)">
            <animateTransform attributeName="transform" type="scale" values="1 1;.7 .85;1 1" dur=".3s" repeatCount="indefinite"/>
          </path>
          <path d="M0 -1.6L-12 0 0 1.6Z" fill="#efffff"/>
          <path d="M0 -3H9L12 3H0Z" fill="#4e5698" stroke="#a6ccff"/>
          <path d="M0 -3V3" stroke="#97ffff" stroke-width="2.4"/>
        </g>
      </g>
    </defs>
    <g id="shuttle">
      <animateMotion path="{course}" rotate="auto" dur="{ROTATION}s" begin="-19.8s" repeatCount="indefinite"/>
      <g transform="scale(.64)">
        <g>
          <animateTransform attributeName="transform" type="scale" dur="{ROTATION / 4}s" begin="-3.6s"
            values="1 1;1 1;1 .65;1 1;1 1" keyTimes="0;.32;.55;.8;1" repeatCount="indefinite"/>
          <use href="#wing"/><use href="#wing" transform="scale(1 -1)"/>
        </g>
        <path d="M-16 -5 Q0 -11 27 0 Q0 11 -16 5 L-11 0Z"
              fill="url(#hull)" stroke="#e6f3ff" stroke-width="1.2"/>
        <path d="M-7 0 Q-4 -10 14 0 Q-4 10 -7 0Z" fill="url(#canopy)" stroke="#222957" stroke-width="1.8"/>
        <path d="M-20 0 L-10 -3 -6 0 -10 3Z" fill="#ff637c"/>
      </g>
    </g>"""

    # Vary the size and phase of each rock. Trails follow the path tangent.
    for path, scale, phase in [
        ("M-70 374 Q107 105 470 101", .85, .9),
        ("M820 98 Q1168 133 1350 300", .68, 3.4),
        ("M1360 377 Q1260 706 839 659", 1, 6.2),
        ("M454 661 Q46 690 -70 450", .72, 8.9),
    ]:
        duration = ROTATION / 2
        yield (f'<g class="meteor"><animateMotion path="{path}" rotate="auto" '
               f'dur="{duration}s" begin="-{phase}s" repeatCount="indefinite"/>'
               + animate("opacity", [0, .94, 1, 0, 0], [0, 2, 6, 9, duration], duration, phase)
               + f'<g transform="scale({scale})">')
        yield f"""<path d="M-61 0L-2 -7V7Z M-46 -8L-18 -6 -27 -5Z M-37 9L-13 5 -19 8Z" fill="url(#fire)"/>
          {flare(0, 0, "sun", 24, 22)}
          <g>
            <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="3.6s" repeatCount="indefinite"/>
            <path d="M-8 -2L-4 -8 4 -7 9 -1 6 6 -1 9 -8 5Z" fill="#92505b" stroke="#ffcb89" stroke-width="1.6"/>
            <path d="M-8 -2L-4 -8 4 -7 9 -1 2 -3 -4 1Z" fill="#ffb576"/>
            <circle cx="2" cy="2" r="2.5" fill="#4f2845"/><circle cx="-4" cy="-2" r="1.6" fill="#71354a"/>
          </g></g></g>"""


def captions():
    yield """<g fill="#d6ccff">
      <text class="small" x="188" y="66">COSMIC OBSERVATORY</text>
      <text class="small" x="1092" y="66">5 LAYERS · 35 NODES</text>
      <text x="640" y="82" font-size="59" letter-spacing="-2" font-weight="700" fill="url(#title)">Neural Network</text>
      <path d="M316 60H401 M879 60H964" stroke="#a691fc" opacity=".55"/>
      <use href="#star" x="401" y="60"/><use href="#star" x="879" y="60"/>
      <text class="small" x="640" y="818">TANVI3001</text>
      <text class="small" x="151" y="818" fill="#acffff">FORWARD</text>
      <path d="M211 812H275 M266 805L275 812L266 819" fill="none" stroke="#acffff" stroke-width="2"/>
      <text class="small" x="1127" y="818" fill="#ffb6ef">BACKPROP</text>
      <path d="M1069 812H1005 M1014 805L1005 812L1014 819" fill="none" stroke="#ffb6ef" stroke-width="2"/>
    </g>"""


def build_svg():
    tracks = [[trajectory(i, j) for j in range(count)]
              for i, (count, *_) in enumerate(LAYERS)]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title-text description">',
        '<title id="title-text">Neural Network · Lê Tấn Vĩ · TanVi3001</title>',
        '<desc id="description">35 neurons orbit in five layers around a moving Sun, five planets and a moon. '
        'A shuttle triggers electric pulses beneath meteor showers and a small black hole. Cyan signals travel forward and pink gradients propagate back.</desc>',
        *definitions(COLORS), *materials(), '<g clip-path="url(#clip)">', *background(),
    ]
    for i in range(len(LAYERS)):
        parts.extend(hoop(i))
    for i in range(len(LAYERS) - 1):
        parts.extend(animated_links(i, tracks))
    parts.extend(solar_system())
    parts.extend(flyby())
    for i, layer in enumerate(tracks):
        parts.extend(neurons(i, layer))

    parts.extend(captions())
    parts.append(build_magical_border(WIDTH, HEIGHT, 24, firefly_dur=ROTATION))
    parts.append("</g>\n</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "neural-hero-3d.svg"
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {out} ({out.stat().st_size:,} bytes)")
