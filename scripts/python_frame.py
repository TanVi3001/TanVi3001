"""Draw a continuous scale-covered python around the neural network banner."""

from __future__ import annotations

import math
import random

from cosmic_svg import PERIOD, animate

# The existing observatory is 1280 x 860. The outer margin holds the coils.
X, Y, WIDTH, HEIGHT = -56, -62, 1392, 980
VIEWBOX = f"{X} {Y} {WIDTH} {HEIGHT}"

# Cubic segments, from the tapered tip of the tail to the back of the skull.
SPINE = [
    (320, 100),
    (258, 161, 183, 100, 215, 47),
    (260, -23, 136, -54, 44, -22),
    (-52, 11, 22, 127, -10, 226),
    (-47, 341, 28, 377, -3, 498),
    (-31, 606, 20, 645, -10, 754),
    (-45, 882, 33, 896, 164, 877),
    (311, 841, 344, 901, 486, 877),
    (620, 854, 669, 894, 805, 881),
    (952, 867, 965, 849, 1117, 879),
    (1228, 889, 1324, 882, 1295, 757),
    (1269, 644, 1319, 637, 1292, 487),
    (1268, 354, 1317, 365, 1291, 208),
    (1277, 118, 1336, -38, 1195, -23),
    (1075, -10, 1032, -4, 891, -23),
    (796, -36, 734, -1, 613, -13),
    (468, -27, 419, -33, 281, -9),
    (192, 6, 31, -19, 78, 77),
]


def stations():
    """Resample the spline at equal arc lengths, independent of control spacing."""
    prev = SPINE[0]
    path = [prev]
    distance = 0
    for x1, y1, x2, y2, x3, y3 in SPINE[1:]:
        x0, y0 = prev
        for step in range(1, 121):
            t = step / 120
            u = 1 - t
            p = (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3,
                 u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)
            distance += math.dist(p, prev)
            if distance >= 7.2:
                path.append(p)
                distance -= 7.2
            prev = p
    return path


