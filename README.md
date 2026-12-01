# Explanatory Graphics

A Neo-Swiss & Edward Tufte **Data-Ink** Agent Skill and 23-form domain-agnostic SVG reference catalog for turning complex mechanisms, timings, structures, and distributions into crisp, editorial-grade visuals.

[中文文档](./README.zh-CN.md)

![Explanatory Graphics Cover & 23-Form Index](./assets/preview-cover.png)

## Why This Exists

Most AI-generated diagrams fall into the same trap: rounded SaaS cards, 4 hollow boxes connected by arrows, fake browser/terminal traffic lights, and red/green status pills. They illustrate *layout boxes* instead of *data*.

**Explanatory Graphics** enforces a strict editorial alternative:
- **Zero fake UI chrome**: no rounded pill badges, no card-in-card nesting, no shadows, and no red/green status tropes.
- **Monochrome Swiss typography + single accent**: crisp `#0a0a0a` ink ladder on `#ffffff` paper with restrained terracotta `#c2532a` focal highlights.
- **23 domain-agnostic SVG templates**: every chart focuses strictly on *what relationship it is built to explain* and *how visual marks encode quantity* — stripped of proprietary prose so you can inject your own numbers cleanly.
- **Narrative Choreography Motion**: viewport-triggered pacing without `sin(t)` perpetual jitter, distorted areas, or tacked-on crawling dots. Graphics play once cleanly and **rest completely still for `4.8–5.0s`** for effortless reading.

## Four Narrative Motion Engines

| Engine | Core Idea | Matched Forms |
| :--- | :--- | :--- |
| **1. Process Replay** | Grow causal trajectories or layer strata in sequence (`0.3–2.4s`), then rest `4.8–5.0s`. | Bundle / Filter Flow, Sankey, Alluvial, Branching Tree, Tick Timeline, Swimlane, Barcode, Decay Curve, Strata |
| **2. State Morph / Sequential Tally** | Unfold from baseline `Before` to exact `After` values, or reveal 2D splits (`X` width → `Y` height → `0%` gaps). | Slope Graph, Dumbbell, Small Multiples, Unit / Waffle, Nested Squares, Isotype, Mosaic |
| **3. Mechanical Explode & Focus** | Smoothly expand compact isometric layers to expose coupling pins, or spotlight matrix columns calmly one at a time. | Exploded Layers, Concentric Orbit, Adjacency Matrix, Cross-Section |
| **4. Monte Carlo Sampling** | Keep true confidence bounds **100% static**; draw live fading sample trajectories inside the bounds to prove convergence vs. scatter. | Confidence Band, Beeswarm Plot, Sparse State Transition Events |

Every template supports **hover lock** (pausing animation cleanly on inspection), `prefers-reduced-motion: reduce`, and a topbar **`Motion: On / Static`** switch that immediately resets all 23 figures to full print-ready state (`resetFn()`).

![Monte Carlo Confidence Band & Beeswarm Settled View](./assets/preview-motion.png)

![Exploded Isometric Layers in Static Print Mode](./assets/preview-state.png)

## The 23 Forms

| Category | Underlying Question | Included Forms |
| :--- | :--- | :--- |
| **I. Flow & Filter** | Where does volume originate, get gated, split, or migrate? | Bundle / Filter Flow · Sankey · Alluvial · Branching Tree |
| **II. Time** | When do events occur, how long are stalls, and what decays? | Tick Timeline · Swimlane · Barcode Strip · Decay Curve · Strata |
| **III. Comparison** | What changed before/after, across cohorts, or out of 100? | Slope Graph · Dumbbell · Small Multiples · Unit / Waffle Matrix |
| **IV. Structure** | How are tiers decoupled, ringed, coupled, or layered by depth? | Exploded Layers · Concentric Orbit · Adjacency Matrix · Cross-Section |
| **V. Scale & Proportion** | How disproportionate are shares, unit counts, and 2D splits? | Nested Squares · Isotype · Mosaic Plot |
| **VI. State & Uncertainty** | How do states loop/exit, and what variance hides behind means? | State Transition Arcs · Beeswarm Plot · Confidence Band |

## Installation

Clone directly into your agent's skills directory (compatible with Antigravity, Claude Code, Codex, OpenCode, and other `SKILL.md`-enabled tools):

```bash
# Global install (available across all projects)
git clone https://github.com/Ysx12138/explanatory-graphics.git ~/.agents/skills/explanatory-graphics

# Or workspace-level install
git clone https://github.com/Ysx12138/explanatory-graphics.git <your-project>/.agents/skills/explanatory-graphics
```

## Example Prompts

Once installed, ask your coding or design agent naturally:
- *"Use `explanatory-graphics` to explain how 40 candidate proposals get filtered down to 12 approved specs through our quality gate."*
- *"Replace this generic boxes-and-arrows architecture SVG with a Tufte-style exploded layer diagram and an adjacency matrix."*
- *"Build a Monte Carlo confidence band graphic showing latency variance before vs. after caching."*

## Preview Locally

Serve the repository root with any static server (no build step required) to inspect both the full 23-form index and the 3-specimen interactive motion showcase:

```bash
python3 -m http.server 8766
# Full 23-form interactive index:
#   http://localhost:8766/templates/index.html
# Standalone 3-specimen choreography showcase (Process Replay, Explode, Monte Carlo):
#   http://localhost:8766/examples/motion-prototype.html
```

## Build & Verify Templates

After editing any category fragment under `templates/categories/`, rebuild `templates/index.html` and audit plate count (`23`), duplicate IDs (`[]`), and inline JS syntax (`node --check` when Node.js is installed):

```bash
python3 scripts/build_catalog.py
# Or audit without modifying files:
python3 scripts/build_catalog.py --check-only
```

## Directory Layout

```text
explanatory-graphics/
├── SKILL.md                    # Core agent workflow & selection routing
├── README.md / README.zh-CN.md # Bilingual documentation
├── LICENSE                     # MIT License
├── assets/                     # Verified preview screenshots
├── examples/
│   └── motion-prototype.html   # Standalone 3-specimen interactive choreography showcase
├── references/
│   ├── aesthetic-rules.md      # Neo-Swiss, Tufte Data-Ink & narrative motion rules
│   └── taxonomy-23.md          # Full 23-form selection & visual encoding matrix
├── templates/
│   ├── index.html              # Self-contained 23-form catalog & __EG_MOTION__ scheduler
│   ├── tokens-and-grid.css     # Reusable CSS variables, 12-col Swiss grid & plate styles
│   └── categories/             # Standalone category snippets (cat-1 .. cat-6)
└── scripts/
    └── build_catalog.py        # Re-assembles index.html & audits IDs/scripts
```

## License

[MIT](./LICENSE)
