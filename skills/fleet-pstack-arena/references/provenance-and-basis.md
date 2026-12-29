# Provenance and basis — fleet-pstack-arena

## Source

Adapted 2026-12-28 by lane grill-s0-adapt (Skill Registry Grill, Step 0
Lane A) from `cursor/plugins` (https://github.com/cursor/plugins),
`pstack/skills/arena`, read at commit
`572c11662fb2a377c3704d21a73bd0ab1034459f`, plugin version **0.15.51**, MIT License,
Copyright (c) 2026 Lauren Tan. Checkout of record: hatch `~/workspace/cursor-plugins-review-20261217/repo/pstack`
(whole-tree manifest: hatch
`~/workspace/skill-registry-grill-20261228/waves/step0/upstream-pstack-0.15.51.manifest.txt`).

## Estate changes

Cursor Task subagents become fleet lanes; the runner and cross-judge slug lists become the fleet mapping's seats, with Astra 6.3 as the other-vendor seat and the judge rule as vendor exclusion (never the parent's vendor; an unavailable eligible seat means the judging step is skipped with disclosure). The principle citations (separate-before-serializing, redesign-from-first-principles, prove-it-works, Laziness Protocol) are kept as named principles from the poteto-mode index.

## Named relations

- Seats: `fleet-pstack-setup` mapping (`arena runners`, `arena cross-judge pool`). Siblings: `fleet-pstack-swarm`, `fleet-pstack-interrogate`.

## Citation pin update (Step 0 cure, 2026-12-28)

Updated by lane grill-s0-cure: citations pin pstack **0.15.51** at
cursor/plugins `572c11662fb2a377c3704d21a73bd0ab1034459f` (current
main at the Astra 6.3 review's capture). The estate checkout
baseline the adaptation was staged from,
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`, is recorded separately
here; the Astra review verified the route set byte-identical
between that baseline and the pin above.
