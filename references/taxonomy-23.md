# 23 Explanatory Graphic Forms: Selection Taxonomy

Always choose a graphic form by **what relationship needs to be understood**, not by visual novelty.

---

## I. Flow & Filter (`cat-1-flow.html`)
*Best for provenance, bottlenecks, conservation of volume, and branching propagation.*

| ID | Form | Use When Explaining… | Visual Encoding | Avoid When… |
| :--- | :--- | :--- | :--- | :--- |
| **1.1** | **Bundle / Filter Flow** (线束图) | Many discrete items enter a single threshold/gate and only a subset survive. | 1 line = 1 individual sample; spatial density drop before vs. after the vertical gate conveys selectivity without bars. | Items cannot be individually enumerated or intermediate stages have complex re-merging. |
| **1.2** | **Sankey Diagram** (桑基图) | Conserved volume flowing from multiple sources through a central hub into weighted outlets. | Band width & node bar height strictly proportional to quantity (`Σ in = Σ hub = Σ out`). | Flows do not sum to a conserved total or exceed ~8 outlets per column. |
| **1.3** | **Alluvial Diagram** (冲积图) | How the exact same cohort migrates and switches categories across discrete stages (`I → II → III`). | Continuous ribbons tie cohort segments across stages while maintaining constant total height. | Transitions happen continuously over arbitrary timestamps (use Timeline/Strata instead). |
| **1.4** | **Branching Tree** (分叉树 / 根系图) | One root trunk splitting hierarchically into branches and terminal leaves. | Cubic Bézier branching; stroke width decays down tiers; radial/left-to-right alignment preserves leaf parity. | Cross-branch dependencies form cycles (use Matrix or State Arcs). |

---

## II. Time (`cat-2-time.html`)
*Best for latency windows, multi-track concurrency, event bursts, decay, and cumulative evolution.*

| ID | Form | Use When Explaining… | Visual Encoding | Avoid When… |
| :--- | :--- | :--- | :--- | :--- |
| **2.1** | **Tick Timeline** (刻度时间轴) | Exact timestamps, phase ordering, and a silent gap vs. active confirmation window. | Calibrated horizontal axis; vertical ticks for milestones; diagonal hatch band highlights unverified/idle lag. | Showing 3+ parallel actors stepping simultaneously (use Swimlane). |
| **2.2** | **Swimlane** (泳道图) | Several tracks executing concurrently over one shared clock and who blocks whom. | Horizontal tracks aligned to a single shared time grid; hatched stall blocks + vertical handoff sync dashed lines. | Only one linear sequence exists. |
| **2.3** | **Barcode Strip** (条形码图) | When discrete anomalies occur along a long sequence and how dense bursts cluster. | Equal vertical ticks on a 1..N index strip; sparse white space vs. tight dark clusters reveal regime shifts instantly. | Quantitative magnitude per event varies wildly and matters more than frequency. |
| **2.4** | **Decay Curve** (衰减曲线) | Retention/fidelity degrading continuously over steps vs. being restored by periodic resets. | Continuous trajectory vs. dashed step-pulse trajectory over horizontal steps; shaded delta marks cumulative drift. | Fewer than 5 discrete checkpoints exist (use Slope Graph). |
| **2.5** | **Strata** (地层图) | Chronological layering of versions/epochs where older foundations persist underneath newer increments. | Stacked irregular geological horizons (`v0.1` bottom → `v0.4` top) with callout lines into specific stratum thicknesses. | Data does not accumulate layer-over-layer chronologically. |

---

## III. Comparison (`cat-3-compare.html`)
*Best for before/after deltas, paired condition gaps, multi-cohort anomalies, and exact headcounts.*

| ID | Form | Use When Explaining… | Visual Encoding | Avoid When… |
| :--- | :--- | :--- | :--- | :--- |
| **3.1** | **Slope Graph** (斜率图) | Paired before-vs-after rankings or shifts across multiple metrics simultaneously. | Two vertical axes joined by straight lines; slope angle directly encodes rate of gain/drop; accent isolates regressions. | More than ~7 crossing lines create unreadable spaghetti. |
| **3.2** | **Dumbbell Plot** (哑铃图) | Exact absolute gap between Condition A and Condition B across independent test cases. | Open dot (`A`) → solid dot (`B`) connected by bold delta bar with explicit `+Δ` / `-Δ` readout. | Only a single pair of numbers is compared. |
| **3.3** | **Small Multiples** (小多图) | Same metric shape repeated across several cohorts so one outlier pattern jumps out immediately. | Identical axes and scale shared across a grid of miniature line charts; subtle grid hairlines unify comparison. | Each cohort requires a completely different y-scale. |
| **3.4** | **Unit / Waffle Matrix** (点阵单位图) | Concrete hit/miss counts out of 100 (or `N`) where abstract percentages feel bloodless. | `10 × 10` matrix of crisp square units; each cell = 1% / 1 item; visual block contrast beats reading `46% vs 99%`. | Total denominator is unclear or non-integer fractions matter heavily. |

