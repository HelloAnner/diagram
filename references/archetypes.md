# Six Warm-Stone Storytelling Archetypes (Design Blueprints)

Pick the archetype whose spatial structure mirrors the reader's mental model. Complete, verified `.svg` implementations of all six archetypes live in [`../examples/`](../examples/).

> **Language-Agnostic Blueprints:** Every archetype below adapts to the language of its surrounding document or user context—use concise Chinese + natural English tech terms for Chinese articles/notes (see [`07-zh-pipeline-lollipops.svg`](../examples/07-zh-pipeline-lollipops.svg)), and crisp plain English for English documents (such as `print-study-pdf`).

---

## Archetype A — Annotated Pipeline + Failure Lollipops
*Reference: [`01-pipeline-lollipops.svg`](../examples/01-pipeline-lollipops.svg)*

- **When to use**: Explaining an end-to-end request/data path and the specific bugs, latency traps, or invariants attached to each stage.
- **Spatial anatomy**:
  1. Single cream-white stage (`#FAF9F5`, `rx="14"`) inside warm-stone mat (`#E8E5DC`).
  2. Two warm oatmeal zones (`#EAE7DF`, `rx="12"`) flanking a central unchanged neutral anchor capsule (`#EAE7DF`, `#9C978B` stroke).
  3. Optional crisp terracotta headline pill (`#B83333`, `rx="12"`, white bold text) perched straddling the top edge of one zone.
  4. Horizontal sequence of soft sky-blue step cards (`#EAF2FB` fill, `#3B76B8` stroke, `rx="9"`) with bold 2-word title + muted 2-line description.
  5. **Failure Lollipops** hanging straight down from each card (`1.4px` `#B83B35` stem):
     - **Solid crimson dot (`r="6"`, `#B83B35`)**: observed production failure or bug.
     - **Hollow crimson ring (`r="6"`, `#EAE7DF` fill, `2px` `#B83B35` stroke)**: failure mode prevented by design.
     - Crisp 3-line concrete caption centered directly underneath each dot.

---

## Archetype B — Two-Tier Context Strip + Annotated Time-Series Chart
*Reference: [`02-timeseries-context.svg`](../examples/02-timeseries-context.svg)*

- **When to use**: Presenting empirical time-series metrics (parity, latency, error rate, throughput) across a rollout while showing *which exact segment of the system* is being measured.
- **Spatial anatomy**:
  1. **Top mini-stage** (`height ~82px`, `rx="14"`): compact horizontal pipeline where the measured segment is wrapped in a soft mint box (`#E4F2EC` fill, `#1B7F5C` `1.6px` border) labeled `Hot path: measured here`, while downstream components sit neutral or in a dashed `#B8B3A6` box (`verified separately`).
  2. **Bottom chart stage** (`rx="14"`):
     - Clean L-axes (`#6E6B64`, `1.1px`, zero top/right spines, zero noisy gridlines).
     - Pale emerald area wash (`#E4F2EC`) underneath a bold `2.6px` Forest Emerald (`#1B7F5C`) median/smoothed line + translucent daily scatter dots (`fill-opacity="0.42"`).
     - Big bold endpoint/trough numbers (`16.5px` bold `#1F1E1C`) with solid dark anchor circles (`r="4.6"`).
     - Hairline leader-line annotations explaining inflections and regressions honestly (`Indexes roll out`, `Two dips from missing index`).
     - Warm oatmeal legend pill (`#EAE7DF`) + **bottom phase bar** below the x-axis showing traffic/scope phases (`Canary` → `Full production cluster`).

---

## Archetype C — State-Space / Coverage Dot-Grid Matrix
*Reference: [`03-dotgrid-matrix.svg`](../examples/03-dotgrid-matrix.svg)*

