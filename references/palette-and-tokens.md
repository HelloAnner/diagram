# Warm-Stone Editorial Palette, Typography & Geometry Tokens (Anthropic `working-with-ai` Aligned)

Every SVG and exported PNG/PDF produced by `diagram` must adhere strictly to these tokens so diagrams stay visually unified across all projects, documents, and machines—and harmonize effortlessly with `print-study-pdf`'s `#FAF9F5` Warm Ivory canvas.

---

## 1. Exact Color Palette (Sampled from Anthropic `working-with-ai`)

### Three-Tier Warm Surfaces & Gallery Frames
| Token | Hex | Usage |
| :--- | :--- | :--- |
| `page-ivory` *(host)* | `#FAF9F5` | Host PDF / web digital canvas (`--color-gray-050`) |
| `mat` | `#E8E6DC` | Rounded outer gallery mat (`rx="14"`; headerless `16px` inset in PDFs—zero `FIG XX` eyebrows/subtitles) |
| `stage` | `#FAFAF8` | Bright-warm rounded inner stage card (`rx="12"`, flat edge—no stroke, no shadow) |
| `panel` | `#F2F0E8` | Borderless warm oatmeal neutral sub-zones, legend pills, phase strips |
| `putty` | `#E2DFD5` | Warm putty backdrop for dot-grid state spaces, legacy/baseline comparison bars |
| `card-white` | `#FFFFFF` | Crisp elevated neutral step cards inside oatmeal or tinted bands |

### Warm Ink, Hairlines & Dividers
| Token | Hex | Usage |
| :--- | :--- | :--- |
| `ink-primary` | `#141413` | Mat top title, bold headings, node titles, big direct chart anchor numbers |
| `ink-secondary` | `#3A3935` | Node body text, primary descriptions, direct bar labels |
| `ink-muted` | `#73726C` | Subtitles, zone qualifiers, axes, arrows, neutral comparison bars |
| `stroke-hairline` | `#D8D5CB` | Quiet `0.9–1.0px` neutral card outlines (replaces heavy dark borders) |
| `stroke-subtle` | `#C8C4B8` | Dashed boundaries, putty panel outlines, leader lines |
| `dot-muted` | `#B8B4A8` | Background dot-grid points (`r="1.8"`) |
| `grid-hairline` | `#E5E2D9` | Whisper horizontal/vertical guide lines on scatter & bar charts |

### Organic Semantic Accents (Strict Rule: `<= 2` Accents Per Figure)
| Role | Primary Hex | Dark Text Hex | Soft Tint Band Hex | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Anthropic Clay** *(Signature)* | `#D97757` | `#B85233` | `#F7EDE8` | Core takeaway, focal nodes, evolution arrows, highlight scatter points/bars |
| **Cobalt Blue** *(Contrast / Flow)* | `#3987E5` (`#5C8DC4` softer) | `#2463AE` | `#E7EEF6` | Active pipeline steps, business/secondary track, output expansion bars |
| **Muted Fig / Soft Terracotta** *(Risk / Cut)* | `#C46686` / `#C45746` | `#9F3F5E` / `#A84233` | `#F8ECEF` / `#FAF0EE` | Observed failure lollipops, cost-cut bars, regressions (replaces harsh `#B83333`) |
| **Warm Sage-Olive** *(Verified / Final)* | `#5E8A6A` / `#788C5D` | `#3B6147` | `#EDF3EE` | Verified paths, converged final architecture, safe islands, median curves |

> **Single-Figure Color Discipline:** Never put 4–5 bright accents on one canvas. Choose **one pair** + warm grays:
> - Evolution / Comparison: `Clay (#D97757)` + `Sage-Olive (#5E8A6A)` (or `Cobalt Blue #3987E5`)
> - Pipeline + Failures: `Cobalt Blue (#3987E5)` + `Soft Terracotta (#C45746)`
> - Quantitative Breakdown: `Cobalt Blue (#3987E5)` + `Clay (#D97757)` (+ `Fig #C46686` only when 3 distinct series exist) + `Warm Gray (#73726C)`

---

## 2. Geometry & Spacing Scale

Use a standard canvas width of **`820px`** (`viewBox="0 0 820 H"` with explicit `width="820" height="H"`):

- **Rounded outer mat**: `<rect x="0" y="0" width="820" height="H" rx="14" fill="#E8E6DC"/>`
- **Top header policy (Zero Redundant Header Text)**:
  - **PDF / captioned figures (default — Headerless Symmetric Mat)**: omit top title text completely so nothing duplicates `图 X` / `Figure X` below; inner stage starts at `x="16" y="16" width="788" height="H-32"`.
  - **Standalone charts/PNGs (Single-Line Headline Only)**: `48px` top band holding **ONE** concise centered headline (`y="33"`, `15px` Bold `#141413`, `<= 14` CJK chars / `4–8` English words); inner stage starts at `x="16" y="48" width="788"`. **Strictly forbidden**: `FIG XX · ...` eyebrows and explanatory subtitle sentences under the title!
