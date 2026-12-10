"""Generate dark-mode Architectural Floating Display Shelves SVG for GitHub profile README.
Direct dark-mode twin of `src/components/Skills.jsx` from the main portfolio.
"""

from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICON_PATHS = json.loads((ROOT / "scripts" / "icon_paths.json").read_text(encoding="utf-8"))

FONT_DISPLAY = "'Outfit', 'SF Pro Display', 'Segoe UI', 'Helvetica Neue', -apple-system, BlinkMacSystemFont, sans-serif"
FONT_SANS = "'Inter', 'SF Pro Text', 'Segoe UI', 'Helvetica Neue', -apple-system, BlinkMacSystemFont, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"

# Palette — Dark Mode Twin of Main Portfolio
BG = "#0B0B0C"
SURFACE = "#141416"
BORDER = "#26262A"
BORDER_PLAQUE = "#2B2B31"
FG = "#F4F4F5"
FG_SECONDARY = "#D4D4D8"
MUTED = "#8E8E96"
DIM = "#63636B"

# Minimal geometric 24x24 fallback vectors for specialized GenAI / Vector DB tools
EXTRA_ICONS: dict[str, str] = {
    # Geometric branching tree / index nodes
    "llamaindex": "M12 3a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5Zm-6.5 13a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5Zm13 0a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5ZM11.1 7.8 6.4 16.2l1.6.9 4-7.1 4 7.1 1.6-.9-4.7-8.4h-1.8Z",
    # Multi-agent triad
    "crewai": "M12 3a3 3 0 1 0 0 6 3 3 0 0 0 0-6ZM5 14a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm14 0a3 3 0 1 0 0 6 3 3 0 0 0 0-6ZM9.5 8.5l-3 5.5 1.5.8 3-5.5-1.5-.8Zm5 0-1.5.8 3 5.5 1.5-.8-3-5.5ZM8.2 16.2v1.6h7.6v-1.6H8.2Z",
    # Connected knowledge graph
    "graphrag": "M6 4a2.2 2.2 0 1 0 0 4.4A2.2 2.2 0 0 0 6 4Zm12 1a2.2 2.2 0 1 0 0 4.4A2.2 2.2 0 0 0 18 5ZM12 10.2a2.4 2.4 0 1 0 0 4.8 2.4 2.4 0 0 0 0-4.8ZM5.5 16.2a2.2 2.2 0 1 0 0 4.4 2.2 2.2 0 0 0 0-4.4Zm13 .3a2.2 2.2 0 1 0 0 4.4 2.2 2.2 0 0 0 0-4.4ZM7.8 7.4l2.7 3.1 1.1-1-2.7-3.1-1.1 1Zm8.5.7-2.8 2.6 1 1.1 2.8-2.6-1-1.1Zm-5.7 5.6-3.4 3.1 1 1.1 3.4-3.1-1-1.1Zm3.1.2-1 1.1 3.9 3.2 1-1.1-3.9-3.2Z",
    # Hierarchical document tree
    "pageindex": "M4 3.5A1.5 1.5 0 0 1 5.5 2h13A1.5 1.5 0 0 1 20 3.5v17a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 20.5v-17Zm2 .5v16h12V4H6Zm2.5 3h7v1.8h-7V7Zm0 4h5v1.8h-5V11Zm2 4h5v1.8h-5V15Z",
    # Low-rank adapter matrix decomposition
    "lora": "M3 5h5v14H3V5Zm2 2v10h1V7H5Zm6 2h3v6h-3V9Zm5-4h5v14h-5V5Zm2 2v10h1V7h-1Z",
    # Vector hexagon
    "weaviate": "M12 2 3.5 7v10L12 22l8.5-5V7L12 2Zm0 2.3 6.5 3.8v7.8L12 19.7l-6.5-3.8V8.1L12 4.3ZM8.5 9.2l2.1 6.2h1.3l1.1-3.4 1.1 3.4h1.3l2.1-6.2h-1.6l-1.1 3.7-1.1-3.7h-1.4l-1.1 3.7-1.1-3.7H8.5Z",
    # Overlapping vector circles
    "chromadb": "M8.5 6.5a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11Zm7 0a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11Zm-7 2a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7Zm7 0a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7Z",
}

SHELVES = [
    {
        "code": "01",
        "title": "AI, Deep Learning & Computer Vision",
        "tools": [
            ("PyTorch", "pytorch"),
            ("TensorFlow", "tensorflow"),
            ("Keras", "keras"),
            ("OpenCV", "opencv"),
            ("YOLO26s", "yolo"),
            ("ONNX", "onnx"),
            ("MediaPipe", "mediapipe"),
            ("Scikit-learn", "scikitlearn"),
        ],
    },
    {
        "code": "02",
        "title": "Generative AI & Agentic Workflows",
        "tools": [
            ("LangGraph", "langgraph"),
            ("LangChain", "langchain"),
            ("LlamaIndex", "llamaindex"),
            ("CrewAI", "crewai"),
            ("GraphRAG", "graphrag"),
            ("PageIndex", "pageindex"),
            ("LoRA", "lora"),
            ("Hugging Face", "huggingface"),
        ],
    },
    {
        "code": "03",
        "title": "Backend & Systems Engineering",
        "tools": [
            ("Python", "python"),
            ("FastAPI", "fastapi"),
            ("PostgreSQL", "postgresql"),
            ("MongoDB", "mongodb"),
            ("Weaviate", "weaviate"),
            ("C++", "cplusplus"),
            ("Docker", "docker"),
            ("Linux", "linux"),
            ("Git", "git"),
            ("uv", "uv"),
        ],
    },
    {
        "code": "04",
        "title": "Web & Frontend Development",
        "tools": [
            ("React", "react"),
            ("Next.js", "nextjs"),
            ("TypeScript", "typescript"),
            ("JavaScript", "javascript"),
            ("Tailwind CSS", "tailwindcss"),
        ],
    },
]


