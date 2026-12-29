# Provenance and basis — fleet-pstack-setup

## Source

Adapted 2026-12-28 by lane grill-s0-adapt (Skill Registry Grill, Step 0
Lane A) from `cursor/plugins` (https://github.com/cursor/plugins),
`pstack/skills/setup-pstack`, read at commit
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`, plugin version **0.15.51**, MIT License,
Copyright (c) 2026 Lauren Tan. Checkout of record: hatch `~/workspace/cursor-plugins-review-20261217/repo/pstack`
(whole-tree manifest: hatch
`~/workspace/skill-registry-grill-20261228/waves/step0/upstream-pstack-0.15.51.manifest.txt`).

## Estate changes

The `~/.cursor/rules/pstack-models.mdc` artefact becomes a references file inside this skill. Commercial model slugs are replaced by fleet seats (see the mapping). Cursor model detection becomes firsthand seat verification on primo. The optional verification-skill offers route to the estate pair `fleet-skills-generate-verification` / `fleet-skills-generate-formal-verification`.

## Named relations

- The mapping is consumed by `fleet-pstack-mode`, `fleet-pstack-swarm`, `fleet-pstack-arena`, and `fleet-pstack-interrogate`.
- Verification offers route to `fleet-skills-generate-verification` and `fleet-skills-generate-formal-verification`.
