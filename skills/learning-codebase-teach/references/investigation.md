# Investigation — the how and the why (inlined)

The substance of upstream's `how` and `why` skills (backnotprop/
pstack @ b5041504, MIT), inlined per the adaptation decision — the
project does not import sibling skills for this discipline.

## How — from the artefact

1. Orient: what is this body of work, what does it touch, where are
   its edges (entry points, callers, data in, data out).
2. Trace the main path in order: what happens, step by step, when
   the thing is used. Name the concrete mechanism at each step —
   the data structure, the state transition, the boundary crossed.
3. Trace the edge paths the question touches: error handling,
   empty/degenerate inputs, concurrency, lifecycle (start, stop,
   restart).
4. Anything not read from the artefact is marked as inference in the
   notes and hedged as inference in the account.

## Why — from the record

1. Look for the reasons where reasons live: design documents,
   commit history and messages, issue/PR discussion, the shape of
   neighbouring code, tests that pin behaviour nobody would choose
   by accident.
2. Separate the three kinds of why: the *stated* reason (in a
   document), the *evidenced* reason (the record implies it), and
   the *plausible* reason (it would explain the shape, but nothing
   records it). The account keeps them visibly separate.
3. Preserve confidence language exactly. A hedged why is a finding
   about the record's completeness, not weak writing. Never upgrade
   plausible to stated for smoothness.
4. Where the record is silent and the why matters to the user's
   decision, say the record is silent — that is itself the answer's
   most useful sentence, sometimes.

## Combining

The account weaves how and why together per part (what this part
does, how, and why it is that way) rather than delivering two
reports stapled together. Where the user asked only how, the why
still informs the depth choices silently; where they asked only
why, the how is investigated enough to keep the why honest.
