"""Render a responsive, self-contained profile dashboard from one GitHub snapshot."""

import math as m
import random
from html import escape

from generate_purple_theme import build_magical_border

ICONS = [
    "M3 18V4Q3 2 6 2H20V22H6Q3 22 3 19Q3 16 6 16H20M8 2V10L11 8L14 10V2",
    "M12 1L15 8L23 9L17 15L19 23L12 19L5 23L7 15L1 9L9 8Z",
    "M5 7V9Q5 12 12 12T19 9V7M12 12V17M5 1A3 3 0 1 1 4.99 1M19 1A3 3 0 1 1 18.99 1M12 17A3 3 0 1 1 11.99 17",
    "M9 3A4 4 0 1 1 8.99 3M1 21V19Q1 14 9 14T17 19V21M17 3Q24 7 17 11M19 14Q24 15 23 21",
]
COLORS = [
    "#ab83ff",
    "#f187ed",
    "#ffa35d",
    "#69e1ff",
    "#ffda66",
    "#ff7888",
    "#8595ff",
    "#72e5c0",
    "#eab2ff",
    "#8ec7ff",
]


def spin(sec, angle=360):
    return f'<animateTransform attributeName="transform" type="rotate" from="0" to="{angle}" dur="{sec}s" repeatCount="indefinite"/>'


def point(r, deg):
    a = m.radians(deg)
    return f"{m.cos(a) * r:.2f},{m.sin(a) * r:.2f}"


def arc(r, a, b):
    return f"M{point(r, a)} A{r} {r} 0 {int(b - a > 180)} 1 {point(r, b)}"


