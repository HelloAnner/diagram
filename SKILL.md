---
name: diagram
description: >-
  Design and render unified Warm-Stone Editorial SVG diagrams and crisp Retina
  PNG charts modeled directly on Anthropic Research's `working-with-ai` visual
  language (rounded warm-stone gallery mat #E8E6DC—headerless by default in PDFs
  with zero FIG XX eyebrows or subtitle bloat—framing a bright-warm rounded inner
  stage #FAFAF8, borderless soft tint bands #F7EDE8 / #E7EEF6 / #EDF3EE /
  #F2F0E8, and <= 2 restrained organic accents per figure:
  Anthropic Clay #D97757, Cobalt Blue #3987E5, Muted Fig #C46686, Warm Sage-Olive
  #5E8A6A; zero drop shadows, zero heavy dark/blood-red pill headers, zero
  buzzword boxes). Diagrams MUST be true visual-spatial encoding—producing a
  concept from a distinct visual angle (position, proportion, scale, topology,
  alignment, density, or flow)—NEVER text-in-boxes or a repackaged prose
  summary (图是可视化的体现，不是文字的堆砌，是另一个可视化的角度产出概念，不是把文字换一个方式表达). Use whenever creating technical diagrams, architecture
  diagrams, request/data pipelines, state-space or coverage matrices,
  before/after parallel comparisons, nested feedback loops, annotated
  time-series charts, or small-multiples sparklines—whether the final output is
  SVG, PNG, or vector PDF (for Markdown, Obsidian, slides, blogs, READMEs, or
  print-study-pdf). Labels inside diagrams match the language of the host PDF,
  document, or conversation context (concise, natural Chinese + standard English
  tech terms for Chinese PDFs/docs; plain, direct, precise English when the PDF
  or document is in English, e.g., `use english`). Always authors clean semantic
  SVG first and renders pixel-identical high-DPI PNG/PDF via
  scripts/render_diagram.py so SVG and PNG outputs share one consistent
  aesthetic across all machines and projects.
---

# Warm-Stone Editorial SVG & PNG Diagrams (`diagram`)

A single source of truth for **publication-grade technical diagrams and data charts** in both **SVG** and **high-DPI Retina PNG** (plus lossless vector PDF), aligned directly to **Anthropic Research's `working-with-ai` editorial visual language** across every agent and machine.

> **One Source, Two Formats (SVG & PNG Identical):** Always author the diagram as **clean, semantic vector SVG** first, then export crisp Retina PNG (`-f png -z 2`) and/or vector PDF (`-f pdf` or `-f both`) via [render_diagram.py](./scripts/render_diagram.py). Never fall back to mismatched raster generators or unstyled raw charts—both `.svg` and `.png` outputs stay 100% unified in Warm-Stone Editorial style.

## Signature Visual Identity (Non-Negotiable Rules)

0. **True Visualization, NEVER Text-in-Boxes (第一铁律：图是可视化的体现，不是文字的堆砌)**
   - **图是另一个可视化的角度产出概念，绝不是把文字换一种方式（套个框、分几栏）再表达一遍。** Prose explains linearly; a diagram earns its space ONLY when it encodes insight visually through **spatial position (2D coordinates/quadrants), magnitude & proportion (bar length, bubble area, traffic split width), topology & boundaries (forks, bypasses, walls, containment, failure lollipops pinned to exact hops), alignment (parallel-track diff), density (dot-grid coverage/blind spots), or nesting (multi-timescale loops)**.
   - **Ban "PPT box-wall" / text-stacking anti-patterns (严禁框墙式文字搬运)**: NEVER take 3–4 paragraphs or bullet points from the article and stuff them into equal-sized rectangular cards stacked in columns. If a reader still has to read sentences line-by-line inside boxes to grasp the point, it is *typeset text wearing borders*, NOT a diagram—scrap it and re-encode the concept visually.
   - **The Squint / Blur Test (眯眼去字检验)**: Blur or mentally erase all text inside the figure. Can you *still* see the core claim in 2 seconds from geometry alone (e.g., an 80/20 bypass split, a 17× bar drop, an upward scatter trend, a wall blocking a syscall, an island of tested dots inside a sea of missed ones)? If blurring leaves only "three identical boxes filled with lines of text", redesign before rendering.
   - **Labels are anchors, not paragraphs**: Text inside a diagram exists strictly to anchor visual elements (short 2–6 word labels + exact numbers/units like `347 ms`, `80%`, `14–17×`), never 3–4 full descriptive sentences per card.

