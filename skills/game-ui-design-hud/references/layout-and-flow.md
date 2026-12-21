# Layout and flow — project reference

Distilled and re-idiomed from the upstream `layout-and-flow.md`
(gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542, Apache-2.0).
Engine-specific settings and code from the upstream file are not
carried; what follows is the transferable substance in the project's
Slint + deterministic-core shape.

## Safe-area maths

Given the window rectangle `win`, the OS safe rectangle `safe`, and
the UI size `ui_size` (the surface's logical size):

- `inner = safe ∩ win`; if either has no area, keep the last good
  layout and retry after the resize settles.
- Scale factors: `units = ui_size / win.size` (per axis).
- Insets: `first = (inner.position − win.position) × units`;
  `last = (win.end − inner.end) × units`.
- Round **inwards** (ceil) so critical UI never sits under a notch,
  camera cutout or taskbar.
- Apply the four insets to the margin container holding critical UI;
  decorative layers stay outside it.
- On desktop, the usable rectangle can exclude a taskbar even in
  fullscreen. For letterboxed designs, intersect with the actual
  content rectangle before scaling.

Reapply on every viewport size change and orientation change.

## Focus trap and restore

- A modal push records the focus owner of the screen below.
- While the modal is on top, the screen below has focus navigation
  and pointer input disabled recursively — covering it visually is
  not a trap.
- Neighbours are explicit wherever the automatic guess is wrong
  (grids with holes, wraps); automatic elsewhere.
- On pop, focus returns to the recorded owner; if that control no
  longer exists, focus the screen's designated initial control.
- Focus style ≠ hover style: a gamepad user must see the focus owner
  without a pointer present.

## Screen stack

- The stack lives in the deterministic core: `push(screen)`,
  `pop()`, top-only input routing, and per-screen focus memory.
- Overlays (pause, confirm, settings-over-game) are pushes, never
  replacements; Back is always a pop.
- A screen below the top renders but does not take input.

## Diegetic vs non-diegetic

- Non-diegetic (HUD, menus): this skill's layout/focus/stack rules.
- Diegetic (in-world signs, screens, labels): world-space placement
  rules from the title's scene discipline; keep the accessibility
  floors (contrast, never colour-only) either way.
- Mixed surfaces (a diegetic screen that opens a menu) hand off at
  the menu boundary: the menu is a stack push under this skill.

## Localisation-ready layout

- All strings via tables; no layout dimension derived from a literal
  string's rendered width at author time.
- Containers size to content; test the sweep with the longest
  shipped locale's strings, not the authoring locale's.
- Leave RTL room: mirrored layouts must not break anchor contracts.