---

## IV. Structure (`cat-4-structure.html`)
*Best for architectural separation, core-vs-edge replaceability, sparse couplings, and latency/cost anatomy.*

| ID | Form | Use When Explaining… | Visual Encoding | Avoid When… |
| :--- | :--- | :--- | :--- | :--- |
| **4.1** | **Exploded Layers** (爆炸分层图) | How a system separates vertically into independent planes pinned by stable interfaces. | Isometric oblique planes stacked bottom (`L1 Core`) to top (`L3 Config`) joined by vertical dashed pin anchors. | Layers lack clear hierarchical order. |
| **4.2** | **Concentric Orbit** (同心环 / 轨道图) | What sits at the immutable core (`R0`) vs. swappable outer rings (`R3`), plus cross-layer probes. | Concentric solid/dashed rings graded by mutability; radial scale ruler + terracotta probe ray crossing rings. | Elements form linear chains rather than radial core/periphery tiers. |
| **4.3** | **Adjacency Matrix** (邻接矩阵) | Many-to-many dependencies between rows (`Modules`) and columns (`Targets`) without crossed wires. | Frameless hairline grid with binary/weighted glyphs (`●` strong, `○` optional, `●` core accent). | Graph is mostly a tree with very few cross-links. |
| **4.4** | **Cross-Section** (剖面图) | Vertical thickness/cost of layers traversed during a single request or stack slice. | Calibrated vertical ruler alongside proportional strata bands showing absolute share & percentage totaling `100%`. | Order of traversal or relative layer thickness does not matter. |

---

## V. Scale & Proportion (`cat-5-scale.html`)
*Best for true area ratios, discrete headcount parity, and two-dimensional composition splits.*

| ID | Form | Use When Explaining… | Visual Encoding | Avoid When… |
| :--- | :--- | :--- | :--- | :--- |
| **5.1** | **Nested Squares** (嵌套方块) | Stark order-of-magnitude ratios (`100%` container vs. `42%` part vs. `2.5%` core). | Side lengths scale as `√proportion` so visual area equals exact data share, with callout hairlines for sub-2% cores. | Showing > 4 non-nested sibling categories. |
| **5.2** | **Isotype** (象形单位图) | Exact countable entities grouped cleanly across sets without losing individual granularity. | Crisp minimal geometric glyphs (`1 glyph = 1 discrete unit`), structured in rows by group. | Quantities exceed ~100 units (switch to Waffle or Bar/Area). |
| **5.3** | **Mosaic Plot** (马赛克图 / Marimekko) | Joint 2D composition: Category `X` width × State `Y` height within each slice. | Full normalized rectangle (`100% × 100%`); column widths encode marginal `X` share, cell heights encode conditional `P(Y | X)`. | Marginal totals of `X` are equal or irrelevant. |

---

## VI. State & Uncertainty (`cat-6-state.html`)
*Best for non-linear state loops, long-tail variance behind averages, and confidence bounds.*

| ID | Form | Use When Explaining… | Visual Encoding | Avoid When… |
| :--- | :--- | :--- | :--- | :--- |
| **6.1** | **State Transition Arcs** (状态转移弧图) | Sequential main trunk plus exception branches, retry loops, and drop exits — without boxes. | Node dot area maps state volume; weighted Bézier arc stroke maps transition count; terracotta traces off-axis loops. | More than ~7 states create overlapping feedback arcs. |
| **6.2** | **Beeswarm Plot** (蜂群图) | Why an average lies: exposing bimodal clusters and extreme tail outliers across all `N` samples. | Every sample becomes a non-overlapping dot placed along a calibrated continuous value axis, annotated with `Median` and `P95`. | Sample size `N > 300` causes dots to overcrowd (use violin/confidence band). |
| **6.3** | **Confidence Band** (置信带) | Convergence stability over time, contrasting volatile trajectories against tight bounded corridors. | Central mean trajectory wrapped in semi-transparent ±band envelope showing worst-to-best spread narrowing over intervals. | Variance is tiny/invisible relative to the y-axis scale. |
