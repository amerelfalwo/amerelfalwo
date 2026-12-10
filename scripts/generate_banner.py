"""Generate minimalist dark-mode architectural SVG assets for the GitHub profile README.
Matches the visual identity of the main portfolio (amir-elrifai.vercel.app) translated to
matte obsidian monochrome dark mode.

Outputs:
  - assets/banner.svg  (Editorial Hero banner with vertical margin rail, 'Hello' display title, metrics)
  - assets/divider.svg (Architectural 1px hairline rule)
  - assets/footer.svg  (Minimalist architectural footer card)
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_DISPLAY = "'Outfit', 'SF Pro Display', 'Segoe UI', 'Helvetica Neue', -apple-system, BlinkMacSystemFont, sans-serif"
FONT_SANS = "'Inter', 'SF Pro Text', 'Segoe UI', 'Helvetica Neue', -apple-system, BlinkMacSystemFont, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"

# Palette — Dark Mode Twin of Main Portfolio (#F8F8F8 / #FFFFFF / #222222 / #5F5F5F)
BG = "#0B0B0C"
SURFACE = "#141416"
SURFACE_MUTED = "#1C1C1F"
BORDER = "#26262A"
BORDER_SUBTLE = "#1E1E22"
FG = "#F4F4F5"
FG_SECONDARY = "#D4D4D8"
MUTED = "#8E8E96"
DIM = "#76767F"


def build_banner() -> str:
    w, h = 960, 276
    rail_w = 52
    top_h = 60

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Amir Elrefai — AI Engineer">
  <defs>
    <radialGradient id="ambientSheen" cx="84%" cy="22%" r="60%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.045"/>
      <stop offset="55%" stop-color="#FFFFFF" stop-opacity="0.012"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cardClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <!-- Matte Obsidian Canvas -->
    <rect width="{w}" height="{h}" fill="{BG}"/>
    <rect width="{w}" height="{h}" fill="url(#ambientSheen)"/>

    <!-- Architectural Structural Hairlines -->
    <line x1="{rail_w}" y1="0" x2="{rail_w}" y2="{h}" stroke="{BORDER}" stroke-width="1"/>
    <line x1="{rail_w}" y1="{top_h}" x2="{w}" y2="{top_h}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>

    <!-- Left Vertical Margin Rail (Signature Motif from Hero.jsx) -->
    <g font-family="{FONT_MONO}" font-size="9.5" fill="{DIM}" letter-spacing="2.2">
      <text x="26" y="70" text-anchor="middle" transform="rotate(-90 26 70)">AI ENGINEER</text>
      <line x1="26" y1="138" x2="26" y2="174" stroke="{BORDER}" stroke-width="1"/>
      <text x="26" y="232" text-anchor="middle" transform="rotate(-90 26 232)">2026</text>
    </g>

    <!-- Top Identity Bar -->
    <g>
      <!-- Classic "A" Precision Monogram (from portfolio icon-classic.svg, dark mode inverted) -->
      <g transform="translate(82, 16) scale(0.5833)">
        <rect width="48" height="48" rx="10" fill="{FG}"/>
        <path d="M13 36L24 12L35 36" fill="none" stroke="{BG}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M17.5 25.5H30.5" fill="none" stroke="{BG}" stroke-width="3.6" stroke-linecap="round"/>
      </g>

      <text x="122" y="34" font-family="{FONT_SANS}" font-size="13" font-weight="500" fill="{FG}" letter-spacing="0.2">Amir Elrefai<tspan dx="10" fill="{DIM}" font-family="{FONT_MONO}" font-size="11">/</tspan><tspan dx="10" fill="{MUTED}" font-size="12" font-weight="400">Systems &amp; AI Engineering</tspan></text>

      <!-- Minimal Monochrome Availability Pill -->
      <rect x="786" y="17" width="142" height="26" rx="13" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="804" cy="30" r="2.8" fill="{FG}">
        <animate attributeName="opacity" values="1;0.3;1" dur="2.8s" repeatCount="indefinite"/>
      </circle>
      <text x="816" y="33.8" font-family="{FONT_SANS}" font-size="11" font-weight="500" fill="{FG_SECONDARY}">Open to AI roles</text>
    </g>

    <!-- Full-Width Quiet Editorial Hero -->
    <g>
      <text x="80" y="164" font-family="{FONT_DISPLAY}" font-size="94" font-weight="200" fill="{FG}" letter-spacing="-3.5">Hello</text>

      <text x="84" y="201" font-family="{FONT_SANS}" font-size="17.5" font-weight="400" fill="{FG_SECONDARY}" letter-spacing="0.15">— I&apos;m Amir Elrefai, AI Engineer</text>

      <text x="84" y="227" font-family="{FONT_SANS}" font-size="12.5" font-weight="400" fill="{MUTED}">Deep Learning · Computer Vision · Autonomous Agents · Clean Architecture</text>

      <!-- Bottom Edge-to-Edge Micro Metadata -->
      <text x="84" y="256" font-family="{FONT_MONO}" font-size="10" fill="{DIM}" letter-spacing="1.0">MANSOURA, EG  ·  REMOTE / HYBRID / ONSITE</text>
      <text x="{w - 32}" y="256" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{MUTED}" letter-spacing="0.6">amir-elrifai.vercel.app ↗</text>
    </g>
  </g>

  <!-- Crisp Outer Hairline Frame -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>
'''


def build_divider() -> str:
    w, h = 960, 20
    cx = w // 2
    cy = h // 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="presentation">
  <line x1="0" y1="{cy}" x2="{cx - 18}" y2="{cy}" stroke="{BORDER}" stroke-width="1"/>
  <circle cx="{cx}" cy="{cy}" r="2.2" fill="{DIM}"/>
  <line x1="{cx + 18}" y1="{cy}" x2="{w}" y2="{cy}" stroke="{BORDER}" stroke-width="1"/>
</svg>
'''


def build_footer() -> str:
    w, h = 960, 96
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Amir Elrefai — Footer">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>

  <!-- Left Brand Block -->
  <g transform="translate(28, 30) scale(0.75)">
    <rect width="48" height="48" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.4"/>
    <path d="M13 36L24 12L35 36" fill="none" stroke="{FG}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M17.5 25.5H30.5" fill="none" stroke="{FG}" stroke-width="3.5" stroke-linecap="round"/>
  </g>
  <text x="78" y="45" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}" letter-spacing="-0.2">Amir Elrefai</text>
  <text x="78" y="63" font-family="{FONT_MONO}" font-size="10" fill="{MUTED}" letter-spacing="1.4">AI ENGINEER &amp; SYSTEMS ANALYST</text>

  <!-- Right Metadata Block -->
  <text x="{w - 28}" y="45" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{FG_SECONDARY}" letter-spacing="0.8">DEEP LEARNING · COMPUTER VISION · GENAI &amp; RAG</text>
  <text x="{w - 28}" y="63" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{DIM}" letter-spacing="0.8">© 2026 AMIR ELREFAI · MANSOURA, EGYPT · amir-elrifai.vercel.app</text>
</svg>
'''


def main() -> None:
    (ASSETS / "banner.svg").write_text(build_banner(), encoding="utf-8")
    (ASSETS / "divider.svg").write_text(build_divider(), encoding="utf-8")
    (ASSETS / "footer.svg").write_text(build_footer(), encoding="utf-8")
    print("Generated assets/banner.svg, assets/divider.svg, assets/footer.svg")


if __name__ == "__main__":
    main()
