---
name: game-level-design-gates
license: Apache-2.0
description: Level design for project titles as checked structure — blockout before dressing, sightlines and landmarks, critical path versus optional space, encounter placement on player state, difficulty as data — verified by three runnable gates re-implemented in Rust against project level data, namely a held-keys soft-lock search, a measured-jump traversal gate, and pacing read as data. Use when laying out or reviewing a level, diagnosing soft-locks or unreadable spaces, or checking that traversal and pacing claims are proven rather than eyeballed. Distinct from game-design-construct-level, which governs design-side level construction judgement.
metadata:
  domain: research-and-evaluation
---

# Level design — checked structure (project)

Adapted for the project from `level-design` in
gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) —
see [references/upstream-provenance.md](references/upstream-provenance.md).

A level is a claim: that the player can traverse it, read it, and be
challenged by it in the intended order. In the project those claims are
not reviewed by eye — they are gated. This skill carries the design
discipline (blockout, sightlines, critical path, encounters, pacing)
plus the three checks that prove a level keeps its claims, implemented
in Rust against the title's own level data.

**Boundary.** `game-design-construct-level` governs design-side
construction judgement — what a level should be. This skill governs
verification-side structure — whether a built level provably does
what its design says (no soft-locks, traversable geometry, pacing as
data). When the two disagree, the gate output is evidence for the
design conversation, not a veto over it.

## Discipline

1. **Blockout first.** Grey-box the full traversal — critical path,
   optional branches, encounter spaces — before any dressing. A level
   that is not traversable in blockout will not become traversable by
   being pretty.
2. **Sightlines and landmarks.** From every decision point, the next
   goal or a landmark pointing at it is visible. If the player cannot
   see where to go, the level is asking them to guess.
3. **Critical path vs optional space.** The critical path is
   completable with the minimum kit the design guarantees at that
   point; optional space rewards exploration and backtracking with
   new capability, never gates progress on a secret.
4. **Encounters are placed on player state**, not on geometry alone —
   what the player has, knows and has just survived when they arrive.
5. **Difficulty is data.** Jump heights, gap widths, enemy counts,
   resource density live in the level data as numbers the gates can
   read — never as constants buried in code or as a reviewer's
   impression.

## The three gates (Rust, against project level data)

### 1. Held-keys soft-lock search

Model the level as a state graph — position × relevant held keys /
items / one-way transitions — and search for reachable states from
which the goal (and every exit) is unreachable. Any such state is a
soft-lock and fails the gate by name, with the state and the path
that reaches it. One-way doors, key-consuming locks and no-return
drops are the usual authors. The search runs on the level data as
shipped, not on a designer's mental model of it.

### 2. Measured-jump traversal gate

Every required traversal in the data (gap, ledge, climb) is checked
against the character's *measured* movement envelope — jump height,
air time, horizontal reach as measured from the movement
implementation, not as designed on paper. A required jump at 98% of
the measured envelope is a gate failure with the margin stated; the
design decides the acceptable margin, the gate enforces it uniformly.

### 3. Pacing as data

Pacing is read off the level data as a sequence — encounter intensity,
resource grants, rest spaces, new-mechanic introductions along the
critical path — and checked against the title's pacing contract
(named in the design record). The gate reports the sequence and its
deviations; whether the pacing *feels* right remains the user's and
playtest judgement. The gate's job is that the shipped pacing is the
intended pacing, measurably.

Gate detail and state-graph construction are in
[references/level-checks.md](references/level-checks.md).

## Gotchas

- **Dressing before blockout** hides traversal defects behind art
  and makes them expensive to fix.
- **The designer playtest fallacy** — the author knows where the key
  is; the soft-lock search does not, which is the point.
- **Secret-gated progress** — a critical path that passes through a
  discoverable-only route is a soft-lock for every player who misses
  it; the state graph catches it as an unreachable-goal state class.
- **Paper jump numbers** — a traversal tuned to the design document's
  jump height instead of the measured one fails silently until a
  player misses it. Measure the envelope from the build.
- **Difficulty by vibes** — numbers in data can be gated, diffed and
  regressed; impressions cannot.

## Guardrails

- Preconditions: the level exists as project level data and its design record states the movement envelope source and the pacing contract before any gate runs.
- Forbidden: gating traversal on paper jump numbers from the design record (the envelope is measured from the shipped movement code); inventing a pacing contract the design record does not state; treating a gate failure as a design veto (gate output is evidence for the design conversation).
- Stop conditions: a forward-reachable state is not backward-reachable (a soft-lock), a required traversal demand exceeds the measured envelope at the design margin, or the flag space explodes the state graph past its abstraction rule - the gate stops at that state or traversal with its numbers named.
- user-escalation acts: none by default; changing the design contract a gate enforces is a design act, never a gate-side judgement.

## Outputs

- Artefacts: the three gate results for the level - the held-keys soft-lock search (forward and backward reachability), the measured-jump traversal gate (demand against measured envelope per traversal), and the pacing read (encounter sequence against the design record's contract) - plus the design-discipline record (blockout, sightlines, critical path versus optional space, difficulty as data).
- Homes: artefacts land in the title's level record home the job names, beside the level data they were run against.
- Formats: gate findings as data - soft-lock state with one reaching path, traversal failures by id with both numbers, pacing deviations as position, expected, actual.
- Verification: the gates run against the title's own level data in Rust; the jump envelope is measured on the headless build's test course, never taken from the design record.
- Failure output: the soft-locked state, over-demand traversal, or pacing deviation named with its numbers - never a level passed as traversable on an eyeballed read.
