# Provenance and basis — fleet-pstack-setup

## Source

Adapted 2026-12-28 by lane grill-s0-adapt (Skill Registry Grill, Step 0
Lane A) from `cursor/plugins` (https://github.com/cursor/plugins),
`pstack/skills/setup-pstack`, read at commit
`572c11662fb2a377c3704d21a73bd0ab1034459f`, plugin version **0.15.51**, MIT License,
Copyright (c) 2026 Lauren Tan. Checkout of record: hatch `~/workspace/cursor-plugins-review-20261217/repo/pstack`
(whole-tree manifest: hatch
`~/workspace/skill-registry-grill-20261228/waves/step0/upstream-pstack-0.15.51.manifest.txt`).

## Estate changes

The `~/.cursor/rules/pstack-models.mdc` artefact becomes a references file inside this skill. Commercial model slugs are replaced by fleet seats (see the mapping). Cursor model detection becomes firsthand seat verification on primo. The optional verification-skill offers route to the estate pair `fleet-skills-generate-verification` / `fleet-skills-generate-formal-verification`.

## Named relations

- The mapping is consumed by `fleet-pstack-mode`, `fleet-pstack-swarm`, `fleet-pstack-arena`, and `fleet-pstack-interrogate`.
- Verification offers route to `fleet-skills-generate-verification` and `fleet-skills-generate-formal-verification`.

## Citation pin update (Step 0 cure, 2026-12-28)

Updated by lane grill-s0-cure: citations pin pstack **0.15.51** at
cursor/plugins `572c11662fb2a377c3704d21a73bd0ab1034459f` (current
main at the Astra 6.3 review's capture). The estate checkout
baseline the adaptation was staged from,
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`, is recorded separately
here; the Astra review verified the route set byte-identical
between that baseline and the pin above.