1. **Rounded Warm-Stone Mat (`#E8E6DC`) + Zero Redundant Header Text + Bright-Warm Stage (`#FAFAF8`)**:
   - Every graphic starts with a **rounded Warm Stone outer gallery mat (`#E8E6DC`, `rx="14"`)** that pairs seamlessly with Anthropic's `#FAF9F5` warm ivory digital paper.
   - **STRICTLY BAN redundant multi-line SVG top headers (严禁图顶三件套冗余文字)**: NEVER put `FIG 04 · ENGLISH KICKER` eyebrows, duplicate figure numbers, long colon-stuffed titles, or explanatory subtitle sentences in the top mat!
     - **Embedded in a PDF / captioned document (`print-study-pdf`) — Headerless Symmetric Mat (default)**: omit the SVG title band entirely (`stage` starts directly at `x="16" y="16"`, `16px` uniform mat padding on all 4 sides) so nothing duplicates the `图 X` / `Figure X` caption below.
     - **Standalone PNG / data chart**: allow **at most ONE ultra-short centered headline** (`<= 14` Chinese chars / `4–8` English words, `15px` bold `#141413` at `y="33"`, stage at `y="48"`)—zero eyebrow above it, zero subtitle sentence below it.
   - Place one or more **bright-warm rounded inner stages (`#FAFAF8`, `rx="12"`)** inside the mat (`x="16"`, `16px` side/bottom margin).
   - Group regions using **borderless soft tint bands** (`#F7EDE8` clay tint, `#E7EEF6` blue tint, `#EDF3EE` sage tint, `#F2F0E8` warm oatmeal) and whisper hairlines (`#D8D5CB`, `0.8–1.0px`) instead of three layers of thick colored borders.
   - **Zero drop shadows (`feDropShadow`), zero heavy dark/blood-red solid pill headers perched on boxes, zero high-saturation purple pills, and zero neon gradients.**
2. **Restrained Organic Palette — Strict `<= 2` Accents Per Figure** (full token table in [palette-and-tokens.md](./references/palette-and-tokens.md)):
   - **Warm Charcoal Ink Ramp**: `#141413` (titles, big anchor numbers) · `#3A3935` (node body text) · `#73726C` (subtitles, axes, arrows, neutral baseline bars)
   - **Anthropic Clay (Primary Highlight)**: `#D97757` (`#B85233` dark text) + `#F7EDE8` tint band (core thesis, evolution arrows, focal data points)
   - **Cobalt Blue (Contrast / Flow)**: `#3987E5` (`#2463AE` dark text) + `#E7EEF6` tint band (active pipeline steps, comparison track, business/secondary series)
   - **Muted Fig / Soft Terracotta (Risk / Cut / Failure)**: `#C46686` / `#C45746` + `#F8ECEF` / `#FAF0EE` tint (failure lollipops, cost cuts, regressions—replaces harsh `#B83333`)
   - **Warm Sage-Olive (Verified / Final)**: `#5E8A6A` / `#788C5D` (`#3B6147` dark text) + `#EDF3EE` tint band (verified paths, final converged architecture, safe islands, median curves)
   - **Discipline**: Every figure uses **at most 2 organic accent colors + warm neutral grays** (e.g., Clay + Cobalt Blue, or Sage-Olive + Clay). Never mix 4–5 bright colors on one canvas.
