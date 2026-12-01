"""Generate animated cohesive purple cosmic SVG cards, dividers, and section headers."""

from __future__ import annotations

from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def write_svg(name: str, content: str) -> None:
    path = ASSETS_DIR / name
    path.write_text(content, encoding="utf-8")
    print(f"Generated {path.name} ({path.stat().st_size:,} bytes)")


def build_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="img" aria-label="Animated purple cosmic divider">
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
  <!-- Traveling light pulses -->
  <circle cx="600" cy="14" r="2.6" fill="#f5d0fe" filter="url(#divGlow)">
    <animate attributeName="cx" values="600;1160" dur="3.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <circle cx="600" cy="14" r="2.6" fill="#f5d0fe" filter="url(#divGlow)">
    <animate attributeName="cx" values="600;40" dur="3.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <circle cx="360" cy="14" r="2.2" fill="#c4b5fd">
    <animate attributeName="opacity" values=".3;1;.3" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="840" cy="14" r="2.2" fill="#c4b5fd">
    <animate attributeName="opacity" values=".3;1;.3" dur="2.4s" begin="-1.2s" repeatCount="indefinite"/>
  </circle>
  <g transform="translate(600 14)">
    <path d="M0 -10 L2 -2 L10 0 L2 2 L0 10 L-2 2 L-10 0 L-2 -2 Z" fill="#f5d0fe" filter="url(#divGlow)">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values=".65;1;.65" dur="2.2s" repeatCount="indefinite"/>
    </path>
  </g>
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
  <style>
    .pulse-border{{stroke-dasharray:120 2300;animation:trace 5.5s linear infinite}}
    @keyframes trace{{to{{stroke-dashoffset:-2420}}}}
  </style>
  <rect x="2" y="2" width="1196" height="54" rx="14" fill="url(#hdrBg)" stroke="url(#hdrStroke)" stroke-width="1.6" stroke-opacity=".75"/>
  <rect x="2" y="2" width="1196" height="54" rx="14" fill="none" stroke="#f5d0fe" stroke-width="2" class="pulse-border" opacity=".9"/>
  <g stroke="#c4b5fd" stroke-width="1.5" fill="none">
    <path d="M 16 26 L 16 12 L 30 12"><animate attributeName="opacity" values=".4;1;.4" dur="2.6s" repeatCount="indefinite"/></path>
    <path d="M 1170 12 L 1184 12 L 1184 26"><animate attributeName="opacity" values=".4;1;.4" dur="2.6s" begin="-0.6s" repeatCount="indefinite"/></path>
    <path d="M 16 32 L 16 46 L 30 46"><animate attributeName="opacity" values=".4;1;.4" dur="2.6s" begin="-1.3s" repeatCount="indefinite"/></path>
    <path d="M 1170 46 L 1184 46 L 1184 32"><animate attributeName="opacity" values=".4;1;.4" dur="2.6s" begin="-1.9s" repeatCount="indefinite"/></path>
  </g>
  <circle cx="32" cy="29" r="3" fill="#e879f9">
    <animate attributeName="r" values="2.5;4;2.5" dur="2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".5;1;.5" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="48" y="36" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="22" font-weight="700" fill="#f5f3ff" letter-spacing="1.2">{title}</text>
  <text x="1158" y="35" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="15" fill="#c4b5fd" opacity=".92" letter-spacing="1.1">{subtitle}</text>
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
      <stop offset="0%" stop-color="#a855f7" stop-opacity=".38"/>
      <stop offset="100%" stop-color="#060310" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .border-flow{stroke-dasharray:180 2820;animation:cardTrace 7s linear infinite}
    .syn-flow{stroke-dasharray:4 8;animation:syn 1.2s linear infinite}
    @keyframes cardTrace{to{stroke-dashoffset:-3000}}
    @keyframes syn{to{stroke-dashoffset:-24}}
  </style>
  <rect x="2" y="2" width="1196" height="312" rx="18" fill="url(#cardBg)" stroke="url(#borderGrad)" stroke-width="1.8" stroke-opacity=".75"/>
  <rect x="2" y="2" width="1196" height="312" rx="18" fill="none" stroke="#f5d0fe" stroke-width="2.2" class="border-flow" opacity=".9"/>
  <ellipse cx="1035" cy="162" rx="175" ry="130" fill="url(#orbGlow)">
    <animate attributeName="rx" values="165;190;165" dur="4.5s" repeatCount="indefinite"/>
  </ellipse>
  <!-- Corner Reticles -->
  <g stroke="#d8b4fe" stroke-width="1.6" fill="none">
    <path d="M 18 42 L 18 18 L 42 18"><animate attributeName="opacity" values=".45;1;.45" dur="3s" repeatCount="indefinite"/></path>
    <path d="M 1158 18 L 1182 18 L 1182 42"><animate attributeName="opacity" values=".45;1;.45" dur="3s" begin="-0.8s" repeatCount="indefinite"/></path>
    <path d="M 18 274 L 18 298 L 42 298"><animate attributeName="opacity" values=".45;1;.45" dur="3s" begin="-1.5s" repeatCount="indefinite"/></path>
    <path d="M 1158 298 L 1182 298 L 1182 274"><animate attributeName="opacity" values=".45;1;.45" dur="3s" begin="-2.2s" repeatCount="indefinite"/></path>
  </g>
  <!-- Twinkling Decorative Stars -->
  <circle cx="960" cy="64" r="1.8" fill="#e9d5ff"><animate attributeName="opacity" values=".25;1;.25" dur="2.8s" repeatCount="indefinite"/></circle>
  <circle cx="1115" cy="92" r="1.6" fill="#f5d0fe"><animate attributeName="opacity" values=".25;1;.25" dur="3.4s" begin="-1.1s" repeatCount="indefinite"/></circle>
  <circle cx="910" cy="248" r="1.7" fill="#c4b5fd"><animate attributeName="opacity" values=".25;1;.25" dur="3.1s" begin="-0.6s" repeatCount="indefinite"/></circle>
  <circle cx="1130" cy="236" r="2.0" fill="#e9d5ff"><animate attributeName="opacity" values=".25;1;.25" dur="2.6s" begin="-1.8s" repeatCount="indefinite"/></circle>
  <!-- Animated Cosmic Neural Emblem (Right) -->
  <g transform="translate(1035 162)">
    <g>
      <circle cx="0" cy="0" r="82" fill="none" stroke="#8b5cf6" stroke-width="1.3" stroke-dasharray="6 9" opacity=".75"/>
      <circle cx="82" cy="0" r="3.2" fill="#e9d5ff"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="18s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="0" cy="0" r="56" fill="none" stroke="#e879f9" stroke-width="1.2" stroke-dasharray="3 8" opacity=".68"/>
      <circle cx="-56" cy="0" r="2.8" fill="#f0abfc"/>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="12s" repeatCount="indefinite"/>
    </g>
    <!-- Pulsing Synapses -->
    <line x1="-38" y1="-22" x2="0" y2="-40" stroke="#c4b5fd" stroke-width="1.5" class="syn-flow"/>
    <line x1="-38" y1="-22" x2="0" y2="12" stroke="#c4b5fd" stroke-width="1.5" class="syn-flow"/>
    <line x1="-38" y1="24" x2="0" y2="12" stroke="#c4b5fd" stroke-width="1.5" class="syn-flow"/>
    <line x1="0" y1="-40" x2="38" y2="-10" stroke="#e879f9" stroke-width="1.5" class="syn-flow"/>
    <line x1="0" y1="12" x2="38" y2="-10" stroke="#e879f9" stroke-width="1.5" class="syn-flow"/>
    <line x1="0" y1="12" x2="34" y2="28" stroke="#e879f9" stroke-width="1.5" class="syn-flow"/>
    <!-- Breathing Nodes -->
    <circle cx="-38" cy="-22" r="5.5" fill="#c4b5fd"><animate attributeName="r" values="5;6.6;5" dur="2.2s" repeatCount="indefinite"/></circle>
    <circle cx="-38" cy="24" r="5.5" fill="#a855f7"><animate attributeName="r" values="5;6.6;5" dur="2.2s" begin="-0.5s" repeatCount="indefinite"/></circle>
    <circle cx="0" cy="-40" r="6" fill="#e9d5ff"><animate attributeName="r" values="5.5;7.2;5.5" dur="2.2s" begin="-0.9s" repeatCount="indefinite"/></circle>
    <circle cx="0" cy="12" r="7" fill="#e879f9"><animate attributeName="r" values="6.2;8.2;6.2" dur="2.2s" begin="-1.3s" repeatCount="indefinite"/></circle>
    <circle cx="38" cy="-10" r="6" fill="#c4b5fd"><animate attributeName="r" values="5.5;7.2;5.5" dur="2.2s" begin="-1.7s" repeatCount="indefinite"/></circle>
    <circle cx="34" cy="28" r="5" fill="#a855f7"><animate attributeName="r" values="4.5;6.2;4.5" dur="2.2s" begin="-2.0s" repeatCount="indefinite"/></circle>
  </g>
  <!-- Header -->
  <text x="44" y="54" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="22" font-weight="800" fill="#f5f3ff" letter-spacing="1.2">ABOUT ME</text>
  <line x1="44" y1="68" x2="860" y2="68" stroke="#7c3aed" stroke-width="1.2" opacity=".6"/>
  <circle cx="44" cy="68" r="2.4" fill="#f0abfc">
    <animate attributeName="cx" values="44;860;44" dur="6s" repeatCount="indefinite"/>
  </circle>
  <!-- Bullets -->
  <g font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="17.5" fill="#ede9fe">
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
  <style>
    .focus-flow{stroke-dasharray:160 2640;animation:focusTrace 6.5s linear infinite}
    @keyframes focusTrace{to{stroke-dashoffset:-2800}}
  </style>
  <rect x="2" y="2" width="1196" height="228" rx="18" fill="url(#focusBg)" stroke="url(#focusBorder)" stroke-width="1.8" stroke-opacity=".75"/>
  <rect x="2" y="2" width="1196" height="228" rx="18" fill="none" stroke="#f5d0fe" stroke-width="2.2" class="focus-flow" opacity=".9"/>
  <g stroke="#d8b4fe" stroke-width="1.6" fill="none">
    <path d="M 18 42 L 18 18 L 42 18"><animate attributeName="opacity" values=".45;1;.45" dur="3s" repeatCount="indefinite"/></path>
    <path d="M 1158 18 L 1182 18 L 1182 42"><animate attributeName="opacity" values=".45;1;.45" dur="3s" begin="-0.8s" repeatCount="indefinite"/></path>
    <path d="M 18 190 L 18 214 L 42 214"><animate attributeName="opacity" values=".45;1;.45" dur="3s" begin="-1.5s" repeatCount="indefinite"/></path>
    <path d="M 1158 214 L 1182 214 L 1182 190"><animate attributeName="opacity" values=".45;1;.45" dur="3s" begin="-2.2s" repeatCount="indefinite"/></path>
  </g>
  <!-- Rotating Gyroscope Ring (Right) -->
  <g transform="translate(1070 144)" opacity=".85">
    <g>
      <circle cx="0" cy="0" r="46" fill="none" stroke="#8b5cf6" stroke-width="1.3" stroke-dasharray="8 6"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="0" cy="0" r="30" fill="none" stroke="#e879f9" stroke-width="1.2" stroke-dasharray="4 6"/>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="9s" repeatCount="indefinite"/>
    </g>
    <circle cx="0" cy="0" r="6" fill="#f0abfc">
      <animate attributeName="r" values="5;8;5" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values=".6;1;.6" dur="2.2s" repeatCount="indefinite"/>
    </circle>
  </g>
  <text x="44" y="52" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="22" font-weight="800" fill="#f5f3ff" letter-spacing="1.2">CURRENT FOCUS</text>
  <text x="1156" y="51" text-anchor="end" font-family="ui-monospace, Consolas, monospace" font-size="15" fill="#c4b5fd" opacity=".92">PIPELINE • ARCHITECTURE • MLOPS</text>
  <line x1="44" y1="66" x2="1156" y2="66" stroke="#7c3aed" stroke-width="1.2" opacity=".6"/>
  <circle cx="1156" cy="66" r="2.4" fill="#e879f9">
    <animate attributeName="cx" values="1156;44;1156" dur="6.5s" repeatCount="indefinite"/>
  </circle>
  <g font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="17.5" fill="#ede9fe">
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