def materials():
    yield """<defs>
    <linearGradient id="hide" x2="0" y2="1">
      <stop stop-color="#8e4ec7"/><stop offset=".12" stop-color="#100624"/>
      <stop offset=".34" stop-color="#281143"/><stop offset=".64" stop-color="#47236a"/>
      <stop offset=".88" stop-color="#100725"/><stop offset="1" stop-color="#cf7dff"/>
    </linearGradient>
    <radialGradient id="venom">
      <stop stop-color="#ff1239"/><stop offset=".28" stop-color="#f30036" stop-opacity=".6"/>
      <stop offset="1" stop-color="#ab003d" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="skull" cx=".43" cy=".23" r=".7">
      <stop stop-color="#8558ca"/><stop offset=".44" stop-color="#382061"/>
      <stop offset=".77" stop-color="#190b35"/><stop offset="1" stop-color="#080316"/>
    </radialGradient>
    <linearGradient id="brow" x1="0" y1="0" x2=".35" y2="1">
      <stop stop-color="#ece0ff"/><stop offset=".16" stop-color="#aa82ff"/>
      <stop offset=".43" stop-color="#6941a4"/><stop offset=".85" stop-color="#261139"/>
      <stop offset="1" stop-color="#ed377c"/>
    </linearGradient>
    <linearGradient id="fang">
      <stop stop-color="#7a4481"/><stop offset=".3" stop-color="#d7c8fc"/>
      <stop offset=".65" stop-color="#fffcef"/><stop offset=".94" stop-color="#fff"/>
      <stop offset="1" stop-color="#d891cd"/>
    </linearGradient>
    <radialGradient id="iris-red">
      <stop stop-color="#fff694"/><stop offset=".4" stop-color="#ff933a"/>
      <stop offset=".7" stop-color="#ff261a"/><stop offset="1" stop-color="#900020"/>
    </radialGradient>
    <linearGradient id="gums" x2="0" y2="1">
      <stop stop-color="#ff509a"/><stop offset=".3" stop-color="#700128"/>
      <stop offset=".66" stop-color="#250415"/><stop offset="1" stop-color="#c8064a"/>
    </linearGradient>
    <linearGradient id="tongue">
      <stop stop-color="#87001f"/><stop offset=".58" stop-color="#ff134a"/>
      <stop offset="1" stop-color="#ff69b0"/>
    </linearGradient>"""
    # Light from the upper rim and a red reflection along the inner edge.
    for i, (rim, face, shade) in enumerate([
        ("#9957ed", "#52229b", "#0d0726"),
        ("#65449f", "#311858", "#080419"),
        ("#40316c", "#180e34", "#030112"),
        ("#aa6ee0", "#4f2372", "#13091f"),
        ("#ffd4f1", "#ef3881", "#371042"),
        ("#d4adff", "#9864da", "#261243"),
        ("#906ec8", "#483474", "#110c29"),
        ("#fff1ff", "#ccb0ff", "#412674"),
    ]):
        yield f"""<linearGradient id="enamel{i}" x1=".3" x2=".72" y2="1">
          <stop stop-color="{rim}"/><stop offset=".23" stop-color="{face}"/>
          <stop offset=".8" stop-color="{shade}"/><stop offset="1" stop-color="{face}"/>
        </linearGradient>
        <path id="scale{i}" d="M-6.8 0 Q-3 -4.9 3 -4.4 L9 0 3 4.4 Q-3 4.9 -6.8 0Z"
          fill="url(#enamel{i})" stroke="#080319" stroke-width=".75"/>"""
    # Interlocked rows form irregular reticulated saddles across the spine.
    for i in range(24):
        yield f'<g id="row{i}"><rect x="-5" y="-28" width="14" height="56" fill="url(#hide)"/>'
        for j in range(-5, 6):
            y = 27 * math.sin(j * .28)
            height = .98 * math.cos(j * .28) + .09
            wave = (i + (j % 2) * .5 + .7 * math.sin(i)) % 12
            d = abs(wave - 6) + abs(j) * 1.4
            if d < 3.6:
                color = 6 if j < 0 else 1
            elif d < 5.2:
                color = 7 if j < 0 else (5 if j < 2 else 4)
            elif d < 7 or abs(j) == 4:
                color = 2
            else:
                color = 0 if j < 0 else 3
            if j == -5:
                color = 7
            elif j == 5:
                color = 4
            yield (f'<use href="#scale{color}" '
                   f'transform="translate({3.6*(j%2)} {y:.2f}) scale(1 {height:.2f})"/>')
        yield '</g>'
    yield '</defs>'


def body():
    points = stations()
    rng = random.Random(102)
    widths = []
    for i in range(len(points)):
        taper = min(1, .04 + (i / 115)**.79)
        widths.append(taper * (.91 + .08 * math.sin(i / 24) + .045 * math.sin(i / 7)))
    # Project each row onto the local tangent so the markings follow the bends.
    left, right, rows = [], [], []
    for i, (x, y) in enumerate(points):
        a = points[max(0, i-2)]
        b = points[min(i+2, len(points)-1)]
        angle = math.atan2(b[1]-a[1], b[0]-a[0])
        dx = math.sin(angle) * widths[i] * 28
        dy = math.cos(angle) * widths[i] * 28
        left.append(f"{x+dx:.1f},{y-dy:.1f}")
        right.append(f"{x-dx:.1f},{y+dy:.1f}")
        rows.append(f'<use href="#row{i%24}" opacity="{rng.uniform(.88,1):.2f}" '
                    f'transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(angle):.1f}) '
                    f'scale(1 {widths[i]:.3f})"/>')
    # Draw the tail first. The neck crosses over it at the top left.
    # A static SVG paint server lets the browser reuse the scales while
    # the head, rim lighting and network animate independently.
    yield (f'<defs><pattern id="python-body" width="{WIDTH}" height="{HEIGHT}" '
           f'patternUnits="userSpaceOnUse"><g transform="translate({-X} {-Y})">')
    for section in (slice(None, 80), slice(80, None)):
        inner, outer = left[section], right[section]
        outline = ' '.join(inner + outer[::-1])
        yield f'<polygon points="{outline}" fill="#0b041a" stroke="#01010b" stroke-width="8"/>'
        yield from rows[section]
        yield f'<polyline points="{" ".join(inner)}" fill="none" stroke="#b792ff" stroke-width="1.2"/>'
        yield f'<polyline points="{" ".join(outer)}" fill="none" stroke="#e3448e" stroke-width="1"/>'
    yield ('</g></pattern></defs>'
           f'<rect transform="translate({X} {Y})" width="{WIDTH}" height="{HEIGHT}" fill="url(#python-body)"/>')
    yield ('<path fill="none" stroke="#f0d7ff" stroke-width="2.5" pathLength="1000" '
           f'd="M{" L".join(left[80:])}" stroke-linecap="round" stroke-dasharray="12 238">'
           + animate("stroke-dashoffset", [0, 1000], duration=PERIOD*4) + '</path>')


