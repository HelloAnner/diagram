# Warm-Stone Editorial Palette, Typography & Geometry Tokens

Every SVG and exported PNG produced by `diagram` must adhere strictly to these tokens so diagrams stay visually unified across all projects, documents, and machines.

---

## 1. Exact Color Palette

### Surfaces & Gallery Frames
| Token | Hex | Usage |
| :--- | :--- | :--- |
| `mat` | `#E8E5DC` | Outer square gallery mat (`14–16px` padding around stage card) |
| `stage` | `#FAF9F5` | Inner rounded stage card (`rx="14"`–`16"`, flat edge—no stroke, no shadow) |
| `panel` | `#EAE7DF` | Warm oatmeal grouped sub-zones (`Input path`, `Output path`, legend pills, phase bars) |
| `putty` | `#D6D2C7` | Deep warm stone backdrop for dot-grid state spaces, legacy/baseline areas, wide phase bars |
| `card-white` | `#FFFFFF` | High-contrast neutral pills, emerald checked islands, inner loop frames |

### Warm Ink, Strokes & Dividers
| Token | Hex | Usage |
| :--- | :--- | :--- |
| `ink-primary` | `#1F1E1C` | Bold headings, node titles, big direct chart numbers, primary anchor dots |
| `ink-secondary` | `#5C5A54` | Subtitles inside nodes, secondary annotations, dashed footprint outlines |
| `ink-muted` | `#6E6B64` | Zone qualifiers (`before the model`), axis lines, arrows, directional hints |
| `stroke-stone` | `#9C978B` | Neutral capsule borders (`Model`, `B+Tree`), leader lines |
| `stroke-subtle` | `#B8B3A6` | Dashed separate-verification boxes, putty panel outlines |
| `dot-muted` | `#A6A194` | Background dot-grid points (`r="1.8"`) |
| `grid-hairline` | `#E4E0D6` | Whisper horizontal guide lines on bar/sparkline charts |

### Semantic Editorial Accents
| Role | Primary Hex | Soft Fill / Area Hex | Usage |
| :--- | :--- | :--- | :--- |
| **Forest Emerald** | `#1B7F5C` (`#145C42` dark label) | `#E4F2EC` | Verified paths, matching checks, 7-day median curves, emerald area fill, tested islands |
| **Terracotta Crimson** | `#B83B35` (`#B83333` pill, `#C85A3E` bars) | `#FBEAE9` (rare) | Failure lollipops (solid = bug, hollow = prevented/missed), diffs, terracotta bar charts |
| **Soft Sky Blue** | `#3B76B8` | `#EAF2FB` (node) / `#7BAAD8` (area) | Active/new system steps, target pipeline modules, post-migration area fill |
| **Editorial Lavender** | `#6D4DC7` | `#F2EEFD` | Autonomous agents, orchestration layers, automated test/policy wrappers |

---

## 2. Geometry & Spacing Scale

Use a standard canvas width of **`820px`** (`viewBox="0 0 820 H"` with explicit `width="820" height="H"`):

- **Outer mat inset**: `16px` on top, bottom, left, right (`stage` starts at `x="16" y="16" width="788"`).
- **Stacked multi-stage gap** (e.g., Archetype B top strip + bottom chart): `14px` vertical mat strip showing between stages.
- **Corner radii**:
  - Inner stage card: `rx="14"`
  - Oatmeal grouped sub-zone / lavender wrapper: `rx="12"`
  - Putty dot-grid matrix: `rx="10"`
  - Step cards (`#EAF2FB`) / inner boxes: `rx="9"` or `rx="8"`
  - Emerald checked islands / small pills / legend box: `rx="6"`–`7"`
  - Perched top alert pill (`#B83333`): `rx="12"` (`height="24"`)
- **Stroke weights**:
  - Main curve / trend line: `2.4px–2.6px` (`stroke-linecap="round"`)
  - Highlighted emerald context box / checked island / hollow crimson ring: `1.6px–2.0px`
  - Step cards, arrows, lollipop stems: `1.3px–1.4px`
  - Axes, leader lines, dashed dividers: `1.0px–1.2px`
- **Padding & Gutters**:
  - Minimum `12–16px` horizontal padding inside every rounded box containing text.
  - Minimum `16–20px` gutter between side-by-side panels.
  - Zero `feDropShadow` filters; zero heavy dark/black title bars.

---

## 3. Cross-Platform Typography Scale (820px Canvas)

- **Sans Stack (Latin + CJK)**: `font-family="Helvetica Neue, Inter, PingFang SC, Hiragino Sans GB, Noto Sans CJK SC, STHeiti, sans-serif"`
- **Monospace Stack** (code, JSON, SQL, byte offsets): `font-family="Maple Mono NF CN, JetBrains Mono, DejaVu Sans Mono, monospace"`

| Element | Font Size | Weight | Color |
| :--- | :--- | :--- | :--- |
| Panel / Section Heading | `13.0px–13.5px` | `700` | `#1F1E1C` |
| Group Zone Title | `12.2px–12.5px` | `700` (+ `400` `#6E6B64` qualifier) | `#1F1E1C` |
| Big Direct Chart Anchor (`24%`, `99.6%`) | `16.0px–17.5px` | `700` | `#1F1E1C` |
| Step Card Title / Bold Callout | `11.0px–11.5px` | `700` | `#1F1E1C` |
| Subtitle / Axis Label / Lollipop Caption | `9.8px–10.8px` | `400` or `600` | `#5C5A54` or `#1F1E1C` |
| Micro Edge Label / Pill Tag | `9.5px–10.2px` | `400` or `700` | `#6E6B64` or `#FFFFFF` |

### Language & Label Guidelines (Match Host PDF / Document)
- **Consistent with document language**: Use **concise, natural Chinese + standard English technical terms** (`ReadView`, `WAL`, `P99`, `16 KB`, `ERROR 1213`) when the host PDF/document is Chinese (default in `print-study-pdf`), and **plain, everyday English + exact technical terms** when the host PDF/document is English (e.g., `use english`).
- **Line-length budget on 820px canvas**:
  - **Chinese labels**: keep step card titles to **3–5 Chinese chars per line** (`11.0px` bold), subtitles to **5–6 chars per line** (`9.6px`), and lollipop captions to **6–8 chars per line** (`9.8px`).
  - **English labels**: keep step card titles to **2–3 short words across 1–2 lines** (`11.0–11.5px` bold), subtitles to **2 short lines** (`9.8px`), and lollipop captions to **2–3 compact lines** (`10.0px`).

---

## 4. Standard Arrow Marker (`<defs>`)

Always use a clean open-chevron stroke marker (lighter and calmer than heavy solid triangles):

```xml
<marker id="arr-muted" viewBox="0 0 10 8" refX="8.5" refY="4" markerWidth="6.5" markerHeight="5.5" orient="auto">
  <path d="M1,1 L8.5,4 L1,7" fill="none" stroke="#6E6B64" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</marker>
```

---

## 5. Retina PNG & Vector PDF Export Settings

- **PNG (default for Markdown, Obsidian, Slides, Blogs, READMEs)**:
  - Render via `scripts/render_diagram.py -f png -z 2` → produces a razor-sharp **1640px-wide** Retina PNG (exact 1:1 visual twin of the SVG). Use `-z 3` (2460px) for presentation slides or ultra-dense charts.
- **PDF (for LaTeX / `print-study-pdf`)**:
  - Render via `scripts/render_diagram.py -f pdf` → 100% lossless vector paths and embedded text glyphs.