def build_dashboard(
    username: str, summary: dict, top_langs: list, streak: dict, *, mobile: bool = False
) -> str:
    width, height = (730, 1290) if mobile else (1200, 786)
    gx, gy = (185, 256) if mobile else (600, 241)
    lx, ly = (365, 836) if mobile else (211, 619)
    current = int(str(streak["current"]).replace(",", ""))
    best = int(str(streak["longest"]).replace(",", ""))
    record = current > 0 and current >= best
    rng = random.Random(45)
    s = [
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Performance dashboard for {escape(username)}">
    <defs>
    <linearGradient id="bg" x2=".35" y2="1"><stop stop-color="#160d30"/><stop offset=".48" stop-color="#09071c"/><stop offset="1" stop-color="#100926"/></linearGradient>
    <radialGradient id="mist"><stop stop-color="#732fc0" stop-opacity=".55"/><stop offset="1" stop-color="#501986" stop-opacity="0"/></radialGradient>
    <radialGradient id="sun"><stop stop-color="#ff853a" stop-opacity=".32"/><stop offset="1" stop-color="#f24292" stop-opacity="0"/></radialGradient>
    <linearGradient id="hot" x2=".7" y2="1"><stop stop-color="#ff6596"/><stop offset=".55" stop-color="#ff983e"/><stop offset="1" stop-color="#ffe899"/></linearGradient>
    <linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="24" x2="{width - 24}"><stop stop-color="#8055be" stop-opacity="0"/><stop offset=".5" stop-color="#a582ed"/><stop offset="1" stop-color="#8055be" stop-opacity="0"/></linearGradient>
    <filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="4"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    </defs>
    <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="22" fill="url(#bg)"/>
    <ellipse cx="{gx}" cy="{gy}" rx="340" ry="255" fill="url(#mist)"><animate attributeName="opacity" values=".68;1;.68" dur="9s" repeatCount="indefinite"/></ellipse>
    <ellipse cx="{lx}" cy="{ly}" rx="345" ry="212" fill="url(#mist)"><animate attributeName="opacity" values=".68;1;.68" dur="9s" repeatCount="indefinite"/></ellipse>'''
    ]
    add = s.append

    def txt(x, y, t, z=22, c="#faf8ff", w=600, a="start", mono=False, space=0):
        font = "Consolas,monospace" if mono else "Arial,sans-serif"
        add(
            f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}" font-family="{font}" letter-spacing="{space}">{escape(str(t))}</text>'
        )

    def tag(x, y, t, c="#c9b6ef", a="start"):
        txt(x, y, t, 16, c, 600, a, True, 1.1)

    def line(x, y, x2, col="#422c69", w=1):
        add(f'<path d="M{x} {y} H{x2}" stroke="{col}" stroke-width="{w}"/>')

    for i in range(160):
        x, y = rng.randint(24, width - 24), rng.randint(79, height - 30)
        if (x - gx) ** 2 + (y - gy) ** 2 < 185**2 or (x - lx) ** 2 + (
            y - ly
        ) ** 2 < 182**2:
            add(
                f'<circle cx="{x}" cy="{y}" r="{rng.choice([0.7, 1, 1.5])}" opacity="{rng.random() * 0.7 + 0.15:.2f}" fill="#e7d9ff"/>'
            )
    for i in range(2):
        add(
            f'<path d="M0 0 l-55 26" stroke="#ebdbff" stroke-linecap="round" opacity="0"><animateMotion path="M{gx + 220} {gy - 155} l-340 160" dur="13s" begin="-{i * 6}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.65;0;0" keyTimes="0;.025;.06;1" dur="13s" begin="-{i * 6}s" repeatCount="indefinite"/></path>'
        )
    txt(55, 56, "PERFORMANCE DASHBOARD", 30, w=800, space=1.2)
    tag(
        width - 57,
        53,
        username.upper() + ("" if mobile else "  /  GITHUB TELEMETRY"),
        a="end",
    )
    line(24, 81, width - 24, "url(#rule)")
    tag(46 if mobile else 60, 474 if mobile else 130, "GITHUB STATS", "#b8a2ff")
    stats = [
        ("Public Repositories", "repos", "#ae90ff"),
        ("Total Stars Earned", "stars", "#ffd180"),
        ("Total Forks", "forks", "#6ee9ff"),
        ("GitHub Followers", "followers", "#ff8dc7"),
    ]
    for i, (label, key, color) in enumerate(stats):
        x = 46 + 340 * (i % 2) if mobile else 60
        y = 525 + 60 * (i // 2) if mobile else 189 + i * 60
        right = x + (300 if mobile else 328)
        add(
            f'<path transform="translate({x} {y - 21})" d="{ICONS[i]}" stroke="{color}" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><animate attributeName="opacity" values=".65;1;.65" dur="3s" begin="-{i * 0.6}s" repeatCount="indefinite"/></path>'
        )
        txt(x + 42, y, label, 22, "#eee9ff")
        # A brief count-up uses a bounded number of discrete, non-overlapping frames.
        n = int(summary[key])
        frames = min(n, 12)
        for j in range(frames):
            add(
                f'<g opacity="0"><set attributeName="opacity" to="1" begin="{j / frames:.4f}s" dur="{1 / frames:.4f}s"/>'
            )
            txt(right, y, round(n * j / frames), 26, "#fff", 700, "end", True)
            add("</g>")
        add("<g>")
        if frames:
            add('<set attributeName="opacity" to="0" begin="0s" dur="1s"/>')
        txt(right, y, n, 26, "#fff", 700, "end", True)
        add("</g>")
        if i < (2 if mobile else 3):
            line(x, y + 20, right, "#392758")

    x = 385 if mobile else 839
    tag(x, 130, "CONTRIBUTION STREAK", "#b8a2ff")
    for i, (label, key) in enumerate(
        [("Total Contributions", "total"), ("Longest Streak", "longest")]
    ):
        y = 177 + 121 * i
        n = streak[key]
        txt(x, y, label, 22, "#eee9ff")
        txt(x - 2, y + 48, n, 45, "#fcf8ff" if not i else "#ffbe83", 800)
        if i:
            txt(
                x + 14 + 26 * len(str(n)),
                y + 47,
                "day" if best == 1 else "days",
                20,
                "#ffd8ae",
            )
        txt(x, y + 76, streak[key + "_range"], 17, "#bbaad9", 400, mono=True)
    line(x, 267, x + 302, "#392758")
    add(
        f'<g transform="translate({gx} {gy})"><circle r="131" fill="url(#sun)"/><circle r="99" fill="#140e2a" stroke="#6c448d"/><circle r="96" fill="url(#sun)"/>'
    )
    for a in range(0, 360, 3):
        add(
            f'<path d="M{point(132, a)} L{point(140 if a % 24 == 6 else 135, a)}" stroke="#c79dff" opacity=".6"/>'
        )
    # One arc per day for short streaks. For long records fill a partial last arc.
    segments = min(60, max(1, best, current))
    progress = current * segments / max(1, best, current)
    palette = ["#ff609f", "#ff7979", "#ff994f", "#ffbd60", "#ffe492"]
    step = 360 / segments
    gap = min(2, step / 10)
    for i in range(segments):
        start = -90 + i * step + gap
        span = step - 2 * gap
        add(
            f'<path d="{arc(116, start, start + span)}" fill="none" stroke="#513571" stroke-width="12"/>'
        )
        if progress > i:
            d = arc(116, start, start + span * min(1, progress - i))
            color = (
                "#ffcf61" if record else palette[round(4 * i / max(1, progress - 1))]
            )
            add(
                f'<path d="{d}" fill="none" stroke="{color}" stroke-width="12" filter="url(#glow)"/>'
            )
    if record:
        add(
            '<circle r="120" stroke="#ffe28c" fill="none"><animate attributeName="r" values="120;158" dur="2.5s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="2.5s" repeatCount="indefinite"/></circle>'
        )
    flame = "#ffd361" if record else ("url(#hot)" if current else "#826a9a")
    add(f'''<g>{spin(14)}<path d="{arc(146, -48, 0)}" fill="none" stroke="#d2beff" opacity=".7"/><circle cx="146" r="4" fill="white" filter="url(#glow)"/></g>
    <g transform="translate(0 -63)">
    <g filter="url(#glow)"><animateTransform attributeName="transform" type="scale" values="1 1;.95 1.12;1 1" dur="1.8s" repeatCount="indefinite"/>
    <path fill="{flame}" d="M-3 -22Q11 -15 8 -4Q13 -6 13 -11C24 4 14 19 0 19C-16 19 -22 4 -12 -9Q-12 -4 -8 -3Q0 -11 -3 -22Z"/>
    <path fill="#fff0a4" d="M0 -4Q-1 2 -5 6C-16 21 13 23 7 7Q6 4 0 -4Z"/></g></g>''')

    txt(0, 20, current, 74, "#fff", 800, "middle")
    tag(0, 46, "DAY" if current == 1 else "DAYS", "#ffd3a5", "middle")
    txt(0, 74, "Current Streak", 17, "#ede4ff", 600, "middle")
    tag(0, 172, streak["current_date"], "#cebde8", "middle")
    add("</g>")
    line(24, 619 if mobile else 437, width - 24, "url(#rule)")
    txt(
        48 if mobile else 57,
        670 if mobile else 487,
        "TOP 10 MOST USED LANGUAGES",
        24,
        w=800,
        space=0.8,
    )
    tag(width - 48, 668 if mobile else 485, "PUBLIC REPOS", a="end")
    add(
        f'<g transform="translate({lx} {ly})"><g transform="scale(1 .76)"><ellipse rx="163" ry="163" fill="none" stroke="#7659a8" stroke-dasharray="3 7"/>'
    )
    # Leave the share outside the top ten visible as a dark track.
    langs = top_langs[:10]
    period = max(1, len(langs)) * 3
    add(
        '<defs><g id="slices" fill="none" stroke-width="43"><circle r="121" stroke="#382558"/>'
    )
    angle = -85
    for (_, _, pct), color in zip(langs, COLORS):
        end = angle + pct * 3.6
        gap = min((end - angle) * 0.2, 0.65)
        if end > angle:
            add(f'<path d="{arc(121, angle + gap, end - gap)}" stroke="{color}"/>')
        angle = end
    add("</g></defs>")
    for depth in (21, 0):
        add(
            f'<g transform="translate(0 {depth})" opacity="{0.44 if depth else 1}"><g>{spin(period)}<use href="#slices"/></g></g>'
        )
    add(
        f'<g>{spin(19, -360)}<circle cx="163" r="5" fill="#fff" filter="url(#glow)"/></g></g>'
    )
    if not langs:
        txt(0, 5, "No data", 22, a="middle")
    for i, (name, _, pct) in enumerate(langs):
        # Keep the legend static while the center label cycles every three seconds.
        visible = ";".join("1" if j == i else "0" for j in range(len(langs)))
        add(
            f'<g opacity="{int(i == 0)}"><animate attributeName="opacity" values="{visible}" calcMode="discrete" dur="{period}s" repeatCount="indefinite"/>'
        )
        txt(0, 5, f"{pct:.2f}%", 32, "#fff", 800, "middle")
        txt(0, 33, name, min(20, 270 / max(1, len(name))), COLORS[i], 600, "middle")
        add("</g>")
    add("</g>")
    for i, (name, _, pct) in enumerate(langs):
        x = 44 + i // 5 * 342 if mobile else 411 + i // 5 * 390
        y = 1020 + i % 5 * 51 if mobile else 539 + i % 5 * 48
        right = x + (304 if mobile else 338)
        color = COLORS[i]
        add(f'<circle cx="{x}" cy="{y - 7}" r="5.4" fill="{color}"/>')
        txt(x + 16, y, name, min(21, 345 / max(1, len(name))))
        txt(right, y, f"{pct:.2f}%", 20, "#f3edff", 600, "end", True)
        line(x + 16, y + 12, right, "#33254f", 4)
        line(x + 16, y + 12, x + 16 + (right - x - 16) * pct / 100, color, 4)
    add(build_magical_border(width, height, 22, corner_scale=0.83))
    add("</svg>")
    return "\n".join(row.rstrip() for row in "\n".join(s).splitlines())
