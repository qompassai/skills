# Upstream provenance

- **Source:** github.com/gamedev-skills/awesome-gamedev-agent-skills,
  path `skills/disciplines/performance-optimization/`, commit
  `47ad654288b1dfa9056d8109af64e0e337e9e4d9`.
- **Licence:** Apache License 2.0 (repo-root LICENSE, © 2026 Abhishek
  Barali and the awesome-gamedev-agent-skills contributors; repo-root
  NOTICE carries the same attribution). The licence text is carried
  in this bundle as `LICENSE`. This bundle is a modified work;
  adaptation changes are listed below, per Apache-2.0 §4.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-performance-optimization.md`
  (verdict ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/performance-optimization/FETCH.md`.

## Kept

The measured loop (profile → triage by share → fix → re-measure →
report), the reporting contract, and the p95 CI-gate shape — the
parts of the upstream discipline that are method rather than engine
lore.

## Project changes

1. **Frame-stats harness re-implemented for the project renderer.**
   Upstream's Unity/Unreal/Roblox profiling walkthroughs are deleted;
   the capture contract is specified against the project renderer's
   own instrumentation.
2. **Budget tables replaced.** Upstream's "typical" per-platform
   budget figures are not carried; budgets are project measurements
   with provenance, or explicitly labelled unmeasured starting
   points.
3. **Boundary stated** against `game-engine-optimize-godot-performance`
   (engine-specific tuning vs measurement discipline).
4. **Project rules folded in:** investigate-and-reproduce before the
   cure; loaded-bench labelling (a p95 on a busy machine is an
   environment finding first); the gate landing is part of the fix.