3. **One Clear Story Per Figure — Readable Scale (`>= 10.2px`) & Zero Buzzword Boxes**:
   - Never draw generic boxes labeled `Core Engine`, `Smart Hub`, or `Data Loop`.
   - Every node, lollipop, dot, and annotation must carry **concrete domain signal**: exact component names, latencies, failure modes, counts, or thresholds (`347 ms`, `64Mi OOM (69 s)`, `¥28,080 → ¥1,656`).
   - Keep minimum text size at **`>= 10.2px`** on an `820px` canvas (at most 1 bold title + 2 concise short lines per card), with generous internal padding so figures breathe effortlessly.
4. **Match the Host PDF / Document Language**:
   - Keep diagram label language **consistent with the PDF or surrounding document**:
     - **Chinese PDFs / docs / notes (default in Chinese contexts & default `print-study-pdf`)**: write concise, natural **Chinese** labels (no AI clichés or translationese), keeping standard English technical terms, metrics, and error codes intact (`ReadView`, `WAL`, `P99`, `16 KB`, `ENOTCONN`).
     - **English PDFs / docs (e.g., `print-study-pdf` with explicit `use english`)**: write crisp, simple **plain English** labels—common everyday words + exact technical terms, bold 2–4 word titles + muted 1-line subtitles, never ornate or wordy.
   - Always use the cross-platform Latin + CJK font stack (`Helvetica Neue, Inter, PingFang SC, Hiragino Sans GB, Noto Sans CJK SC, STHeiti, sans-serif`) so both Chinese and English diagrams render crisply across macOS and Linux.

## Six Core Storytelling Archetypes

Before writing any `<svg>`, pick the archetype from [archetypes.md](./references/archetypes.md) that matches the idea you are illustrating:

| Archetype | Reference Example | Best Used When Explaining... |
| :--- | :--- | :--- |
| **A. Annotated Pipeline + Failure Lollipops** | [01-pipeline-lollipops.svg](./examples/01-pipeline-lollipops.svg) | Request/data lifecycles, system paths, and concrete failure modes along each step (solid muted-clay dot = observed bug; hollow ring = prevented risk) |
| **B. Two-Tier Context Strip + Time-Series Chart** | [02-timeseries-context.svg](./examples/02-timeseries-context.svg) | Rollout curves, parity/latency trajectories over time, showing *which pipeline slice* is measured on top and honest regressions/phases below |
| **C. State-Space / Coverage Dot-Grid Matrix** | [03-dotgrid-matrix.svg](./examples/03-dotgrid-matrix.svg) | Combinatorial explosion, test coverage blind spots, lock/key-space contention, or clustering bugs from raw noise |
| **D. Aligned Parallel Tracks / Clean Arrow Comparisons** | [04-parallel-diff.svg](./examples/04-parallel-diff.svg) | Old vs. new pipelines, stack comparisons with borderless tint bands, role/architecture shifts (clean clay arrows without box clutter), or checkpoint diff zoom |
| **E. Nested Multi-Timescale Feedback Loops** | [05-nested-loops.svg](./examples/05-nested-loops.svg) | Layered control loops (Inner/Outer/Memory), architectural shells, and dim-and-focus zoom-in progressions |
| **F. Small-Multiples Sparklines & Grouped Organic Bars** | [06-small-multiples.svg](./examples/06-small-multiples.svg) | Before/after performance outcomes (CPU, memory, latency deltas) or clean direct-labeled horizontal/vertical bar charts (Cobalt Blue, Fig, Clay, Warm Gray) |

## End-to-End Workflow

### Step 1: Pick the Visual Angle, Archetype, Palette Pair (<= 2 Accents) & Concrete Data Points
1. **Find the visual-spatial angle first (NOT a text summary)**: Ask *"What relationship here is 10× clearer as geometry than as sentences?"*—proportion/scale (`17×` bar drop, `80/20` traffic fork), 2D coordinates (scatter/quadrant), boundary/containment (kernel wall, nested loops), topology (bypass vs. hot path + pinned failure lollipops), or coverage density (dot-grid blind spots). If the idea is just a list of prose points, do NOT draw a box-wall; either reframe it into a true visual encoding or keep it as prose/table.
2. Pick **at most 2 organic accent colors** (e.g., `Clay + Cobalt Blue` or `Sage-Olive + Clay`) plus warm grays.
3. Match the **SVG label language** to the host PDF or document (Chinese PDF/doc → concise natural Chinese + standard English tech terms; English PDF/doc or `use english` → plain, precise English).
4. Select one of the 6 archetypes in [archetypes.md](./references/archetypes.md) and distill every text label down to ultra-short anchors + hard numbers (never full prose paragraphs inside cards).

