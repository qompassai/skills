# Upstream provenance

- **Source:** github.com/gamedev-skills/awesome-gamedev-agent-skills,
  path `skills/disciplines/physics-tuning/`, commit
  `47ad654288b1dfa9056d8109af64e0e337e9e4d9`.
- **Licence:** Apache License 2.0 (repo-root LICENSE, © 2026 Abhishek
  Barali and the awesome-gamedev-agent-skills contributors; repo-root
  NOTICE carries the same attribution). The licence text is carried
  in this bundle as `LICENSE`. This bundle is a modified work;
  adaptation changes are listed below, per Apache-2.0 §4.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-physics-tuning.md`
  (verdict ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/physics-tuning/FETCH.md`.

## Kept

The rigid-body tuning surface (step rate, margins, friction /
restitution as data, CCD for fast movers, sleep thresholds) and the
reproduce-then-tune workflow.

## Project changes

1. **Rigid-body-vs-bone-dynamics boundary written into the opening.**
   Upstream did not separate the systems; in the project they are
   disjoint (springs/auxiliary chains live in `project_bone_dynamics`
   and the R-6 work), and the skill claims no springs coverage.
2. **The two checks are re-implemented in Rust** against the project
   fixed-step sim — a tunnelling test and a step-rate probe,
   specified by contract in references/rigid-probes.md; upstream's
   engine-panel guidance is deleted.
3. **Velocities and tolerances are measured/recorded project
   numbers**, never inherited typical values.
