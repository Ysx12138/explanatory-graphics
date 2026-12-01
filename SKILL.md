---
name: explanatory-graphics
description: >-
  Generate Neo-Swiss editorial explanatory data graphics and SVG visual explanations
  following Edward Tufte's data-ink principles across 23 domain-agnostic forms
  (flow/filtering, timelines, comparisons, system structures, scale/proportion, and
  state/uncertainty). Use whenever the user wants visual explanations, technical
  diagrams, editorial data graphics, system behavior visualizations, or asks to
  replace generic flowchart boxes/arrows, fake UI mockups, or SaaS cards with crisp,
  high-information-density SVG illustrations and Swiss typographic plates.
---

# Explanatory Graphics

Design and generate **Neo-Swiss × Tufte Data-Ink explanatory graphics**: visual explanations where every line, dot, area, and tick encodes real quantitative or structural meaning — never generic boxes-and-arrows flowcharts, fake UI chrome, pill badges, or red/green status tropes.

> **Core rule:** Do not draw *containers* around prose; count what actually changes (samples, milliseconds, tiers, transitions, units) and let the geometry speak.

## When to Use This Skill

- Turning dense technical mechanics, bottlenecks, architecture layers, benchmarks, or behavioral comparisons into immediate visual intuition on web pages, case studies, essays, or technical reports.
- Replacing cheap "4 boxes connected by arrows" SVGs, decorative badges, or fake terminal/browser UI mockups with print-grade editorial charts.
- Picking the right visual encoding among **23 foundational graphic forms** and adapting one of the bundled abstract templates (`templates/categories/cat-*.html`).

## Workflow

### Step 1: Identify the Underlying Relation (Never Pick by Look First)

Ask: *What is the essence of what needs to be explained?* Route strictly to one of the 6 families, then pick the concrete form from [references/taxonomy-23.md](./references/taxonomy-23.md):

| Relation | Ask Yourself | Graphic Forms | Template File |
| :--- | :--- | :--- | :--- |
| **I. Flow & Filter** | Where do things come from, get filtered, split, or migrate? | `1.1` Bundle / Filter Flow · `1.2` Sankey · `1.3` Alluvial · `1.4` Branching Tree | [`cat-1-flow.html`](./templates/categories/cat-1-flow.html) |
| **II. Time** | When do events occur, how wide are gaps, and what decays? | `2.1` Tick Timeline · `2.2` Swimlane · `2.3` Barcode Strip · `2.4` Decay Curve · `2.5` Strata | [`cat-2-time.html`](./templates/categories/cat-2-time.html) |
| **III. Comparison** | How much changed before/after, across cohorts, or out of 100? | `3.1` Slope Graph · `3.2` Dumbbell · `3.3` Small Multiples · `3.4` Unit / Waffle | [`cat-3-compare.html`](./templates/categories/cat-3-compare.html) |
| **IV. Structure** | What are the layers, replaceability rings, dependencies, or slices? | `4.1` Exploded Layers · `4.2` Concentric Orbit · `4.3` Adjacency Matrix · `4.4` Cross-Section | [`cat-4-structure.html`](./templates/categories/cat-4-structure.html) |
| **V. Scale & Proportion** | How big is A vs B, how many units, and how does X split by Y? | `5.1` Nested Squares · `5.2` Isotype · `5.3` Mosaic Plot | [`cat-5-scale.html`](./templates/categories/cat-5-scale.html) |
| **VI. State & Uncertainty** | How do states loop/branch, where is the tail, and how wide is variance? | `6.1` State Transition Arcs · `6.2` Beeswarm Plot · `6.3` Confidence Band | [`cat-6-state.html`](./templates/categories/cat-6-state.html) |

### Step 2: Find the Countable Quantities