def head():
    """One half of the skull is reflected across the bridge of the snout."""
    yield """<defs>
    <pattern id="temple" patternUnits="userSpaceOnUse" width="11" height="10">
      <path d="M0 0L5.5 5 11 0M0 5L5.5 10 11 5" stroke="#b388ef" stroke-width=".95" fill="none"/>
      <path d="M0 1L5.5 6 11 1M0 6L5.5 11 11 6" stroke="#050116" stroke-width="1.4" fill="none"/>
    </pattern>
    <g id="cheek" stroke-linejoin="round">
      <!-- Hinge, cheek plates and the scales lining the upper lip. -->
      <path d="M21 -59 Q81 -47 76 -4 Q74 14 50 44 L27 32 13 6Z"
            fill="url(#skull)" stroke="#b388ed" stroke-width="1.4"/>
      <path d="M22 -58 Q68 -48 74 -13 L48 -32 26 -35Z" fill="url(#temple)" opacity=".7"/>
      <path d="M32 -52 Q64 -45 71 -18 L59 -32 46 -36Z" fill="#150728"/>
      <path d="M45 -42 L62 -35 73 -16 68 -8 59 -25Z" fill="url(#brow)"/>
      <path d="M50 6 Q74 -3 72 -19 Q84 8 48 46 L32 35Z"
            fill="#1e0d36" stroke="#0a0418" stroke-width="2"/>
      <path d="M49 8 L62 2 76 -12 72 2 56 16 40 20Z
               M47 21 L61 14 71 7 64 21 48 30 39 29Z
               M40 31 L57 28 64 23 54 39 44 43 35 38Z"
            fill="url(#brow)" stroke="#10051e" stroke-width="1.1"/>
      <path d="M71 -6 L63 3 56 7 M67 14 L57 22 47 24 M59 31 L53 36 45 38"
            fill="none" stroke="#d4acff" stroke-width="1.35"/>
      <path d="M19 4 Q15 -19 53 -26 Q61 -9 52 2 Q38 14 25 12Z"
            stroke="#090216" stroke-width="5" fill="#09010e"/>
      <ellipse cx="37" cy="-6" rx="43" ry="33" fill="url(#venom)">
        <animate attributeName="opacity" values=".62;1;.62" dur="2.4s" repeatCount="indefinite"/>
      </ellipse>
      <!-- Recessed eyes with a vertical slit and two specular highlights. -->
      <path d="M20 1 Q31 -16 54 -18 Q52 6 31 6 Q24 6 20 1Z"
            fill="url(#iris-red)" stroke="#ff3559" stroke-width="1.6"/>
      <path d="M38 -14 Q44 -6 36 5 Q32 -4 38 -14" fill="#09000d"/>
      <path d="M22 1 Q36 -15 52 -17" fill="none" stroke="#fff689" stroke-width="1.9"/>
      <circle cx="42" cy="-10" r="2.35" fill="white"/><circle cx="31" cy="1" r="1" fill="#fff8bf"/>
      <path d="M11 -3 Q30 -30 61 -30 Q49 -26 53 -19 Q35 -17 19 3 L11 6Z"
            fill="url(#brow)" stroke="#120827" stroke-width="1.7"/>
      <path d="M15 -5 Q38 -29 60 -30 Q44 -29 27 -18Z" fill="#ded5ff"/>
      <path d="M12 -7 L18 -24 35 -41 53 -32 34 -28Z" fill="url(#skull)" stroke="#130724"/>
      <path d="M20 -22 L35 -38 47 -33 33 -32Z" fill="#bca6ee"/>
      <path d="M22 7 Q36 15 56 2 L43 16 29 19 21 13Z" fill="#592461"/>
      <path d="M25 8 Q37 14 55 3" stroke="#fa588e" stroke-width="1.4" fill="none"/>
      <path d="M15 4 L29 15 42 18 49 37 36 37 21 25Z" fill="url(#skull)" stroke="#16061e"/>
      <path d="M22 13 L33 18 38 26 26 21Z M36 19 L44 21 49 30 39 27Z"
            fill="url(#brow)"/>
    </g>
    <g id="tooth">
      <path d="M24 32 Q31 23 41 32 Q46 58 25 84 Q31 63 24 32Z"
            fill="url(#fang)" stroke="#260725" stroke-width="1.6"/>
      <path d="M36 34 Q40 54 29 76 Q45 53 39 34Z" fill="white"/>
      <path d="M26 37 Q29 48 28 55 L30 45 31 34Z" fill="#bc628d"/>
      <path d="M12 28 L20 30 18 44 Q13 38 12 28 M4 27 L11 28 9 39Z"
            fill="url(#fang)" stroke="#501037" stroke-width=".9"/>
      <path d="M38 48 L47 42 42 58 39 58 M36 64 L41 62 36 71Z" fill="#f0c3de"/>
    </g>
    <g id="lip">
      <path d="M0 17 Q25 14 49 31 L48 42 Q23 29 0 33Z" fill="url(#brow)" stroke="#1b052b"/>
      <path d="M4 16 L10 25 10 32 M18 19 L23 25 23 34 M30 23 L35 28 36 37 M43 28 L45 40"
            stroke="#100522" stroke-width="1.7" fill="none"/>
      <path d="M4 33 Q13 21 22 32 L37 35 44 39" fill="none" stroke="#efadf0" stroke-width="1.2"/>
      <path d="M26 26 Q32 23 32 31 Q27 31 26 26 M37 30 L42 32 42 36 38 34Z" fill="#120622"/>
    </g>
    </defs>
    <g transform="translate(96 105) rotate(-24)">
      <g id="python-head">
        <animateTransform attributeName="transform" type="rotate" values="-2 0 -62;2.6 0 -62;-2 0 -62"
          keySplines=".42 0 .58 1;.42 0 .58 1" calcMode="spline" dur="7.2s" repeatCount="indefinite"/>
        <ellipse cy="16" rx="113" ry="126" fill="url(#venom)" opacity=".42"/>
        <path d="M-52 13 Q-51 75 -30 97 Q0 114 30 97 Q51 75 52 13Z"
              fill="url(#skull)" stroke="#bd72ed" stroke-width="2"/>
        <path d="M-47 23 Q-46 71 -27 91 Q0 106 27 91 Q46 71 47 23Z"
              fill="url(#gums)" stroke="#1c061b" stroke-width="2"/>
        <path d="M-40 27 Q-37 72 -22 86 Q0 95 22 86 Q37 72 40 27Z" fill="#0b010d"/>
        <path d="M-28 77 Q-23 58 0 62 Q23 58 28 77 L19 88 Q0 79 -19 88Z" fill="url(#gums)"/>
        <path d="M-28 90 L-29 76 -21 92 -20 81 -13 94 M28 90 L29 76 21 92 20 81 13 94" fill="url(#fang)"/>
        <path d="M-27 95 Q0 108 27 95" stroke="#d78ace" stroke-width="2" fill="none"/>
        <g transform="translate(0 76) scale(1 .66)">
          <g id="fork">
            <animateTransform attributeName="transform" type="scale"
              values="1 .70;1 .85;1 .52;1 1;1 .74;1 1;1 .43;1 .5;1 .70"
              keyTimes="0;.29;.52;.57;.61;.65;.71;.9;1" dur="3.6s" repeatCount="indefinite"/>
            <path d="M-8 -2 C-10 17 11 21 5 45 Q2 59 -15 74 Q1 68 8 54 Q17 59 16 83 Q27 62 13 45 C17 24 3 13 8 -2 Q0 -8 -8 -2Z"
                  fill="url(#tongue)" stroke="#760923" stroke-width=".8"/>
            <path d="M-4 1 C-3 14 13 30 9 45" stroke="#ff7aab" stroke-width="1.7" fill="none"/>
          </g>
        </g>
        <path d="M-25 80 Q-23 88 -26 97 M26 80 Q24 88 25 92" fill="none"
              stroke="#ffd6f1" stroke-width=".95" opacity=".7"/>
        <path d="M-26 92 Q-21 101 -26 101 Q-30 100 -26 92" fill="#ffb6e1"/>
        <use href="#tooth"/><use href="#tooth" transform="scale(-1 1)"/>
        <path d="M0 -72 Q56 -71 72 -23 L51 24 33 26 0 19 -33 26 -51 24 -72 -23 Q-56 -71 0 -72Z"
              fill="url(#skull)" stroke="#c39afb" stroke-width="2"/>
        <use href="#cheek"/><use href="#cheek" transform="scale(-1 1)"/>
        <use href="#lip"/><use href="#lip" transform="scale(-1 1)"/>
        <path d="M0 29 Q-25 29 -26 15 L-12 -9 -24 -26 -20 -52 0 -61 20 -52 24 -26 12 -9 26 15 Q25 29 0 29Z"
              fill="url(#skull)" stroke="#25123a"/>
        <path d="M0 -64 L-18 -54 -15 -41 0 -27 15 -41 18 -54Z M0 -23 L-12 -34 -9 -14 0 -7 9 -14 12 -34Z"
              fill="url(#brow)" stroke="#201033" stroke-width="1.4"/>
        <path d="M-15 -50 L0 -58 15 -50 0 -34Z M-7 -25 L0 -18 7 -25 0 -10Z" fill="#261343"/>
        <path d="M0 -56 L12 -49 0 -36 -12 -49Z" fill="url(#temple)" opacity=".75"/>
        <path d="M-15 -60 Q0 -67 15 -60 L0 -65Z" fill="#c9acff"/>
        <path d="M-25 -50 L-42 -54 -46 -44 -29 -39Z M25 -50 L42 -54 46 -44 29 -39Z"
              fill="url(#brow)" stroke="#24103e"/>
        <path d="M-21 16 Q-18 1 -6 1 L0 8 6 1 Q18 1 21 16 L11 24 0 23 -11 24Z"
              fill="url(#brow)" stroke="#1a092d"/>
        <path d="M-17 8 Q-10 6 -7 18 Q-20 17 -17 8 M17 8 Q10 6 7 18 Q20 17 17 8" fill="#0a0210"/>
        <path d="M-18 13 Q-18 19 -8 19 M18 13 Q18 19 8 19" fill="none" stroke="#efb2e6"/>
        <path d="M0 9 V21" stroke="#180d2b" stroke-width="1.8"/>
      </g>
    </g>"""