### Step 2: Author Clean Semantic SVG
- Standard canvas width: **`viewBox="0 0 820 H"`** (explicit `width="820" height="H"` attributes).
- Start with rounded outer mat `<rect x="0" y="0" width="820" height="H" rx="14" fill="#E8E6DC"/>`:
  - **For PDF / captioned figures (default)**: headerless symmetric mat — start the bright-warm inner stage directly at `x="16" y="16"` (`height="H-32"`, `rx="12"`, `fill="#FAFAF8"`).
  - **For standalone charts/PNGs needing a title**: ONE concise centered headline (`y="33"`, `15px` bold `#141413`, `<= 14` CJK chars / `4–8` English words) and start the stage at `y="48"`. NEVER add `FIG XX` eyebrows or subtitle sentences!
- Follow exact hex colors, hairline strokes (`0.9–1.1px`), soft tint bands, and `>= 10.2px` typography scale in [palette-and-tokens.md](./references/palette-and-tokens.md).
- Leave generous horizontal padding (`>= 14–16px` inside cards) and clean gutters (`>= 16–20px` between zones).

### Step 3: Validate & Export SVG → Retina PNG / Vector PDF
First verify the local renderer on a new host (`python3 <skill-dir>/scripts/render_diagram.py --check-env`), then render:

```bash
# Export crisp 2x Retina PNG with strict quality gate (1640px wide for an 820px SVG)
python3 <skill-dir>/scripts/render_diagram.py diagram.svg -f png -z 2 --strict -o diagram.png

# Export both Retina PNG and lossless vector PDF (e.g., for Markdown + LaTeX)
python3 <skill-dir>/scripts/render_diagram.py diagram.svg -f both -z 2 --strict -o ./out/

# Batch-render an entire directory of SVGs with strict validation
python3 <skill-dir>/scripts/render_diagram.py ./figures/ -f png -z 2 --strict -o ./assets/
```

### Step 4: Mandatory Visual QA Before Delivery
Always inspect every rendered `.png` using `read_file` before delivering or embedding:
1. **True Visualization Gate (Squint / Blur Test — Pass/Fail)**: Squint at the image so text blurs out. Does the geometry alone (positions, bar/bubble proportions, forks, walls, nesting, dot density, arrows) express a distinct visual concept that prose cannot? Reject and redesign any "text-in-boxes" layout where cards merely restate article paragraphs.
2. **Zero text collisions, clipping, or tiny cramped text**: check mat title, card subtitles (`>= 10.2px`), axis labels, and lollipop captions; confirm diagram labels match the host PDF/document language.
3. **Exact Anthropic Warm-Stone craft & Zero Redundant Header**: confirm rounded `#E8E6DC` mat + `#FAFAF8` bright-warm stage, **ZERO** `FIG XX` eyebrows or subtitle sentences duplicating the caption (headerless symmetric mat for PDFs, or at most one short thesis line for standalone charts), `<= 2` organic accents, borderless soft tint bands, zero heavy dark pills, and zero drop shadows.
4. **Instant 3-second clarity**: confirm a reader immediately grasps the thesis, anchors, and contrast without squinting.

## Composable Workflow
- Pair with **`print-study-pdf`** to embed rounded Warm-Stone diagrams seamlessly onto Anthropic's `#FAF9F5` warm ivory digital PDF pages, keeping diagram label language aligned with the PDF prose language (Chinese by default; plain English on `use english`).
- Pair with **`tech-narrative`** to anchor every diagram in real engineering mechanisms, regressions, and verifiable numbers.