- **Stacked multi-stage gap** (e.g., Archetype B top strip + bottom chart): `14px` vertical mat strip showing between stages.
- **Corner radii**:
  - Outer gallery mat: `rx="14"`
  - Inner stage card (`#FAFAF8`): `rx="12"`
  - Borderless soft tint band / sub-zone: `rx="10"`
  - Step cards (`#FFFFFF` / soft tinted): `rx="8"`
  - Small inline badges / bar tips: `rx="4"`–`6"`
- **Stroke weights** (lighter and calmer):
  - Main chart trend line: `2.2px–2.5px` (`stroke-linecap="round"`)
  - Primary focal card / converged zone outline: `1.3px–1.5px`
  - Standard step cards, arrows, lollipop stems: `0.9px–1.2px`
  - Axes, leader lines, whisper gridlines: `0.8px–1.0px`
- **Padding & Gutters**:
  - Minimum `14–16px` horizontal padding inside every rounded box containing text.
  - Minimum `16–20px` gutter between side-by-side zones.
  - **Zero** `feDropShadow` filters, **zero** heavy dark/black or blood-red solid pill headers perched on boxes.

---

## 3. Cross-Platform Typography Scale (820px Canvas)

- **Sans Stack (Latin + CJK)**: `font-family="Helvetica Neue, Inter, PingFang SC, Hiragino Sans GB, Noto Sans CJK SC, STHeiti, sans-serif"`
- **Monospace Stack** (code, JSON, SQL, byte offsets): `font-family="Maple Mono NF CN, JetBrains Mono, DejaVu Sans Mono, monospace"`

| Element | Font Size | Weight | Color |
| :--- | :--- | :--- | :--- |
| Mat Top Title | `15.0px–16.0px` | `700` | `#141413` |
| Zone / Panel Heading | `12.0px–12.8px` | `700` (+ `400` `#73726C` qualifier) | `#141413` |
| Big Direct Chart Anchor (`347 ms`, `55%`) | `15.5px–18.0px` | `700` | `#141413` |
| Step Card Title / Bold Callout | `11.0px–11.5px` | `700` | `#141413` |
| Body / Subtitle / Axis / Lollipop Caption | **`10.2px–10.8px`** *(floor `10.0px`)* | `400` or `600` | `#3A3935` or `#73726C` |
| Inline Soft Badge / Micro Annotation | `9.8px–10.2px` | `600` or `700` | Dark accent on soft tint |

### Language & Label Guidelines (Visual-First, Anti-Text-Stacking)
- **Visual encoding carries the meaning; text only anchors it**: Never treat SVG boxes as mini paragraphs or repackaged bullet lists. If a diagram still looks like "cards full of sentences" when you squint past the text, replace text walls with visual primitives (proportional bars/areas, 2D axes, forks/bypasses, boundaries, dot density, aligned diffs, or clean directional arrows).
- **Consistent with document language**: Use **concise, natural Chinese + standard English technical terms** (`ReadView`, `WAL`, `P99`, `16 KB`, `ENOTCONN`) when the host PDF/document is Chinese (default in `print-study-pdf`), and **plain, everyday English + exact technical terms** when the host PDF/document is English (e.g., `use english`).
- **Strict text budget per element (keep cards airy, never pack prose into boxes)**:
  - Max **1 short bold title (2–6 words) + 1–2 concise anchor phrases/numbers** per node (`>= 10.2px`). Never write multi-sentence explanations inside cards—put explanation in surrounding prose or the figure caption, and let the graphic's geometry speak in 3 seconds.

---

## 4. Standard Arrow Markers (`<defs>`)

Always use clean open-chevron stroke markers (lighter and calmer than heavy solid triangles):

```xml
<marker id="arr-muted" viewBox="0 0 10 8" refX="8.5" refY="4" markerWidth="6.5" markerHeight="5.5" orient="auto">
  <path d="M1,1 L8.5,4 L1,7" fill="none" stroke="#73726C" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
</marker>
<marker id="arr-clay" viewBox="0 0 10 8" refX="8.5" refY="4" markerWidth="6.5" markerHeight="5.5" orient="auto">
  <path d="M1,1 L8.5,4 L1,7" fill="none" stroke="#D97757" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</marker>
<marker id="arr-sage" viewBox="0 0 10 8" refX="8.5" refY="4" markerWidth="6.5" markerHeight="5.5" orient="auto">
  <path d="M1,1 L8.5,4 L1,7" fill="none" stroke="#5E8A6A" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</marker>
```

---

## 5. Retina PNG & Vector PDF Export Settings

- **PNG (default for Markdown, Obsidian, Slides, Blogs, READMEs)**:
  - Render via `scripts/render_diagram.py -f png -z 2` → produces a razor-sharp **1640px-wide** Retina PNG (exact 1:1 visual twin of the SVG). Use `-z 3` (2460px) for presentation slides or ultra-dense charts.
- **PDF (for LaTeX / `print-study-pdf`)**:
  - Render via `scripts/render_diagram.py -f pdf` → 100% lossless vector paths and embedded text glyphs.
