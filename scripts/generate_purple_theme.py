"""Generate cohesive purple cosmic SVG cards, dividers, and section headers."""

from __future__ import annotations

from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def write_svg(name: str, content: str) -> None:
    path = ASSETS_DIR / name
    path.write_text(content, encoding="utf-8")
    print(f"Generated {path.name} ({path.stat().st_size:,} bytes)")


def build_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="img" aria-label="Purple cosmic divider">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0"/>
      <stop offset="22%" stop-color="#7c3aed" stop-opacity=".65"/>
      <stop offset="50%" stop-color="#e879f9" stop-opacity="1"/>
      <stop offset="78%" stop-color="#7c3aed" stop-opacity=".65"/>
      <stop offset="100%" stop-color="#8b5cf6" stop-opacity="0"/>
    </linearGradient>
    <filter id="divGlow" x="-20%" y="-200%" width="140%" height="500%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <line x1="20" y1="14" x2="1180" y2="14" stroke="url(#divGrad)" stroke-width="1.8" filter="url(#divGlow)"/>
  <circle cx="360" cy="14" r="2.2" fill="#c4b5fd" opacity=".8"/>
  <circle cx="840" cy="14" r="2.2" fill="#c4b5fd" opacity=".8"/>
  <path d="M600 4 L602 12 L610 14 L602 16 L600 24 L598 16 L590 14 L598 12 Z" fill="#f5d0fe" filter="url(#divGlow)"/>
</svg>"""


def build_section_header(title: str, subtitle: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="58" viewBox="0 0 1200 58" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="hdrBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#14092b"/>
      <stop offset="50%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#14092b"/>
    </linearGradient>
    <linearGradient id="hdrStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c3aed"/>
      <stop offset="50%" stop-color="#e879f9"/>
      <stop offset="100%" stop-color="#7c3aed"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="1196" height="54" rx="14" fill="url(#hdrBg)" stroke="url(#hdrStroke)" stroke-width="1.8"/>
  <path d="M 16 26 L 16 12 L 30 12" fill="none" stroke="#c4b5fd" stroke-width="1.5" opacity=".75"/>
  <path d="M 1170 12 L 1184 12 L 1184 26" fill="none" stroke="#c4b5fd" stroke-width="1.5" opacity=".75"/>
  <path d="M 16 32 L 16 46 L 30 46" fill="none" stroke="#c4b5fd" stroke-width="1.5" opacity=".75"/>
  <path d="M 1170 46 L 1184 46 L 1184 32" fill="none" stroke="#c4b5fd" stroke-width="1.5" opacity=".75"/>
  <text x="42" y="36" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="21" font-weight="700" fill="#f5f3ff" letter-spacing="1.2">{title}</text>
  <text x="1158" y="34" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="12" fill="#c4b5fd" opacity=".85" letter-spacing="1.1">{subtitle}</text>
</svg>"""


def build_about_card() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="About Me — Lê Tấn Vĩ">
  <defs>
    <radialGradient id="cardBg" cx="25%" cy="30%" r="85%">
      <stop offset="0%" stop-color="#190b38"/>
      <stop offset="55%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#060310"/>
    </radialGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#a855f7"/>
      <stop offset="50%" stop-color="#7c3aed"/>
      <stop offset="100%" stop-color="#e879f9"/>
    </linearGradient>
    <radialGradient id="orbGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#a855f7" stop-opacity=".35"/>
      <stop offset="100%" stop-color="#060310" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="2" y="2" width="1196" height="312" rx="18" fill="url(#cardBg)" stroke="url(#borderGrad)" stroke-width="2"/>
  <ellipse cx="1030" cy="158" rx="180" ry="130" fill="url(#orbGlow)"/>
  <!-- Corner Reticles -->
  <path d="M 18 42 L 18 18 L 42 18" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <path d="M 1158 18 L 1182 18 L 1182 42" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <path d="M 18 274 L 18 298 L 42 298" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <path d="M 1158 298 L 1182 298 L 1182 274" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <!-- Decorative Stars -->
  <circle cx="960" cy="64" r="1.6" fill="#e9d5ff" opacity=".8"/>
  <circle cx="1115" cy="92" r="1.4" fill="#f5d0fe" opacity=".75"/>
  <circle cx="910" cy="248" r="1.5" fill="#c4b5fd" opacity=".7"/>
  <circle cx="1130" cy="236" r="1.8" fill="#e9d5ff" opacity=".8"/>
  <!-- Mini Cosmic Neural Emblem (Right) -->
  <g transform="translate(1035 162)" opacity=".92">
    <circle cx="0" cy="0" r="78" fill="none" stroke="#8b5cf6" stroke-width="1.2" stroke-dasharray="5 8" opacity=".65"/>
    <circle cx="0" cy="0" r="54" fill="none" stroke="#e879f9" stroke-width="1.1" stroke-dasharray="3 7" opacity=".55"/>
    <line x1="-38" y1="-22" x2="0" y2="-40" stroke="#c4b5fd" stroke-width="1.4" opacity=".65"/>
    <line x1="-38" y1="-22" x2="0" y2="12" stroke="#c4b5fd" stroke-width="1.4" opacity=".65"/>
    <line x1="-38" y1="24" x2="0" y2="12" stroke="#c4b5fd" stroke-width="1.4" opacity=".65"/>
    <line x1="0" y1="-40" x2="38" y2="-10" stroke="#e879f9" stroke-width="1.4" opacity=".65"/>
    <line x1="0" y1="12" x2="38" y2="-10" stroke="#e879f9" stroke-width="1.4" opacity=".65"/>
    <line x1="0" y1="12" x2="34" y2="28" stroke="#e879f9" stroke-width="1.4" opacity=".65"/>
    <circle cx="-38" cy="-22" r="5.5" fill="#c4b5fd"/>
    <circle cx="-38" cy="24" r="5.5" fill="#a855f7"/>
    <circle cx="0" cy="-40" r="6" fill="#e9d5ff"/>
    <circle cx="0" cy="12" r="7" fill="#e879f9"/>
    <circle cx="38" cy="-10" r="6" fill="#c4b5fd"/>
    <circle cx="34" cy="28" r="5" fill="#a855f7"/>
  </g>
  <!-- Header -->
  <text x="44" y="54" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="22" font-weight="800" fill="#f5f3ff" letter-spacing="1.2">ABOUT ME</text>
  <line x1="44" y1="68" x2="860" y2="68" stroke="#7c3aed" stroke-width="1.2" opacity=".6"/>
  <!-- Bullets -->
  <g font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="16" fill="#ede9fe">
    <text x="46" y="102"><tspan fill="#c4b5fd" font-weight="700">✦</tspan> <tspan font-weight="700" fill="#ffffff">UIT Student</tspan> passionate about <tspan font-weight="700" fill="#d8b4fe">AI, Deep Learning, Data Science, and real-world ML</tspan></text>
    <text x="46" y="138"><tspan fill="#c4b5fd" font-weight="700">✦</tspan> Main interests: <tspan font-weight="700" fill="#d8b4fe">Deep Learning, Computer Vision, Data Analytics</tspan></text>
    <text x="46" y="174"><tspan fill="#c4b5fd" font-weight="700">✦</tspan> Exploring <tspan font-weight="700" fill="#d8b4fe">Large Language Models (LLMs)</tspan> and <tspan font-weight="700" fill="#d8b4fe">Fly Brain / Drosophila modeling</tspan></text>
    <text x="46" y="210"><tspan fill="#c4b5fd" font-weight="700">✦</tspan> Building &amp; experimenting with <tspan font-weight="700" fill="#f0abfc">SolMEV</tspan> and high-performance systems</text>
    <text x="46" y="246"><tspan fill="#c4b5fd" font-weight="700">✦</tspan> Strengths: <tspan font-weight="700" fill="#d8b4fe">Problem Solving, Logical Thinking, Team Collaboration</tspan></text>
    <text x="46" y="282"><tspan fill="#c4b5fd" font-weight="700">✦</tspan> Mission: Build useful projects and grow into a strong <tspan font-weight="700" fill="#ffffff">AI Engineer</tspan></text>
  </g>
</svg>"""


def build_focus_card() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="232" viewBox="0 0 1200 232" role="img" aria-label="Current Focus — TanVi3001">
  <defs>
    <radialGradient id="focusBg" cx="75%" cy="40%" r="85%">
      <stop offset="0%" stop-color="#190b38"/>
      <stop offset="55%" stop-color="#0b0519"/>
      <stop offset="100%" stop-color="#060310"/>
    </radialGradient>
    <linearGradient id="focusBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e879f9"/>
      <stop offset="50%" stop-color="#7c3aed"/>
      <stop offset="100%" stop-color="#a855f7"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="1196" height="228" rx="18" fill="url(#focusBg)" stroke="url(#focusBorder)" stroke-width="2"/>
  <path d="M 18 42 L 18 18 L 42 18" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <path d="M 1158 18 L 1182 18 L 1182 42" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <path d="M 18 190 L 18 214 L 42 214" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <path d="M 1158 214 L 1182 214 L 1182 190" fill="none" stroke="#d8b4fe" stroke-width="1.6" opacity=".8"/>
  <text x="44" y="52" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="22" font-weight="800" fill="#f5f3ff" letter-spacing="1.2">CURRENT FOCUS</text>
  <text x="1156" y="50" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="12" fill="#c4b5fd" opacity=".85">PIPELINE • ARCHITECTURE • MLOPS</text>
  <line x1="44" y1="66" x2="1156" y2="66" stroke="#7c3aed" stroke-width="1.2" opacity=".6"/>
  <g font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="16" fill="#ede9fe">
    <text x="46" y="102"><tspan fill="#e879f9" font-weight="700">◈</tspan> Strengthening <tspan font-weight="700" fill="#d8b4fe">Deep Learning &amp; ML fundamentals</tspan> (end-to-end pipeline)</text>
    <text x="46" y="138"><tspan fill="#e879f9" font-weight="700">◈</tspan> Practicing <tspan font-weight="700" fill="#d8b4fe">feature engineering</tspan>, neural architectures, and <tspan font-weight="700" fill="#d8b4fe">model evaluation</tspan></text>
    <text x="46" y="174"><tspan fill="#e879f9" font-weight="700">◈</tspan> Building portfolio projects with clean structure</text>
    <text x="46" y="210"><tspan fill="#e879f9" font-weight="700">◈</tspan> Learning <tspan font-weight="700" fill="#d8b4fe">MLOps basics</tspan> and model deployment</text>
  </g>
</svg>"""


def main() -> None:
    write_svg("divider-purple.svg", build_divider())
    write_svg("about-card.svg", build_about_card())
    write_svg("focus-card.svg", build_focus_card())
    write_svg("section-dashboard.svg", build_section_header("PERFORMANCE DASHBOARD", "GITHUB TELEMETRY • STREAK"))
    write_svg("section-techstack.svg", build_section_header("TECH STACK &amp; TOOLS", "AI • SYSTEMS • SOLMEV"))
    write_svg("section-snake.svg", build_section_header("CONTRIBUTION SNAKE", "COMMIT ACTIVITY GRID"))
    write_svg("section-connect.svg", build_section_header("CONNECT &amp; LINKS", "TANVI3001 • UIT"))


if __name__ == "__main__":
    main()
