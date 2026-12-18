---
name: diagram
description: >-
  Design and render unified Warm-Stone Editorial SVG diagrams and crisp Retina
  PNG charts modeled on Anthropic Engineering's publication visual language
  (warm-stone gallery mat #E8E5DC, rounded cream-white stage #FAF9F5, warm
  oatmeal sub-zones #EAE7DF, muted forest emerald, terracotta crimson, sky
  blue, and soft lavender accents; zero drop shadows, zero dark banners, zero
  buzzword boxes). Use whenever creating technical diagrams, architecture
  diagrams, request/data pipelines, state-space or coverage matrices,
  before/after parallel comparisons, nested feedback loops, annotated
  time-series charts, or small-multiples sparklines—whether the final output is
  SVG, PNG, or vector PDF (for Markdown, Obsidian, slides, blogs, READMEs, or
  print-study-pdf). Diagram label language adapts to the surrounding body prose
  or user context (concise Chinese + English technical terms for Chinese docs/notes,
  plain English for English docs/monographs)—never assuming English-only. Always
  authors clean semantic SVG first and renders pixel-identical high-DPI PNG/PDF
  via scripts/render_diagram.py so SVG and PNG outputs share one consistent
  aesthetic across all machines and projects.
---

# Warm-Stone Editorial SVG & PNG Diagrams (`diagram`)

A single source of truth for **publication-grade technical diagrams and data charts** in both **SVG** and **high-DPI Retina PNG** (plus lossless vector PDF), engineered to guarantee identical, calm, Anthropic-Engineering-grade visual craft across every agent and machine.

> **One Source, Two Formats (SVG & PNG Identical):** Always author the diagram as **clean, semantic vector SVG** first, then export crisp Retina PNG (`-f png -z 2`) and/or vector PDF (`-f pdf` or `-f both`) via [render_diagram.py](./scripts/render_diagram.py). Never fall back to mismatched raster generators or unstyled raw charts—both `.svg` and `.png` outputs stay 100% unified in Warm-Stone Editorial style.

## Signature Visual Identity (Non-Negotiable Rules)

1. **Warm-Stone Gallery Mat + Cream-White Rounded Stage**:
   - Every graphic starts with a flat **Warm Stone outer mat (`#E8E5DC`)** (`14–16px` margin on all four sides) framing one or more **Cream-White rounded inner stages (`#FAF9F5`, `rx="14"`)**.
   - Grouped regions inside the stage sit on **Warm Oatmeal (`#EAE7DF`, `rx="12"`)**; dot-grid state spaces and baseline comparison backdrops sit on **Warm Putty (`#D6D2C7`, `rx="10"`)**.
   - **Zero drop shadows (`feDropShadow`), zero dark/black header bars, zero neon gradients, and zero heavy outer strokes.**
2. **Calm, Organic Semantic Palette** (full token table in [palette-and-tokens.md](./references/palette-and-tokens.md)):
   - **Warm Charcoal Ink**: `#1F1E1C` (bold headings, key anchors) & **Muted Stone**: `#6E6B64` (subtitles, axes, arrows)
   - **Forest Emerald**: `#1B7F5C` + soft mint `#E4F2EC` (verified paths, matches, primary trend lines, tested islands)
   - **Terracotta Crimson**: `#B83B35` / `#B83333` pill / `#C85A3E` bars (bugs, regressions, failure lollipops, missed cases, surge bars)
   - **Soft Sky Blue**: `#3B76B8` + `#EAF2FB` fill (active/new system stages, target architecture steps)
   - **Editorial Lavender**: `#6D4DC7` + `#F2EEFD` fill (agents, automation wrappers, control layers)
3. **One Clear Story Per Figure — Zero Buzzword Boxes**:
   - Never draw generic boxes labeled `Core Engine`, `Smart Hub`, `Data Loop`, or `核心中台`.
   - Every node, lollipop, dot, and annotation must carry **concrete domain signal**: exact component names, byte offsets, latencies, failure modes, counts, or thresholds (`A 1M limit read as 200K`, `20 options make over a million combinations`, `24% → 99.6%`).
   - Prefer **direct labeling** (big bold endpoint numbers, inline leader-line callouts, concrete 2-line captions under failure pins) over legend hunting.
4. **Context-Driven Language Match (Never Hardcode English-Only)**:
   - **Follow the language of the body prose / host document / user context** (unless the user explicitly specifies a label language):
     - **Chinese body / notes / posts / slides** (e.g., Chinese Markdown, Obsidian, Feishu/Lark, Chinese tech blogs): write concise, natural **Chinese** labels inside the SVG while keeping standard English technical identifiers, metrics, and acronyms intact (`API`, `P99`, `WAL`, `MVCC`, `ReadView`, `16 KB`, `ERROR 1213`). See [07-zh-pipeline-lollipops.svg](./examples/07-zh-pipeline-lollipops.svg).
     - **English body / English-only documents** (e.g., `print-study-pdf` monographs, English engineering blogs, English READMEs): write crisp, conversational **plain English** inside the SVG (bold 2–4 word titles + muted 1-line subtitles).
   - Always use the cross-platform Latin+CJK font stack (`Helvetica Neue, Inter, PingFang SC, Hiragino Sans GB, Noto Sans CJK SC, STHeiti, sans-serif`) whenever CJK text appears so `rsvg-convert` renders crisp glyphs across macOS and Linux.

