# Pathfinding and layers — project reference

Distilled and re-idiomed from the upstream `pathfinding.md` and
`fsm-perception-steering.md` (gamedev-skills/awesome-gamedev-agent-
skills @ 47ad6542, Apache-2.0). Engine APIs from the upstream files
are not carried; the transferable substance follows, in the project's
Rust fixed-step shape.

## Choosing the search

- **A\*** on a grid or waypoint graph is the default. Heuristic must
  be admissible (never overestimate) and consistent; when in doubt,
  verify against Dijkstra (h = 0) on seeded random grids — the
  admissibility gate in SKILL.md.
- **Heuristics by movement model:** Manhattan for 4-way; Chebyshev
  when diagonals cost 1; octile when diagonals cost √2. Any terrain
  weight below 1.0 invalidates all three — scale weights so the
  minimum is 1.0 and adjust the heuristic accordingly, or accept a
  bounded-suboptimal search and say so in the design record.
- **Flow fields** (one Dijkstra from the goal, agents follow the
  gradient) when many agents share a goal; per-agent A* when goals
  differ.
- **Region labels:** one flood fill at level load labels connected
  components; cross-region requests are rejected before searching.
- **Budgets:** cap node expansions per search and searches per tick;
  a search that hits its cap returns the best partial path plus a
  named `BudgetExhausted` outcome, never a silent full-map flood.

## The layer contract

| Layer | Owns | Never does |
|---|---|---|
| Perceive | blackboard facts, sensor cadence | decide, move |
| Decide | intent (target point/entity, mode) | sense, path |
| Path | waypoint list for an intent | steer, animate |
| Steer | velocity for this tick | repath, change state |
| Animate | presentation of the velocity | affect the sim |

A bug report is first classified by layer: "sees through walls" is
perceive; "oscillates at the boundary" is decide (hysteresis);
"orbits the waypoint" is steer (advance radius); "path through the
wall corner" is path (diagonal rule).

## Hierarchical FSM notes

- Parent states own shared exits (Stunned, Dead, Alerted): a child
  state never re-implements them.
- Transitions are data (a table) or code inside the state — one
  convention per title, recorded; never scattered conditionals in the
  tick loop.
- State changes requested during `enter`/`exit` are queued and
  applied after the current update completes.
- Minimum-time-in-state and dual thresholds are part of the state
  definition, not tuning afterthoughts.

## Perception cadence

- Sensors tick at 5–10 Hz, staggered across agents so the expensive
  occlusion tests spread over ticks; the blackboard is the only
  interface decisions read.
- Awareness is a meter, not a boolean, wherever reaction fairness
  matters: fill rate scales with proximity and exposure time; decay
  when unobserved.
- All randomness in the sensor phase comes from the core's seeded
  stream in fixed order — the determinism gate depends on it.
