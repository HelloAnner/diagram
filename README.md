# `diagram` — Warm-Stone Editorial SVG & PNG Diagram Agent Skill

An [Agent Skill](https://agentskills.io/) that gives AI coding and writing agents one unified, publication-grade visual language for **both SVG and high-DPI Retina PNG** technical diagrams and data charts—modeled on **Anthropic Engineering's Warm-Stone editorial aesthetic**.

> **Composable suite:** Pairs seamlessly with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) (technical writing & causal structure) and [`HelloAnner/print-study-pdf`](https://github.com/HelloAnner/print-study-pdf) (English editorial A4 PDFs) so your prose, standalone SVG/PNG graphics, and long-form PDFs share one unmistakable visual identity.

---

## Showcase (All 6 Storytelling Archetypes)

<table>
  <tr>
    <th width="50%">A. Annotated Pipeline + Failure Lollipops</th>
    <th width="50%">B. Two-Tier Context Strip + Time-Series Chart</th>
  </tr>
  <tr>
    <td><img src="./assets/01-pipeline-lollipops.png" alt="Annotated pipeline with failure lollipops in Warm-Stone style" /></td>
    <td><img src="./assets/02-timeseries-context.png" alt="Two-tier pipeline context strip and emerald time-series chart" /></td>
  </tr>
  <tr>
    <th>C. State-Space / Coverage Dot-Grid Matrix</th>
    <th>D. Parallel Tracks + Byte-Offset Diff Zoom</th>
  </tr>
  <tr>
    <td><img src="./assets/03-dotgrid-matrix.png" alt="State-space dot-grid matrix contrasting safe point locks and deadlocks" /></td>
    <td><img src="./assets/04-parallel-diff.png" alt="Parallel tracks with checkpoint parity and byte-offset diff zoom" /></td>
  </tr>
  <tr>
    <th>E. Nested Multi-Timescale Feedback Loops</th>
    <th>F. Small-Multiples Metric Sparklines</th>
  </tr>
  <tr>
    <td><img src="./assets/05-nested-loops.png" alt="Nested inner, outer, and memory verification loops" /></td>
    <td><img src="./assets/06-small-multiples.png" alt="Three-card small-multiples sparklines comparing CPU, memory, and latency" /></td>
  </tr>
</table>

### Context-Driven Language (Chinese & English)

SVG label language automatically follows the surrounding body prose or user context—concise Chinese + natural English tech terms for Chinese articles/notes/slides, and plain English for English blogs or `print-study-pdf` monographs:

<p align="center">
  <img src="./assets/07-zh-pipeline-lollipops.png" width="76%" alt="Chinese-context Warm-Stone pipeline diagram with failure lollipops" />
</p>

---

## Why One Unified SVG → PNG / PDF Pipeline?

- **SVG and PNG are pixel-identical**: every diagram is authored once as crisp, semantic vector SVG (`viewBox="0 0 820 H"`) and exported to 2×/3× Retina PNG (for Markdown, Obsidian, Notion, Feishu/Lark, slides, READMEs) or lossless vector PDF (for LaTeX / `print-study-pdf`) via [`scripts/render_diagram.py`](./scripts/render_diagram.py).
- **Calm, recognizable Warm-Stone aesthetic**: warm stone gallery mat (`#E8E5DC`), rounded cream-white stage (`#FAF9F5`), warm oatmeal zones (`#EAE7DF`), putty dot-grid backdrops (`#D6D2C7`), and organic semantic accents (Forest Emerald `#1B7F5C`, Terracotta Crimson `#B83B35`, Soft Sky Blue `#3B76B8`, Editorial Lavender `#6D4DC7`)—zero muddy drop shadows, zero heavy dark banners, zero generic buzzword boxes.
- **Context-driven label language**: never hardcodes English-only; automatically matches Chinese prose (concise Chinese + standard English technical terms) or English prose (plain English) with one unified cross-platform Latin + CJK font stack.
- **Built-in validation**: `render_diagram.py` verifies XML validity, explicit `viewBox`, warm-stone mat consistency, and renderer/font availability across macOS, Linux, and Windows.

---

## Installation

Works with **Claude Code**, **Codex CLI**, **Cursor**, **Antigravity**, and any agent supporting `SKILL.md`.

### Via `skills` CLI

```bash
npx skills add HelloAnner/diagram
```

### Via Git Clone & Symlink

```bash
git clone https://github.com/HelloAnner/diagram.git ~/skills/diagram

# Symlink to the agent skill directories you use:
ln -sfn ~/skills/diagram ~/.agents/skills/diagram
ln -sfn ~/skills/diagram ~/.claude/skills/diagram
ln -sfn ~/skills/diagram ~/.codex/skills/diagram
ln -sfn ~/skills/diagram ~/.gemini/skills/diagram
```

---

## Quick Start

```bash
# Check SVG renderer (rsvg-convert or cairosvg) and system font resolution
python3 scripts/render_diagram.py --check-env

# Render a single SVG to 2x Retina PNG (1640px wide for 820px SVG)
python3 scripts/render_diagram.py examples/01-pipeline-lollipops.svg -f png -z 2 -o out.png

# Export both Retina PNG and lossless vector PDF
python3 scripts/render_diagram.py examples/02-timeseries-context.svg -f both -z 2 -o ./output/

# Batch-render all SVGs in a directory
python3 scripts/render_diagram.py examples/ -f png -z 2 -o assets/
```

---

## Repository Structure

```text
.
├── SKILL.md                           # Trigger rules, Warm-Stone design laws & Visual QA workflow
├── scripts/
│   └── render_diagram.py              # --check-env, SVG linter, Retina PNG & vector PDF renderer
├── references/
│   ├── palette-and-tokens.md          # Exact hex tokens, radii, strokes & cross-platform font stacks
│   └── archetypes.md                  # Structural blueprints for all 6 storytelling archetypes
├── examples/                          # Verified, copy-ready SVG archetype references (EN + ZH)
│   ├── 01-pipeline-lollipops.svg
│   ├── 02-timeseries-context.svg
│   ├── 03-dotgrid-matrix.svg
│   ├── 04-parallel-diff.svg
│   ├── 05-nested-loops.svg
│   ├── 06-small-multiples.svg
│   └── 07-zh-pipeline-lollipops.svg
├── assets/                            # Rendered 2x Retina PNG showcase previews
├── LICENSE
└── README.md
```

## License

[MIT](./LICENSE)
