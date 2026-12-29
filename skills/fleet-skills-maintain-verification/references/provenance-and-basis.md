# Provenance and basis — maintain-verification

What the SKILL.md itself states as its basis and provenance, recorded
exactly; no procedure is added here.

## Source

Rewritten 2026-12-17 for the estate from `cursor/plugins`
(https://github.com/cursor/plugins),
`pstack/skills/maintain-verification-skill`, read at commit
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`. MIT License, Copyright
(c) 2026 Lauren Tan.

Lane record: `~/.local/share/claude/skills-deep-pass-20261217/RECORD.md`,
for the hatch record pstack-review-20261217.

## Estate changes (as stated in the SKILL.md)

Parallel readers are opt-in, the automatic pull request is replaced by
a change left for review, and coverage is reported as two counts.

## Named relations the procedure rests on

- The skill maintained is a skill made with
  `fleet-skills-generate-verification`, or any skill with launch and
  drive sections and a feature map. With no such skill, Pass step 1
  stops and points at that generator.
- Reading in parallel needs the user's go-ahead for subagents;
  otherwise reading is in sequence (Pass step 3).
- Committing and pushing follow the repo's and the Owner's rules, not
  this skill (Pass step 6).

## Validation state (as stated in the SKILL.md)

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  lane record named above.
- Not done: no agent has been observed with and without this skill, and
  no estate feature map exists yet to run it on. It is unrated under
  `fleet-skill-trust-record`.

## Version pin (Step 0, 2026-12-28)

Pinned by lane grill-s0-adapt: pstack **0.15.51** (plugin.json in the
checkout of record, hatch
`~/workspace/cursor-plugins-review-20261217/repo/pstack`), cursor/plugins
@ 572c11662fb2a377c3704d21a73bd0ab1034459f. This pair was verified
firsthand as the estate adaptation of the upstream verification pair
(provenance above: rewritten 2026-12-17 from the named upstream skills
at the pinned commit) and dispositioned ALREADY-ADAPTED in the Step-0
record; Step 0 added the citation pin, the check-4 Guardrails/Outputs
sections, `allowed-tools`/`compatibility` declarations, and fresh
skill-evals/1.1 receipts — not a duplicate adaptation.

Pin update (Step 0 cure, 2026-12-28, lane grill-s0-cure): the Step-0
citation pin above now reads pstack 0.15.51 at cursor/plugins
572c11662fb2a377c3704d21a73bd0ab1034459f. The 2026-12-17 rewrite
provenance at the head of this file still names the commit that
rewrite was actually read at (21fd23b108e61ccfbc99f48a07a3168dbec8e052)
— that is history, not the citation pin, and is left as written;
the Astra 6.3 review verified the route set byte-identical between
that baseline and the current pin.