- **When to use**: Explaining why unit/staging tests or naive policies miss combinatorial production edge cases, lock-range contention, or high-dimensional failure spaces.
- **Spatial anatomy**:
  1. Left panel: structural comparison contrasting a clean local check (small white/emerald island inside a `5×5` putty grid) against an expanded/coupled footprint (lavender wrapper `#F2EEFD` + dashed scope box enclosing hollow crimson risk rings).
  2. Right panel: large warm putty dot-grid (`#D6D2C7`, `rx="10"`, `15×8` faint `#A6A194` dots).
     - Left edge holds small white emerald-bordered islands (`#FFFFFF`, `#1B7F5C` stroke) enclosing green tested/safe dots.
     - Right side scatters hollow crimson rings (`#B83B35` `1.9px` stroke) across the untested combinatorial space.
     - Bottom directional axis: `simple cases ──────▶ production combinations`.

---

## Archetype D — Aligned Parallel Tracks + Checkpoint / Diff Zoom
*Reference: [`04-parallel-diff.svg`](../examples/04-parallel-diff.svg)*

- **When to use**: Comparing two parallel implementations (`Old` vs. `New`, `Python` vs. `Rust`, `Primary` vs. `Shadow`), showing exact checkpoint parity and zooming into the exact byte/field where divergence occurred.
- **Spatial anatomy**:
  1. Top half: two horizontally aligned pipelines (neutral `#FFFFFF` old track above `#EAF2FB` sky-blue new track).
  2. Between aligned stages: green `Same` circles (`#1B7F5C`) until the first crimson `First to differ` dot (`#B83B35`)!
  3. Dashed horizontal divider leading to a **zoomed-in payload/record inspection band** showing exact piece numbers, byte offset (`Byte 17`), length equality (`190 and 190`), and a lavender downstream agent box (`#F2EEFD` / `#6D4DC7`) showing how the structured record feeds automated debugging without exposing private payload text.

---

## Archetype E — Nested Multi-Timescale Feedback Loops
*Reference: [`05-nested-loops.svg`](../examples/05-nested-loops.svg)*

- **When to use**: Explaining layered systems that operate across distinct timescales (e.g., sub-second local sandbox ⊂ hours/days production shadow traffic ⊂ ongoing human-review rules).
- **Spatial anatomy**:
  1. Three concentric rounded white frames (`#FAF9F5` / `#FFFFFF`, `#9C978B` `1.1px` stroke, `rx="12"`), nested right-to-left so each outer loop wraps the inner loop cleanly.
  2. Top-left of each frame holds a muted loop name (`Inner loop`, `Outer loop`, `Memory loop`) + bold guiding question (`Does this edit fix it?`, `Is it gone in production?`, `Why does it keep happening?`).
  3. Clean feedback arrows connect lavender action nodes (`Edit`), warm putty verification nodes (`Local checks`, `Live traffic`), and white review nodes.
  4. Bottom horizontal timescale arrow anchors the cadence (`Under a second` → `Hours or days` → `As corrections come in`) with caption `Each loop can catch what the one inside it misses`.
  5. **Dim-and-Focus Zoom Pattern**: When explaining a single loop in depth, keep the exact same 3-frame silhouette and dim the inactive loops (`opacity="0.28"`) while expanding the focal loop!

---

## Archetype F — Small-Multiples Metric Sparklines & Terracotta Bar Charts
*Reference: [`06-small-multiples.svg`](../examples/06-small-multiples.svg)*

- **When to use**: Summarizing multi-dimensional before/after performance improvements (CPU, memory, latency) or clean multi-period growth/throughput trends.
- **Spatial anatomy**:
  1. Three equal-width cream-white cards (`#FAF9F5`, `rx="12"`) side by side inside one warm-stone mat (`#E8E5DC`).
  2. Each card shows a muted metric title (`CPU used per request`), a bold headline delta (`about 70% less`), a normalized `0–100` chart with muted putty baseline fill (`#D6D2C7`), soft blue new-system area fill (`#7BAAD8`), crisp dark trend line (`#1F1E1C`), anchor dots, and a clean vertical downward delta arrow!
  3. For single-metric growth/throughput charts, use clean vertical terracotta-orange bars (`#C85A3E`, `rx="1.5"` top corners) on a single cream-white stage with whisper horizontal gridlines (`#E4E0D6`) and zero vertical gridlines.
