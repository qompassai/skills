# Upstream provenance

- **Source:** github.com/gamedev-skills/awesome-gamedev-agent-skills,
  path `skills/disciplines/level-design/`, commit
  `47ad654288b1dfa9056d8109af64e0e337e9e4d9`.
- **Licence:** Apache License 2.0 (repo-root LICENSE, © 2026 Abhishek
  Barali and the awesome-gamedev-agent-skills contributors; repo-root
  NOTICE carries the same attribution). The licence text is carried
  in this bundle as `LICENSE`. This bundle is a modified work;
  adaptation changes are listed below, per Apache-2.0 §4.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-level-design.md` (verdict
  ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/level-design/FETCH.md`.

## Kept

The design discipline — blockout before dressing, sightlines and
landmarks, critical path vs optional space, encounters placed on
player state, difficulty as data — and the three-check shape of its
verification (soft-lock search, jump-reachability check, pacing
read).

## Project changes

1. **The three checks are re-implemented in Rust against project level
   data.** Upstream's GDScript check scripts are deleted, not
   transliterated line-by-line into a foreign idiom; the checks are
   specified by their contracts (state graph, measured envelope,
   pacing sequence) in references/level-checks.md.
2. **Boundary written in** against `game-design-construct-level`
   (design-side construction judgement) — this skill is the
   verification side.
3. **Dangling references dropped.** Upstream pointed at sibling
   skills absent from the project; those pointers are removed rather
   than left dangling.
4. **Measured, not paper.** The jump gate's envelope is measured from
   the shipped movement implementation — stated as a hard rule.