Before writing `<svg>`, extract concrete numbers or structural counts:
- **Prefer 38 meaningful hairlines over 4 empty boxes.** Density contrast itself communicates the point.
- Ensure every visual property maps directly to a data property: line count/dot count = sample size, width/area = volume, x-axis = sequence/time, color saturation/accent = the single anomaly or key outcome.
- If the user has not supplied real metrics yet, keep placeholder data realistic, internally consistent (e.g. flows conserve totals), and **explicitly mark it as illustrative** in the figure caption.

### Step 3: Enforce the Neo-Swiss Data-Ink Floor

Read [references/aesthetic-rules.md](./references/aesthetic-rules.md) before authoring any layout or SVG. Non-negotiable defaults:

1. **Grid & Framing**: 12-column Swiss grid (`24px` gutter). Asymmetric plate layout: metadata & title in left 3–4 columns, crisp SVG graphic in right 8–9 columns. Separate plates with `1px` hairlines and generous whitespace — zero shadow cards, zero nested cards.
2. **Typography Hierarchy (4 tiers max)**: Display serif (`64–96px`, weight `300`), Plate title serif (`24–28px`, weight `300`), Body sans (`15–17px`), Mono telemetry/axis labels (`11–13px`, tabular-nums, `<= 3` data clusters per view). Hang opening punctuation (`「`, `“`, `（`) outside the column edge.
3. **Palette**: Paper white `#ffffff`, ink `#0a0a0a` with opacity steps `0.90 / 0.62 / 0.42 / 0.14`, and **one accent only**: terracotta `#c2532a` (max 1–2 spots per plate). Never use green/red success/failure status colors or gradients.
4. **Print-Grade SVG Rules**: Stroke weights `0.75–1.5px`; `0–2px` corners (`rx <= 2`); direct labels next to lines/dots (no floating legend boxes); every graphic must carry a structured caption (`Fig. X — one sentence stating what the figure proves`).

### Step 4: Customize a Bundled Template or Author Fresh

1. Inspect the relevant category file under `templates/categories/` or open [`templates/index.html`](./templates/index.html) to review all 23 interactive reference specimens.
2. Re-use CSS tokens and grid classes from [`templates/tokens-and-grid.css`](./templates/tokens-and-grid.css). Keep SVG IDs unique if placing multiple charts on one page.
3. Add **narrative choreography motion** (never `sin(t)` perpetual jitter, never tacked-on crawling dots or sweeping playheads). Pick one of 4 narrative engines matched to the chart type — **Process Replay** (grow/reveal causal steps then rest 4.8–5.0s), **Mechanical Explode / Focus Reading** (compact ↔ exploded layers or calm column spotlight), **State Morph** (`Before → After` expansion or unit scan then rest 5.0s), or **Monte Carlo Sampling** (fixed static confidence bounds with live fading sample curves). Always register `(svg, stepFn, resetFn)` on `window.__EG_MOTION__.observe(...)` where `resetFn()` immediately renders the complete settled print state for `Motion: Static` and `prefers-reduced-motion: reduce`.
4. Reserve hover/click interactivity for revealing hidden provenance or exact sample telemetry (hover cross-highlighting, pure-text mode toggle, inline readout strip).

### Step 5: Verify Before Delivery

- Check **zero text clipping** (`text` elements stay cleanly inside SVG bounds, `overflow: visible` only as safety net) and **zero text-on-stroke collisions** (e.g., offset arc/ring labels into clear quadrants).
- Check `scrollWidth <= innerWidth` with zero horizontal overflow.
- Run [`scripts/build_catalog.py`](./scripts/build_catalog.py) `--check-only` on assembled HTML to verify zero duplicate element IDs and clean JS syntax (`node --check` when Node is present).
- Apply the 4 self-audit questions from [references/aesthetic-rules.md](./references/aesthetic-rules.md):
  1. Remove the accent color — does visual hierarchy still hold?
  2. Reading only the plate title and SVG — is the core event clear in 3 seconds?
  3. Delete one stroke or label — would someone miss it? If not, delete it.
  4. Printed on B&W A4 paper — does it read like a page from an artful monograph?
