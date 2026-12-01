# Explanatory Graphics

A Neo-Swiss & Edward Tufte **Data-Ink** skill and 23-form domain-agnostic reference catalog for turning complex mechanisms, timings, structures, and distributions into crisp, high-information-density SVG visuals.

[中文文档](./README.zh-CN.md)

![Explanatory Graphics Cover & Index](./assets/preview-cover.png)

## Why This Exists

Most AI-generated diagrams fall into the same trap: rounded SaaS cards, 4 hollow boxes connected by arrows, fake browser/terminal traffic lights, and red/green status pills. They illustrate *layout boxes* instead of *data*.

**Explanatory Graphics** enforces a strict editorial alternative:
- **Zero fake UI chrome**, zero pill badges, zero card-in-card nesting, zero status red/green.
- **Monochrome Swiss typography + one ink accent** (`#0a0a0a` on `#ffffff` + `#c2532a` terracotta).
- **23 ready-to-adapt abstract SVG templates** across 6 foundational relation types — completely stripped of domain jargon so you can plug in your own data directly.
- **Narrative Choreography Motion**: viewport-triggered, zero-jitter storytelling built on 4 engines — *Process Replay*, *Mechanical Explode / Focus Reading*, *State Morph*, and *Monte Carlo Sampling* — where each graphic plays cleanly and rests completely still for `4.8–5.0s` (with hover lock, `prefers-reduced-motion` support, and a topbar `Motion: On / Static` toggle).

![Monte Carlo Sampling & Beeswarm Settled Preview](./assets/preview-motion.png)

![State Transition Arc Diagram Preview](./assets/preview-state.png)

## The 23 Forms

1. **Flow & Filter** — Bundle / Filter Flow · Sankey · Alluvial · Branching Tree
2. **Time** — Tick Timeline · Swimlane · Barcode Strip · Decay Curve · Strata
3. **Comparison** — Slope Graph · Dumbbell · Small Multiples · Unit / Waffle Matrix
4. **Structure** — Exploded Layers · Concentric Orbit · Adjacency Matrix · Cross-Section
5. **Scale & Proportion** — Nested Squares · Isotype · Mosaic Plot
6. **State & Uncertainty** — State Transition Arcs · Beeswarm Plot · Confidence Band

## Installation

Clone directly into your agent's skills directory (works with Antigravity, Claude Code, Codex, OpenCode, and other `SKILL.md`-compatible agents):

```bash
# Global install
git clone https://github.com/Ysx12138/explanatory-graphics.git ~/.agents/skills/explanatory-graphics

# Or workspace-level install
git clone https://github.com/Ysx12138/explanatory-graphics.git <your-project>/.agents/skills/explanatory-graphics
```

## Preview the 23-Form Catalog

Open `templates/index.html` via any local static server (no build step required):

```bash
python3 -m http.server 8766 --directory templates
# Then open http://localhost:8766/index.html
```

## Build & Verify Templates

After editing any fragment under `templates/categories/`, rebuild `templates/index.html` and validate IDs, plate count (`23`), and inline JS syntax:

```bash
python3 scripts/build_catalog.py
# Or run checks without modifying files:
python3 scripts/build_catalog.py --check-only
```

## Directory Layout

```text
explanatory-graphics/
├── SKILL.md                    # Core agent workflow & constraints
├── README.md / README.zh-CN.md # Documentation
├── LICENSE                     # MIT
├── assets/                     # Preview screenshots
├── examples/
│   └── motion-prototype.html   # 3-specimen interactive motion pacing demo
├── references/
│   ├── aesthetic-rules.md      # Neo-Swiss & Tufte Data-Ink rules
│   └── taxonomy-23.md          # Full 23-form selection & encoding matrix
├── templates/
│   ├── index.html              # Self-contained interactive 23-form reference catalog
│   ├── tokens-and-grid.css     # Reusable CSS variables, 12-col Swiss grid & plate styles
│   └── categories/             # Standalone category snippets (cat-1 .. cat-6)
└── scripts/
    └── build_catalog.py        # Re-assembles index.html & audits IDs/scripts
```
