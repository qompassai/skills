# Upstream provenance

- **Source:** github.com/gamedev-skills/awesome-gamedev-agent-skills,
  path `skills/disciplines/game-ui-ux/`, commit
  `47ad654288b1dfa9056d8109af64e0e337e9e4d9`.
- **Licence:** Apache License 2.0 (repo-root LICENSE, © 2026 Abhishek
  Barali and the awesome-gamedev-agent-skills contributors; repo-root
  NOTICE carries the same attribution). The licence text is carried
  in this bundle as `LICENSE`. This bundle is a modified work:
  adaptation changes are listed below, per Apache-2.0 §4.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-game-ui-ux.md` (verdict
  ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/game-ui-ux/FETCH.md`.

## Kept

The discipline's substance: anchor-and-container layout, one scaling
policy, safe-area insetting with the intersection maths, full
gamepad focus discipline (focus on open, explicit neighbours, modal
trap, restore on pop), screens as a stack, event-driven HUD with the
set-initial-value-once rule, the accessibility floors with their
primary sources (Xbox Accessibility Guidelines 101/102), and the
gotcha set.

## Project changes

1. **Engine rewrite.** Every Godot/Unity/Roblox example, setting and
   snippet was removed. The project realisation is a framework-free
   deterministic core (layout, focus and stack as core state) with a
   Slint surface, built separately in torogao and lumen with no
   cross-org shared core (engine-separation doctrine).
2. **Verification split.** Upstream's screenshot-inspection step is
   split into mechanical gates (focus-owner non-null, geometric
   clipping/overlap assertions, pointer-free walkthrough) whose
   verdicts this skill may carry, and user's-eye verdicts
   (legibility, hierarchy, reads-in-play) on class-captioned
   captures, which it may not.
3. **Reference resolution is per-project.** Upstream's 1920×1080
   default becomes a recorded per-project decision in the design
   record.
4. **D-1397 note.** UI motion is governed by the frozen-spec
   discipline, named in the body; upstream delegated motion to a
   sibling skill the project does not carry in that form.
