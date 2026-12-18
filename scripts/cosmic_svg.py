"""Shared SVG scene, lighting and timing for the profile's cosmic banners."""

import random

WIDTH, HEIGHT = 1280, 860
PERIOD = 7.2
# Highlight, light, midtone and shadow of each sphere.
PALETTE = {
    "ice": ("#bcffff", "#55edff", "#168aff", "#0a2068"),
    "iris": ("#f4e2ff", "#c499ff", "#8840ff", "#300973"),
    "rose": ("#ffe0fb", "#ff8de9", "#e030b2", "#600852"),
    "sun": ("#fffde1", "#ffdb81", "#ff883d", "#ac3060"),
}


def animate(attr, values, times=None, duration=PERIOD, phase=0):
    """Keep the base value on the element as a fallback for static renderers."""
    timing = ""
    if times:
        timing = ' keyTimes="' + ";".join(f"{t / duration:.5f}" for t in times) + '"'
    if attr in ("translate", "scale"):
        tag = f'animateTransform attributeName="transform" type="{attr}"'
    else:
        tag = f'animate attributeName="{attr}"'
    return (f'<{tag} values="{";".join(map(str, values))}"{timing} '
            f'dur="{duration}s" begin="{-phase}s" repeatCount="indefinite"/>')


def definitions(palette=PALETTE):
    yield """<defs>
    <radialGradient id="sky" r="72%">
      <stop stop-color="#19103f"/><stop offset=".65" stop-color="#080721"/>
      <stop offset="1" stop-color="#030313"/>
    </radialGradient>
    <linearGradient id="title" x2="0" y2="1">
      <stop stop-color="white"/><stop offset=".46" stop-color="#faf4ff"/>
      <stop offset="1" stop-color="#af96ff"/>
    </linearGradient>
    <linearGradient id="horizon" x2="0" y2="1">
      <stop stop-color="#8544dc"/><stop offset=".02" stop-color="#472699"/>
      <stop offset=".12" stop-color="#1a1051"/><stop offset=".38" stop-color="#0b0826"/>
      <stop offset="1" stop-color="#050418"/>
    </linearGradient>
    <linearGradient id="trail">
      <stop stop-color="#9580ff" stop-opacity="0"/><stop offset="1" stop-color="#fcf6ff"/>
    </linearGradient>
    <path id="star" d="M0 -12 Q1 -1 9 0 Q1 1 0 12 Q-1 1 -9 0 Q-1 -1 0 -12"/>
    <clipPath id="clip"><rect width="1280" height="860" rx="24"/></clipPath>
    <style>
      text {font-family:Arial,"Liberation Sans",sans-serif; text-anchor:middle}
      .small {font:600 16px ui-monospace,Consolas,"Liberation Mono",monospace;letter-spacing:2px}
      .math {font:italic 30px Georgia,"Liberation Serif",serif}
    </style>"""
    for name, (pale, light, mid, dark) in palette.items():
        yield f"""<radialGradient id="{name}Ball" cx=".32" cy=".23" r=".8">
          <stop stop-color="white"/><stop offset=".18" stop-color="{pale}"/>
          <stop offset=".42" stop-color="{light}"/><stop offset=".77" stop-color="{mid}"/>
          <stop offset="1" stop-color="{dark}"/>
        </radialGradient>
        <radialGradient id="{name}Glow">
          <stop stop-color="{light}"/><stop offset=".24" stop-color="{mid}" stop-opacity=".65"/>
          <stop offset=".6" stop-color="{mid}" stop-opacity=".18"/>
          <stop offset="1" stop-color="{mid}" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="{name}Beam" x2="0" y2="1">
          <stop stop-color="{light}" stop-opacity="0"/>
          <stop offset="1" stop-color="{light}" stop-opacity=".32"/>
        </linearGradient>
        <g id="{name}Node">
          <circle r="42" fill="url(#{name}Glow)" opacity=".8"/>
          <circle r="10" fill="url(#{name}Ball)" stroke="{pale}" stroke-width="1.1"/>
          <path d="M-8 1 A8 8 0 0 0 7 4" fill="none" stroke="{light}" opacity=".8"/>
        </g>"""
    yield "</defs>"


