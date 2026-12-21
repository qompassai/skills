# Provenance and basis — maintain-verification

What the SKILL.md itself states as its basis and provenance, recorded
exactly; no procedure is added here.

## Source

Rewritten 2026-12-17 for the project from `cursor/plugins`
(https://github.com/cursor/plugins),
`pstack/skills/maintain-verification-skill`, read at commit
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`. MIT License, Copyright
(c) 2026 Lauren Tan.

Pass record: `records/`,
for the the authoring machine record records/

## Project changes (as stated in the SKILL.md)

Parallel readers are opt-in, the automatic pull request is replaced by
a change left for review, and coverage is reported as two counts.

## Named relations the procedure rests on

- The skill maintained is a skill made with
  `skills-generate-verification`, or any skill with launch and
  drive sections and a feature map. With no such skill, Pass step 1
  stops and points at that generator.
- Reading in parallel needs the user's go-ahead for subagents;
  otherwise reading is in sequence (Pass step 3).
- Committing and pushing follow the repo's and the user's rules, not
  this skill (Pass step 6).

## Validation state (as stated in the SKILL.md)

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  pass record named above.
- Not done: no agent has been observed with and without this skill, and
  no project feature map exists yet to run it on. It is unrated under
  `skill-trust-record`.