def estimate_text_width(text: str, font_size: float = 11.5) -> float:
    scale = font_size / 12.0
    total = 0.0
    for ch in text:
        if ch in "il1I|.,:;!' ":
            total += 4.2
        elif ch in "ftjr()-/":
            total += 5.0
        elif ch in "mwMW@":
            total += 9.4
        elif ch.isupper():
            total += 7.8
        elif ch.isdigit():
            total += 6.8
        else:
            total += 6.6
    return total * scale


def get_icon_path(key: str) -> str | None:
    return ICON_PATHS.get(key) or EXTRA_ICONS.get(key)


def build_svg() -> str:
    w = 960
    pad_x = 36
    shelf_w = w - pad_x * 2  # 888
    inner_inset = 14
    max_row_w = shelf_w - inner_inset * 2  # 860

    plaque_h = 34
    icon_size = 14
    plaque_gap = 8

    # First pass: compute exact plaque rows per shelf so we know total SVG height
    shelf_layouts = []
    for shelf in SHELVES:
        items = []
        for label, icon_key in shelf["tools"]:
            tw = estimate_text_width(label, 11.5)
            pw = round(11 + icon_size + 7 + tw + 12, 1)
            items.append((label, icon_key, pw))

        # Check if everything fits on 1 row; if slightly over, tighten gap to 6px; else wrap cleanly
        row_total = sum(p[2] for p in items) + plaque_gap * (len(items) - 1)
        gap = plaque_gap
        if row_total > max_row_w:
            tight_total = sum(p[2] for p in items) + 5.5 * (len(items) - 1)
            if tight_total <= max_row_w:
                gap = 5.5
                rows = [items]
            else:
                # Split into 2 balanced rows if genuinely too wide for 1 row
                rows = []
                cur, cur_w = [], 0.0
                for it in items:
                    add_w = it[2] if not cur else gap + it[2]
                    if cur and cur_w + add_w > max_row_w:
                        rows.append(cur)
                        cur, cur_w = [it], it[2]
                    else:
                        cur.append(it)
                        cur_w += add_w
                if cur:
                    rows.append(cur)
        else:
            rows = [items]

        shelf_layouts.append((shelf, rows, gap))
        print(f"Shelf {shelf['code']} ({shelf['title']}): {len(items)} items -> {len(rows)} row(s), max_w={max(sum(x[2] for x in r) + gap*(len(r)-1) for r in rows):.1f}/{max_row_w}")

    # Compute vertical layout
    header_h = 132
    y_cursor = header_h
    shelf_blocks = []

    for shelf, rows, gap in shelf_layouts:
        block_y = y_cursor
        # Label row (24px) + plaques (one row = 34px; two rows = 34+10+34) + ledge (18px) + cast shadow (14px) + spacing (26px)
        rows_h = len(rows) * plaque_h + (len(rows) - 1) * 10
        shelf_blocks.append((block_y, shelf, rows, gap, rows_h))
        y_cursor += 28 + rows_h + 6 + 18 + 34

    total_h = y_cursor + 12

    parts: list[str] = []
    parts.append(
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{total_h}" viewBox="0 0 {w} {total_h}" role="img" aria-label="Amir Elrefai — Technologies and Tools Architectural Shelves">
  <defs>
    <linearGradient id="ledgeTop" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1E1E23"/>
      <stop offset="100%" stop-color="#2D2D34"/>
    </linearGradient>
    <linearGradient id="ledgeLip" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#32323A"/>
      <stop offset="55%" stop-color="#1B1B20"/>
      <stop offset="100%" stop-color="#111114"/>
    </linearGradient>
    <linearGradient id="wallShadow" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#000000" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="plaqueFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#18181B"/>
      <stop offset="100%" stop-color="#121214"/>
    </linearGradient>
    <filter id="shadowBlur" x="-15%" y="-50%" width="130%" height="200%">
      <feGaussianBlur stdDeviation="2.2"/>
    </filter>
  </defs>

  <!-- Outer Matte Obsidian Architectural Frame -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{total_h - 1}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>

  <!-- Section Header (Mirrors Skills.jsx Pill + Light Display Title) -->
  <g text-anchor="middle">
    <rect x="{w/2 - 38}" y="24" width="76" height="24" rx="12" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="{w/2 - 20}" cy="36" r="2.4" fill="{FG}"/>
    <text x="{w/2 + 6}" y="40" font-family="{FONT_SANS}" font-size="11" font-weight="500" fill="{FG}">Skills</text>

    <text x="{w/2}" y="82" font-family="{FONT_DISPLAY}" font-size="30" font-weight="300" fill="{FG}" letter-spacing="-0.8">Technologies &amp; tools</text>
    <text x="{w/2}" y="106" font-family="{FONT_SANS}" font-size="12.5" font-weight="400" fill="{MUTED}">Tools and frameworks for deep learning, computer vision, LLM applications, and backend services.</text>
  </g>
'''
    )

    for block_y, shelf, rows, gap, rows_h in shelf_blocks:
        code = shelf["code"]
        title = escape(shelf["title"])
        count_str = f"{len(shelf['tools']):02d} items"

        # Shelf Header Row
        parts.append(f'  <!-- Shelf {code}: {title} -->')
        parts.append(
            f'  <text x="{pad_x + 2}" y="{block_y + 14}" font-family="{FONT_MONO}" font-size="11" fill="{DIM}">{code}</text>'
        )
        parts.append(
            f'  <text x="{pad_x + 26}" y="{block_y + 14}" font-family="{FONT_SANS}" font-size="13.5" font-weight="500" fill="{FG}" letter-spacing="-0.15">{title}</text>'
        )
        parts.append(
            f'  <text x="{w - pad_x - 2}" y="{block_y + 14}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{DIM}">{count_str}</text>'
        )

        # Render Plaques
        plaques_top = block_y + 28
        for r_idx, row in enumerate(rows):
            py = plaques_top + r_idx * (plaque_h + 10)
            px = pad_x + inner_inset
            is_bottom_row = r_idx == len(rows) - 1

            for label, icon_key, pw in row:
                # Contact shadow grounding the plaque onto the shelf ledge
                if is_bottom_row:
                    parts.append(
                        f'  <ellipse cx="{px + pw/2:.1f}" cy="{py + plaque_h + 2.2:.1f}" rx="{pw * 0.39:.1f}" ry="2.2" fill="#000000" opacity="0.62" filter="url(#shadowBlur)"/>'
                    )

                # Tactile Ceramic Dark Plaque
                parts.append(
                    f'  <rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{plaque_h}" rx="7.5" fill="url(#plaqueFill)" stroke="{BORDER_PLAQUE}" stroke-width="1"/>'
                )
                # Subtle top highlight edge
                parts.append(
                    f'  <line x1="{px + 8:.1f}" y1="{py + 0.8:.1f}" x2="{px + pw - 8:.1f}" y2="{py + 0.8:.1f}" stroke="#FFFFFF" stroke-opacity="0.06" stroke-width="0.8"/>'
                )

                # Monochrome Vector Icon
                d = get_icon_path(icon_key)
                if d:
                    scale = icon_size / 24.0
                    ix = px + 11
                    iy = py + (plaque_h - icon_size) / 2.0
                    parts.append(
                        f'  <g transform="translate({ix:.1f}, {iy:.1f}) scale({scale:.4f})"><path d="{d}" fill="{FG_SECONDARY}"/></g>'
                    )

                # Label
                tx = px + 11 + icon_size + 7
                ty = py + plaque_h / 2.0 + 4.0
                parts.append(
                    f'  <text x="{tx:.1f}" y="{ty:.1f}" font-family="{FONT_SANS}" font-size="11.5" font-weight="500" fill="{FG}" letter-spacing="-0.1">{escape(label)}</text>'
                )

                px += pw + gap

        # 3D Floating Architectural Shelf Ledge (Mirrors Skills.jsx lines 173-195)
        ledge_y = plaques_top + rows_h + 4
        # Top angled shelf surface
        parts.append(
            f'  <path d="M {pad_x + 4} {ledge_y} L {w - pad_x - 4} {ledge_y} L {w - pad_x} {ledge_y + 10} L {pad_x} {ledge_y + 10} Z" fill="url(#ledgeTop)" stroke="{BORDER}" stroke-width="0.9"/>'
        )
        # Front thickness lip
        parts.append(
            f'  <rect x="{pad_x}" y="{ledge_y + 10}" width="{shelf_w}" height="7" rx="2" fill="url(#ledgeLip)" stroke="{BORDER}" stroke-width="0.9"/>'
        )
        # Subtle specular top lip hairline
        parts.append(
            f'  <line x1="{pad_x + 2}" y1="{ledge_y + 10.5}" x2="{w - pad_x - 2}" y2="{ledge_y + 10.5}" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="0.9"/>'
        )
        # Soft wall cast shadow below shelf
        parts.append(
            f'  <rect x="{pad_x + 12}" y="{ledge_y + 17.5}" width="{shelf_w - 24}" height="14" rx="7" fill="url(#wallShadow)"/>'
        )

    parts.append("</svg>\n")
    return "\n".join(parts)


def main() -> None:
    svg = build_svg()
    out_path = ASSETS / "skills-shelves.svg"
    out_path.write_text(svg, encoding="utf-8")
    print(f"Generated {out_path} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
