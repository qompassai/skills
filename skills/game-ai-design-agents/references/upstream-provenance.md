# Upstream provenance

- **Source:** github.com/gamedev-skills/awesome-gamedev-agent-skills,
  path `skills/disciplines/game-ai/`, commit
  `47ad654288b1dfa9056d8109af64e0e337e9e4d9`.
- **Licence:** Apache License 2.0 (repo-root LICENSE, © 2026 Abhishek
  Barali and the awesome-gamedev-agent-skills contributors; repo-root
  NOTICE carries the same attribution). The licence text is carried
  in this bundle as `LICENSE`. This bundle is a modified work;
  adaptation changes are listed below, per Apache-2.0 §4.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-game-ai.md` (verdict
  ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/game-ai/FETCH.md`.

## Kept

The five-layer architecture and its bug taxonomy, the decision-model
selection table, the workflow, the three runnable verification checks
(A* admissibility vs Dijkstra, flicker rate, stuck progress), and the
full gotcha set across FSM, perception, steering and pathfinding.

## Project changes

1. **Rust/Tiger reimplementation on the seeded fixed-step core.**
   Upstream's Godot GDScript (`AStarGrid2D`, `NavigationAgent2D`) and
   Unity NavMesh realisations are removed; engine routing to Unreal /
   Unity sibling skills is deleted. The sensor phase draws from the
   core's seeded RNG in fixed order — upstream's unseeded `randf()`
   calls are replaced by the seeded stream — and a determinism gate
   (same seed, same trace) is added.
2. **Scope line added.** Simulated agents only; D-1397 timeline actor
   direction is explicitly out of scope in both directions.
3. **Movement quality** is named as the user's eye verdict, not a
   gate this skill carries.
4. Built separately in the torogao and lumen trees; no cross-org
   shared core (engine-separation doctrine).
