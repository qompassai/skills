# Level checks — project reference

The three gates in implementable detail. Distilled from the upstream
`level-design` reference material (gamedev-skills/awesome-gamedev-
agent-skills @ 47ad6542, Apache-2.0) and re-cast as Rust checks over
project level data; the upstream GDScript checks and its references to
sibling skills that do not exist in the project are not carried.

## Soft-lock search — state graph construction

- **Nodes:** (zone, key-set, flag-set) where zone is a traversal
  region of the level data, key-set the consumable/held items the
  design tracks, flag-set the one-way world changes (doors opened,
  bridges dropped, lifts called).
- **Edges:** traversals the movement envelope permits (gate 2's
  measured envelope decides edge existence), plus interaction edges
  (pick up, consume, open) with their preconditions.
- **Search:** forward reachability from the start state; backward
  reachability from every goal/exit state; a forward-reachable state
  that is not backward-reachable is a soft-lock. Report the state and
  one reaching path.
- **Boundedness:** the state space is finite by construction (zones ×
  subsets); if a title's flag space explodes it, abstract flags that
  never gate traversal out of the node key — and record the
  abstraction in the gate output.

## Measured-jump gate — envelope measurement

- The envelope is measured from the shipped movement code: scripted
  maximal jumps on a flat test course in the headless build, recorded
  as (height, air-time, horizontal reach at heights). Paper numbers
  from the design record are reported beside the measurement, never
  used as the gate input.
- Each required traversal in the level data carries its demand
  (height, gap); the gate compares demand against envelope with the
  design record's margin (e.g. required ≤ 90% of measured) and fails
  by traversal id with both numbers.

## Pacing read

- Walk the critical path in traversal order; emit the sequence of
  (encounter intensity class, resource delta, rest flag,
  new-mechanic flag).
- Compare against the pacing contract in the design record (e.g. no
  two high-intensity encounters without an intervening rest or
  resource grant; new mechanics introduced in low-intensity space).
- Deviations are reported as data — position, expected, actual. The
  contract itself is a design act; the gate enforces the contract as
  written and never invents one.