## Six Core Storytelling Archetypes

Before writing any `<svg>`, pick the archetype from [archetypes.md](./references/archetypes.md) that matches the idea you are illustrating:

| Archetype | Reference Example | Best Used When Explaining... |
| :--- | :--- | :--- |
| **A. Annotated Pipeline + Failure Lollipops** | [01-pipeline-lollipops.svg](./examples/01-pipeline-lollipops.svg) | Request/data lifecycles, system paths, and concrete failure modes along each step (solid crimson dot = observed bug; hollow ring = prevented risk) |
| **B. Two-Tier Context Strip + Time-Series Chart** | [02-timeseries-context.svg](./examples/02-timeseries-context.svg) | Rollout curves, parity/latency trajectories over time, showing *which pipeline slice* is measured on top and honest regressions/phases below |
| **C. State-Space / Coverage Dot-Grid Matrix** | [03-dotgrid-matrix.svg](./examples/03-dotgrid-matrix.svg) | Combinatorial explosion, test coverage blind spots, lock/key-space contention, or clustering bugs from raw noise |
| **D. Aligned Parallel Tracks + Diff Zoom** | [04-parallel-diff.svg](./examples/04-parallel-diff.svg) | Old vs. new pipelines, partial vs. full migrations, boundary crossings, or pinpointing exact checkpoint/byte-offset divergence |
| **E. Nested Multi-Timescale Feedback Loops** | [05-nested-loops.svg](./examples/05-nested-loops.svg) | Layered control loops (Inner/Outer/Memory), architectural shells, and dim-and-focus zoom-in progressions |
| **F. Small-Multiples Sparklines & Terracotta Bars** | [06-small-multiples.svg](./examples/06-small-multiples.svg) | Before/after performance outcomes (CPU, memory, latency deltas) or clean growth/throughput bar charts |

## End-to-End Workflow

### Step 1: Pick the Archetype, Language & Concrete Data Points
1. Identify the **single core takeaway** the reader must grasp in 3 seconds.
2. Determine the **SVG label language** from the host document / surrounding body prose / conversation context (Chinese body → concise Chinese + standard English tech terms; English body or `print-study-pdf` → plain English; explicit user preference always wins).
3. Select one of the 6 archetypes in [archetypes.md](./references/archetypes.md) (or inspect the closest SVG in [examples/](./examples/), including [07-zh-pipeline-lollipops.svg](./examples/07-zh-pipeline-lollipops.svg) for Chinese layout cadence).
4. List every real name, number, threshold, or failure mode that will appear inside the figure—cut anything vague.

### Step 2: Author Clean Semantic SVG
- Standard canvas width: **`viewBox="0 0 820 H"`** (explicit `width="820" height="H"` attributes).
- Follow exact hex colors, corner radii (`rx="14"` stage, `rx="12"` sub-zone, `rx="9"` step card, `rx="10"` dot-grid), stroke weights (`1.2–1.6px`), and CJK/Latin font stacks in [palette-and-tokens.md](./references/palette-and-tokens.md).
- Leave generous horizontal padding (`>= 12–16px` inside cards) and clean gutters (`>= 16px` between zones) so neither English nor wider CJK characters ever clip or collide with arrows.

### Step 3: Validate & Export SVG → Retina PNG / Vector PDF
First verify the local renderer on a new host (`python3 <skill-dir>/scripts/render_diagram.py --check-env`), then render:

```bash
# Export crisp 2x Retina PNG (1640px wide for an 820px SVG)
python3 <skill-dir>/scripts/render_diagram.py diagram.svg -f png -z 2 -o diagram.png

# Export both Retina PNG and lossless vector PDF (e.g., for Markdown + LaTeX)
python3 <skill-dir>/scripts/render_diagram.py diagram.svg -f both -z 2 -o ./out/

# Batch-render an entire directory of SVGs to PNG
python3 <skill-dir>/scripts/render_diagram.py ./figures/ -f png -z 2 -o ./assets/
```

### Step 4: Mandatory Visual QA Before Delivery
Always inspect every rendered `.png` using `read_file` before delivering or embedding:
1. **Zero text collisions, clipping, or missing glyphs**: check titles vs. top-right legends, node subtitles vs. card borders, axis labels vs. data points, lollipop captions vs. neighbors, and confirm CJK/Latin text matches the surrounding document language with crisp font rendering (zero tofu boxes).
2. **Exact Warm-Stone aesthetic**: confirm warm-stone mat (`#E8E5DC`), cream-white stage (`#FAF9F5`), balanced symmetry, muted organic colors, and zero shadows/heavy dark fills.
3. **Instant 3-second clarity**: confirm a reader immediately understands the thesis, anchors, and contrast without squinting.

## Composable Workflow
- Pair with **`print-study-pdf`** to embed Warm-Stone diagrams seamlessly into English editorial A4 monographs (`-f pdf` or automatic SVG conversion inside `print-study-pdf/scripts/build_pdf.py`).
- Pair with **`tech-narrative`** to anchor every diagram in real engineering mechanisms, regressions, and verifiable numbers.
