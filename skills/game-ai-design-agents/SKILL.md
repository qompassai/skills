---
name: game-ai-design-agents
license: Apache-2.0
description: Design and build simulated enemy/NPC agents for estate titles — pick FSM, hierarchical FSM, behaviour tree, utility scoring or GOAP by fit; one perception pass writing blackboard facts; A* or flow fields on the coarsest graph that works; priority-truncated steering — all re-implemented in Rust on the estate seeded fixed-step core. Use when choosing a decision model, building or debugging agent perception, steering or pathfinding, or diagnosing agents that get stuck, oscillate, or see through walls. Simulated agents only — timeline actor direction under the frozen-spec discipline (D-1397) is a different system.
metadata:
  domain: game-development
---

# Game AI — simulated agents (estate)

Adapted for the estate from `game-ai` in
gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) —
see [references/upstream-provenance.md](references/upstream-provenance.md).

Split every agent into layers that pass one small value to the next:
**perceive** (facts on a blackboard) → **decide** (an intent: go to X,
attack Y) → **path** (waypoints) → **steer** (a velocity) → **animate**.
Most "dumb AI" bugs are a layer doing another layer's job: a state
that raycasts, a pathfinder called every frame, steering that ignores
the path.

**Scope line.** This skill governs *simulated* agents — entities whose
behaviour emerges from the simulation at run time. It does not govern
timeline actor direction: shipped animation under D-1397 is a frozen
hashed spec compiled to a timeline, and an "agent" placed on a
timeline is authored, not simulated. Do not use this skill to make
timeline playback dynamic, and do not use timeline tooling to fake
simulation.

**Estate realisation.** Everything here is re-implemented in Rust
(Tiger Style) on the estate's seeded fixed-step simulation core: the
sensor phase draws from the core's seeded RNG stream in a fixed
order, so a run is reproducible from its seed — upstream's unseeded
random calls (`randf()` and friends) have no place in it. The
implementation is built separately in the torogao (NSFW) and lumen
(SFW) trees; there is no cross-org shared core.

## Pick the decision model

| Situation | Default |
|---|---|
| 2–6 states, transitions obvious (door, turret, simple guard) | FSM |
| Several states share exits (stunned, dead, alerted from anywhere) | Hierarchical FSM: a parent state owns the shared exits |
| Many prioritised, interruptible behaviours, reused across agent types | Behaviour tree |
| Graded trade-offs (which target, heal or attack, needs) | Utility scoring, usually inside a BT branch |
| Multi-step plans with preconditions the designers want to emerge | GOAP — only if a BT cannot express it; plans are hard to debug |

Common shipping mix: an FSM for the top mode (Idle, Combat, Dead) with
a BT inside Combat. Start with the FSM; promote a state to a BT when
its transitions stop fitting on one screen.

## Workflow

1. **Read the project first.** The title's sim core, existing agent
   code, the navigation representation (waypoint graph, nav grid,
   tile grid), and how agents find the player today. Extend what
   exists.
2. **Write perception once.** One sensor per agent writes `target`,
   `last_known_pos`, `can_see`, `heard_at` to a blackboard on a timer
   (5–10 Hz). Decisions read those facts; they never sense directly.
3. **Pick the model** from the table; keep transitions inside states
   (or a transition table), never scattered `if state == ...` checks.
4. **Path on the coarsest graph that works** (waypoints or a nav grid
   beat a dense pixel grid), cache the path, follow the next waypoint
   with steering.
5. **Add stuck and fairness guards** (Gotchas) before tuning numbers.
6. **Verify with the runnable checks** below — watching is not a
   gate.

## Verification (mechanical gates)

- **A\* admissibility:** on 50 seeded random grids, A* path cost
  equals Dijkstra's (h = 0) cost. Any mismatch means the heuristic or
  step costs are wrong.
- **State flicker:** log transitions with timestamps during a scripted
  run; more than ~2 transitions/second for one agent means missing
  hysteresis.
- **Stuck:** run agents through the level headless; fail if any makes
  less than 0.5 units of progress toward its waypoint in 2 s.
- **Determinism:** the same seed replays the same perception and
  decision trace; a divergence is a defect in the core, not in the
  agent.

