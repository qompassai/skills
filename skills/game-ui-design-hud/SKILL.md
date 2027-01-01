---
name: game-ui-design-hud
license: Apache-2.0
description: Design a game's HUD and menu flow for project titles — anchor-and-container layout, one recorded scaling policy, safe-area insetting, full gamepad focus discipline, screens as a stack, and event-driven HUD state, on the project Slint + deterministic-core idiom. Use when building or fixing a HUD, menu, inventory or overlay screen; when UI breaks at other resolutions, ignores safe areas, strands a gamepad user, or polls game state every frame. Mechanical layout gates live here; whether a HUD reads well in play is the user's eye verdict, not this skill's.
compatibility: Requires an project title tree with a framework-free deterministic Rust core (layout, focus and stack state as core state) and its Slint surface crate, built separately in the torogao and lumen trees; reference resolution and scaling policy are recorded per project, never inherited.
metadata:
  domain: game-development
---

# Game UI / HUD design (project)

Adapted for the project from `game-ui-ux` in
gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) —
see [references/upstream-provenance.md](references/upstream-provenance.md)
for what was kept and the three project changes (Slint/core rewrite,
mechanical-vs-user verdict split, per-project reference resolution).

Fit the HUD to the devices and inputs the game supports. The
principles — anchors, safe area, focus discipline, screen stack,
events over polling — are engine-independent. In the project they are
realised on a framework-free deterministic core (layout, focus and
stack state are core state) with a Slint surface crate rendering it,
built separately in the torogao (NSFW) and lumen (SFW) trees; there is
no cross-org shared core. Widget-API questions belong to the Slint
implementation skill (`dev_rust_slint_work_on`); UI motion belongs to
the frozen-spec discipline (D-1397) — motion parameters live in the
hashed spec compiled to a timeline, never in live surface tweens.

## Workflow

1. **Inspect the project's UI first**: the recorded scaling policy,
   existing theme and fonts, the screen-switching code, and which
   input devices the title targets. Extend what exists.
2. **Record the reference resolution per project.** A reference
   resolution and aspect rule are a decision written into the
   project's design record — never an inherited default. Project
   targets include phone-playable surfaces; 1920×1080 is a choice,
   not a premise.
3. **Lay out with anchors and containers.** Anchor to edges, corners
   or centre; let rows, columns and grids place children. A hard-coded
   (x, y) is correct at exactly one resolution.
4. **One scaling policy for the whole UI**, stated as a core-crate
   contract: the reference resolution scales to fit, plus an aspect
   rule — expand and anchor HUD corners outward (default), or
   letterbox when the design truly needs a fixed frame. The Slint
   surface merely renders the contract.
5. **Inset critical UI to the safe area** (health, timers, prompts);
   decorative art may bleed. Reapply on resize and orientation
   change; if the OS reports an empty rectangle during rotation, keep
   the last good layout and retry after the resize settles.
6. **Make every screen gamepad-navigable**: one control focused on
   open, explicit neighbours where automatic guessing is wrong, a
   focus style distinct from hover, focus trapped inside modals (the
   screen below has focus and pointer input disabled, not merely
   covered), focus restored to the screen below on pop.
7. **Model screens as a stack.** Push for overlays, pop for back;
   only the top screen takes input. Menu flow as boolean flags
   (`is_paused`, `in_settings`, `confirm_open`) breaks on the third
   overlay — the stack is core state, not surface state.
8. **Drive the HUD from events.** Subscribe to state changes
   (`health_changed`, `score_changed`); set the initial value once on
   connect, because events do not replay. Polling game state every
   frame from the UI is an anti-pattern: it couples the surface to
   gameplay internals and does work when nothing changed.

## Accessibility floors (primary sources)

- Default text at least 26 px at 1080p on TV/console, 18 px at 1080p
  on PC, scalable to 200% without losing content (Xbox Accessibility
  Guideline 101).
- At least 4.5:1 contrast for text that carries gameplay information
  (Guideline 102); never colour as the only signal — add an icon,
  shape or label.
- Layout must be localisation-ready: string tables, containers that
  size to content, room for German's ~30% longer strings and for RTL.

Detail and the safe-area maths are in
[references/layout-and-flow.md](references/layout-and-flow.md).

## Verification — two kinds, never merged

**Mechanical gates** (this skill's verdicts; numbers gate structure,
never quality):

- Headless focus check: open each screen in turn; fail if the focus
  owner is null on any screen, if focus escapes a modal, or if pop
  does not restore the previous screen's focus.
- Size sweep at 1280×720, 2560×1080 and 1080×2340: assert no clipped
  or overlapping elements by layout geometry (rect intersection and
  bounds checks against the safe area), not by eyeballing a capture.
- Pointer-free walkthrough: every menu traversable by gamepad/keyboard
  alone — initial focus, all four directions, Back, reopen. Synthetic
  navigation is recorded as synthetic; a physical-gamepad check is a
  separate, named act.

**user's-eye verdicts** (never this skill's): legibility, hierarchy,
and whether the HUD reads in play are judged by the user on
captures captioned by class (fixture / construction / finished). A
green mechanical sweep is reported as exactly that — never as "the
HUD is good".

## Gotchas

- **Nothing focused on open** strands a gamepad player on the first
  menu. Every screen focuses one control when shown, and again when a
  screen above it closes.
- **Focus escapes a modal** when showing the dialog does not disable
  focus/pointer on the screen below.
- **Pause freezes the pause menu** when the overlay inherits the
  paused clock; overlay animation and input run on the unpaused path.
- **Mouse movement clears gamepad focus**: the pointer may move the
  selection, but the screen must never be left with nothing selected
  after the pointer stops.
- **Pixel-art UI at a fractional scale** shimmers; pick a reference
  resolution that divides target displays evenly or use integer
  scaling for pixel-art surfaces.

## Guardrails

- Preconditions: the project's recorded scaling policy, theme, fonts, screen-switching code and targeted input devices are inspected first; the reference resolution is recorded per project, never inherited as a default.
- Forbidden: hard-coded (x, y) layout; menu flow as boolean flags instead of the screen stack; polling game state every frame from the UI; reporting a green mechanical sweep as "the HUD is good" — legibility and hierarchy are the user's eye verdicts.
- Stop conditions: any screen opening with no focus owner, focus escaping a modal, or pop not restoring the previous screen's focus — stop and fix the core state, not the surface.
- user-escalation: whether a HUD reads well in play, and any capture presented for that verdict (captioned by class), are the user's acts.

## Outputs

- Artefacts: the HUD/menu implementation in the title's core + Slint surface — anchor/container layout under the one recorded scaling policy, safe-area insetting, the screen stack with full gamepad focus discipline, and event-driven HUD state.
- Homes: the title's own tree, built separately in the torogao and lumen trees; the reference resolution and scaling policy are written into the project's design record.
- Formats: layout, focus and stack state as deterministic core state; the Slint surface renders the core contract and holds no policy of its own.
- Verification: the mechanical gates — headless focus check per screen, the three-size sweep (1280×720, 2560×1080, 1080×2340) by layout geometry against the safe area, and the pointer-free gamepad/keyboard walkthrough (recorded as synthetic).
- Failure output: the failing gate named by screen and size — a mechanical pass is reported as exactly that, never as a quality verdict; legibility in play is the user's eye.