def flare(x, y, tint, w, h, opacity=1):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" '
            f'fill="url(#{tint}Glow)" opacity="{opacity}"/>')


def sky(*, seed=3001, stars=None, horizon=True, drift=False):
    rng = random.Random(seed)
    yield '<rect width="1280" height="860" fill="url(#sky)"/>'
    # A band of nebulae and a denser star field across the ecliptic.
    for i in range(45):
        if drift and i % 15 == 0:
            # Three cloud banks move at different depths, independently of the stars.
            yield '<g class="nebula">'
            yield animate("translate", ["-66 14", "0 -14", "66 -14", "0 14", "-66 14"],
                          duration=(24, 36, 48)[i // 15], phase=i)
        x = rng.randint(0, WIDTH)
        y = round(502 - .28 * x + rng.gauss(0, 49))
        tint = rng.choice(["iris", "iris", "rose" if x > 650 else "ice"])
        yield (f'<g transform="translate({x} {y}) rotate(-18)">'
               + flare(0, 0, tint, rng.randint(145, 420), rng.randint(44, 157), .12) + '</g>')
        if drift and i % 15 == 14:
            yield '</g>'
    colors = ("#d7caff", "#ffffff", "#9adfff", "#ffddf7")
    for i in range(8):
        yield f'<g fill="{colors[i % len(colors)]}">'
        yield animate("opacity", [.18, .85, .18], duration=3.6, phase=i * .45)
        for _ in range(74):
            x = rng.randint(12, 1268)
            y = rng.randint(14, 785) if i < 5 else round(502 - .28 * x + rng.gauss(0, 54))
            r = rng.choice([.55, .75, .8, 1, 1.3, 1.6]) if i < 5 else .7
            yield f'<circle cx="{x}" cy="{y}" r="{r}"/>'
        yield '</g>'
    if stars is None:
        stars = [(92, 196, 1.4, "ice"), (378, 126, .8, "iris"),
                 (444, 325, .72, "iris"), (879, 156, 1, "rose"),
                 (1199, 266, 1.18, "rose"), (97, 684, .8, "ice"),
                 (867, 568, .78, "iris"), (1239, 408, .56, "sun")]
    for x, y, size, tint in stars:
        yield (f'<g transform="translate({x} {y}) scale({size})" fill="#fff">'
               + animate("opacity", [.42, 1, .42], duration=PERIOD / 2)
               + flare(0, 0, tint, 26, 26) + '<use href="#star"/></g>')
    for x, y, delay in [(480, 78, 0), (1230, 86, 3.6)]:
        yield (f'<g transform="translate({x} {y}) rotate(155)"><g opacity="0">'
               + animate("translate", ["0 0", "420 0", "420 0"], [0, 1.7, PERIOD], phase=delay)
               + animate("opacity", [0, .9, 0, 0], [0, .6, 1.7, PERIOD], phase=delay)
               + '<path d="M-120 0 L0 -1.4 V1.4Z" fill="url(#trail)"/>'
               '<circle r="1.8" fill="white"/></g></g>')
    if not horizon:
        return
    yield flare(640, 725, "iris", 970, 168, .7)
    yield flare(640, 700, "rose", 512, 80, .42)
    yield """<path d="M-5 811 Q640 609 1285 811 V930 H-5Z" fill="url(#horizon)" stroke="#cdb6ff" stroke-width="2"/>
    <g stroke="#a68cff" opacity=".35" fill="none">
      <path d="M0 785 Q640 600 1280 785"/>
      <path d="M0 763 Q640 594 1280 763" stroke-dasharray="2 8"/>
    </g>"""