Whether movement *quality* — the chase reads fair, the patrol feels
alive — is good is the Owner's eye verdict on captures, never a gate
number from this skill.

## Gotchas

**FSM**
- The initial state's `enter()` never runs if the agent assigns the
  first state directly. Route it through the same `change_state()` as
  every other.
- Changing state from inside `enter()`/`exit()` re-enters the machine
  and runs exits twice. Queue the next state; apply it after
  `update()` returns.
- Threshold flicker: chase at 10 m and give up at 10 m toggles every
  tick at the boundary. Separate enter/exit thresholds (chase at 10,
  give up at 14) plus a minimum time in state of ~0.3–0.5 s.

**Perception**
- Check cheap to expensive: squared distance, then the view cone
  (`dot(forward, dir) > cos(half_angle)`), then the occlusion test.
  Only survivors pay for the expensive test; stagger tests across
  ticks.
- One test to the target's origin fails behind low cover (origin at
  the feet) or passes through a gap at the waist. Test two or three
  points (head, chest); accept any hit.
- Omniscient AI feels like cheating. Chase the last-known position,
  then search — never read the target's live position after sight is
  lost. Delay the first reaction ~0.2–0.5 s, or fill an awareness
  meter faster at close range.

**Steering**
- Weighted sums cancel: seek plus avoid pointing opposite ways sums
  to zero and the agent freezes at the wall. Use priority truncation:
  apply avoidance first, spend the remaining force budget on lower
  behaviours.
- Waypoint radius smaller than one tick of travel (`speed × dt`)
  makes agents overshoot and orbit. Advance when within
  `max(radius, speed × dt)`.
- Separation over every pair is O(n²); bucket agents in a spatial
  hash with cells about the neighbour radius.
- Steering and a second mover both driving the body jitter. One
  mover: the path layer computes the path, steering owns the
  velocity.

**Pathfinding**
- Inadmissible heuristic returns fast but longer paths: octile
  assumes diagonal steps cost √2; if diagonals cost 1 use Chebyshev;
  terrain weights below 1 break every grid heuristic.
- Diagonal corner cutting through wall corners: allow a diagonal only
  when both orthogonal neighbours are open.
- Unreachable goal floods the whole map. Label connected regions with
  a flood fill once and reject cross-region requests, or cap node
  expansions per search.
- Repathing every tick. Repath when the target moves more than a cell
  (or 1–2 m), or every 0.25–0.5 s staggered, with a per-tick budget
  of searches. Many agents to one goal: one flow field (Dijkstra from
  the goal) instead of A* per agent.
- Stuck forever: if progress toward the next waypoint stalls ~2 s,
  repath; after two failed repaths, change state (give up, relocate,
  or pick a new goal).

## Guardrails

- Preconditions: the decision model is picked for the agent's actual problem (pathfinding, state, or steering) before any heuristic is tuned, and the map's movement costs are known — heuristic admissibility depends on them.
- Forbidden: using a heuristic the terrain costs make inadmissible (octile where diagonals cost 1, any grid heuristic where terrain weights drop below 1); allowing a diagonal through a wall corner whose orthogonal neighbours are not both open; repathing every tick without a budget.
- Stop conditions: an unreachable goal is detected by region labelling, not by flooding the map per request; an agent stalled past the named threshold changes state instead of searching forever.
- Owner-escalation acts: none by default; changing an agent's decision model mid-title is a design act recorded in the job, not a tuning tweak.

## Outputs

- Artefacts: the agent design for the title — decision model, pathfinding configuration (heuristic matched to movement costs), region labelling, repath policy and per-tick search budget.
- Homes: the design lands in the title's design record; runtime code lands in the engine's own tree (lumen or torogao, never across the separation line).
- Formats: costs, budgets and thresholds stated as numbers with units (cells, metres, seconds), never as tuning adjectives.
- Verification: the gotcha set is checked against the design (corner cutting, inadmissible heuristic, unreachable-goal flood, repath storm, stuck-forever) before the design is called done.
- Failure output: the failure mode named with the configuration that causes it — never an agent shipped on a heuristic whose admissibility was not checked.
