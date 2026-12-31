---
name: game-re-verify-tiers
description: >-
  Verify a reimplementation against its original in risk-matched
  tiers: compared/excluded state lists written before comparing,
  bit-level comparison with ULP diagnosis, random draw-order
  diffing, checkpoint-digest determinism, fuzzing from real captured
  states, and real-save round trips — with compared-case counts so a
  test that checked nothing cannot pass. Use after any rebuilt slice
  (reader, mechanic, system) and before it lands. Trigger keywords:
  verify parity, bit-exact, bit exact, ULP, draw order, determinism
  check, fuzz from real states, save round trip, test tiers,
  compared cases.
metadata:
  content_label: sfw
  category: re-extraction
---


# RE Verify Tiers — parity proven at the risk the code carries

"It builds" is not verification, and neither is a test run that
compared nothing. This skill is the project's verify discipline for
rebuilt behaviour: match the checking effort to the risk, write down
what a comparison covers before running it, and report counts —
compared, declined, mismatched — with every result. It generalises
the project's existing determinism discipline (D-1397: frozen spec,
double-render byte-identical) and the parity-or-better gate (D-456)
from shipped animation to rebuilt behaviour generally.

## Step 0 — the compared / excluded lists

Before the first comparison of a slice, write two lists beside the
test:

- **Compared**: the state that must match after each unit of work (a
  call, a block, a frame, a decoded file) — registers and flags
  callers test, every written byte, decoded field values, emitted
  events.
- **Excluded**: the state left out, each item with its reason —
  allocator-chosen addresses, interrupt- or host-owned counters, dead
  slots, padding. An exclusion without a reason is a hole; a field on
  neither list is a gap in the test. Never exclude a byte you have
  not explained.

When a difference appears, the lists say at once whether it matters.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-verify-tiers/SKILL.md (~2064 est. tokens)
