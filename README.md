# `diagram` — Warm-Stone Editorial SVG & PNG Diagram Agent Skill

An [Agent Skill](https://agentskills.io/) that gives AI coding and writing agents one unified, publication-grade visual language for **both SVG and high-DPI Retina PNG** technical diagrams and data charts—modeled on **Anthropic Engineering's Warm-Stone editorial aesthetic**.

> **Composable suite:** Pairs seamlessly with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) (technical writing & causal structure) and [`HelloAnner/print-study-pdf`](https://github.com/HelloAnner/print-study-pdf) (editorial A4 PDFs) so your prose, standalone SVG/PNG graphics, and long-form PDFs share one unmistakable visual identity and consistent language.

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

---

## Why One Unified SVG → PNG / PDF Pipeline?

- **True visual-spatial encoding, never text-in-boxes**: diagrams produce concepts from a distinct visual perspective (2D coordinates, proportional magnitudes, topology/bypasses, containment walls, aligned diffs, dot-grid coverage)—never by repackaging prose paragraphs into rectangular card walls.
- **SVG and PNG are pixel-identical**: every diagram is authored once as crisp, semantic vector SVG (`viewBox="0 0 820 H"`) and exported to 2×/3× Retina PNG (for Markdown, Obsidian, Notion, Feishu/Lark, slides, READMEs) or lossless vector PDF (for LaTeX / `print-study-pdf`) via [`scripts/render_diagram.py`](./scripts/render_diagram.py).
- **Calm, recognizable Anthropic Warm-Stone aesthetic (`working-with-ai` aligned)**: rounded warm-stone gallery mat (`#E8E6DC`, `rx="14"`, headerless by default in PDFs with zero `FIG XX` eyebrows or subtitle bloat) framing a bright-warm inner stage (`#FAFAF8`, `rx="12"`), borderless soft tint bands (`#F7EDE8`, `#E7EEF6`, `#EDF3EE`, `#F2F0E8`), and `<= 2` restrained organic accents per figure (Anthropic Clay `#D97757`, Cobalt Blue `#3987E5`, Muted Fig `#C46686`, Warm Sage-Olive `#5E8A6A`)—zero muddy drop shadows, zero heavy dark/blood-red pill banners, zero generic buzzword boxes.
- **Language aligned with the document / PDF**: diagram labels automatically match the host PDF or document language (concise natural Chinese + standard English tech terms for Chinese PDFs/docs; plain, precise English for English PDFs/docs) with one unified cross-platform Latin + CJK font stack.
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
├── examples/                          # 6 verified, copy-ready SVG archetype references
│   ├── 01-pipeline-lollipops.svg
│   ├── 02-timeseries-context.svg
│   ├── 03-dotgrid-matrix.svg
│   ├── 04-parallel-diff.svg
│   ├── 05-nested-loops.svg
│   └── 06-small-multiples.svg
├── assets/                            # Rendered 2x Retina PNG showcase previews
├── LICENSE
└── README.md
```

## License

[MIT](./LICENSE)
