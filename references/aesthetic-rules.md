# Aesthetic Rules: Neo-Swiss & Tufte Data-Ink

Use these constraints verbatim as design laws whenever generating editorial layouts and explanatory graphics.

---

## 1. Structure & Grid

1. **One plate, one claim.** One title paired with one primary explanatory visual. Start a new plate for a second argument.
2. **Divide with hairlines (`1px`), never cards.** Separate blocks with thin rules and negative space. At most one level of framing; never nest a card inside a card.
3. **12-column Swiss grid (`24px` gutter).** Align all left edges to column boundaries. Use asymmetric splits (e.g., `1–4` metadata / `5–12` graphic, or `1–3` kicker / `4–12` headline).
4. **Double your expected whitespace.** At least `96–120px` between sections/plates, `24–32px` between heading and body. When unsure, add space — never add decoration.

## 2. Typography

5. **Four distinct size tiers (minimum `1.5×` jump between tiers):**
   - Display headline: `64–96px` (`Cormorant Garamond` / `Noto Serif SC`, weight `300`)
   - Section / Plate heading: `24–32px` (Serif, weight `300`)
   - Body copy: `14–17px` (`Inter` / system sans, line-height `1.68–1.78`)
   - Metadata / Axes / Captions: `11–13px` (`JetBrains Mono` / serif italic for `Fig. X`)
6. **Three fonts, three strict roles.** Serif for titles and monumental numbers; Sans for prose; Monospace exclusively for quantitative values, indices, coordinates, and units (`font-variant-numeric: tabular-nums`).
7. **Light display weight.** Keep serif titles at weight `300`; establish presence through scale and negative space, not bold strokes.
8. **CJK & Bilingual Micro-Typography.** Hang opening punctuation (`「`, `“`, `（`) outside the left edge (`margin-left: -0.5em`); add spaces between CJK and Latin/digits; constrain prose measure to `28–38` CJK characters (`52ch–64ch` Latin).

## 3. Color System

9. **Monochrome + one ink accent.**
   - Paper ground: `#ffffff`
   - Primary ink: `#0a0a0a`
   - Secondary ink: `rgba(10, 10, 10, 0.62)`
   - Tertiary ink / axes: `rgba(10, 10, 10, 0.42)`
   - Hairline rules: `rgba(10, 10, 10, 0.14)`
   - Single accent: `#c2532a` (terracotta)
10. **Ration the accent.** At most `1–2` focal spots per plate (the bottleneck, rejected path, outlier, or anchor node). **Never** use green-for-pass / red-for-fail status colors.
11. **Optional single dark plate.** If introducing an obsidian (`#0d0d0d`) plate for editorial rhythm, allow at most one per multi-screen page; default to light paper mode.

## 4. Graphics & Data-Ink Rules

12. **Print-grade vector weights.** Hairlines `0.75–1.25px`, emphasized paths `1.5–2.2px`. Write labels directly adjacent to curves, ticks, or nodes — avoid detached legend boxes.
13. **Quantity IS the story.** If there are 38 items filtered to 14, draw all 38 trajectories tapering past the threshold. Every stroke or dot must answer *"what entity or value does this represent?"*
14. **Unified figure captions.** Every `<svg>` ends with a concise caption:
    `Fig. X.Y  One sentence stating what relationship the chart demonstrates (and note illustrative sample data if applicable).`
15. **Sharp corners only (`0–2px`).** Bar segments, cells, and matrices use crisp rectangular geometry (`rx="0"` to `rx="2"`).

## 5. Ban List (Delete on Sight)

- Rounded pill tags, status badges, or tinted chips
- Containers with `border-radius > 4px`, drop shadows, or glassmorphism blur
- Fake UI windows (traffic-light dots, fake terminal headers, fake browser chrome, selection handles)
- Emoji or generic icon-library icons inside data charts
- Multi-color gradients or neon glow filters
- Decorative elements added purely "to look richer"

## 6. Ambient Semantic Motion (Optional Live Subtlety)

Explanatory graphics may carry a quiet, clockwork-like ambient motion — **never** decorative bounce, idle shimmer, or SaaS kinetic hype. Motion is permitted only when it directly reinforces the graphic's core claim:

1. **Motion must carry meaning.**
   - *Flow / Filter*: particles or dashed pulses move at conserved flux speeds; blocked lines terminate cleanly before the gate.
   - *Time / Sequence*: a calibrated `0.75px` hairline scanhead sweeps monotonically across timestamps, lingering noticeably across stall bands.
   - *Structure / Anatomy*: isometric layers breathe by `±1.5px` while vertical pin anchors hold rigid; concentric outer rings drift slowly around an immutable core; depth probes traverse strata proportionally to physical thickness.
   - *State / Uncertainty*: sample markers route dynamically across main trunks and exception arcs in exact ratio; tails and wide uncertainty envelopes breathe more visibly than converged bands.
2. **Low amplitude, long period.** Periods range `6s–12s` (or `60s+` for orbital rings); opacity shifts stay subtle (`0.25–0.90`). A still screenshot at any instant must look like a complete print plate.
3. **Strict isolation & toggleability.** Always render ambient overlays in a dedicated `<g class="eg-ambient-only" pointer-events="none">` layer so hover highlights never fight keyframes. Respect `@media (prefers-reduced-motion: reduce)` and provide a plain-text toggle (`html.motion-off`).

## 7. Four-Question Self-Audit

1. Strip `#c2532a` down to grayscale — does the hierarchy still read clearly?
2. Looking only at the plate title and the graphic — do you grasp the core point within 3 seconds?
3. Remove one line, label, or tick — would a careful reader notice? If not, delete it.
4. Print the screen on black-and-white A4 paper — does it look like a page from an art monograph or Swiss textbook?
