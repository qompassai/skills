# Provenance and basis — maintain-formal-verification

What the SKILL.md itself states as its basis and provenance, recorded
exactly; no procedure is added here.

## Source

Rewritten 2026-12-17 for the project from `cursor/plugins`
(https://github.com/cursor/plugins),
`pstack/skills/maintain-formal-verification-skill`, read at commit
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`. MIT License, Copyright
(c) 2026 Lauren Tan.

Pass record: `records/`,
for the the authoring machine record records/

## Project changes (as stated in the SKILL.md)

The break test is bound to `git-wip-guard`; rulings count as
evidence that a promise changed; numbers cite the run; the manual-only
flag is dropped because project skills are found by description; commit
authority stays with the repo and the user.

## Named relations the procedure rests on

- The skill maintained is a verify skill made with
  `skills-generate-formal-verification`, or any skill that runs a
  model checker, prover, or code verifier against named code. With no
  verify skill, Pass step 1 stops and points at that generator.
- The pass-step-5 break test breaks only a scratch copy or a clean tree
  that can be restored exactly, under `git-wip-guard`.
- Evidence that a promise changed on purpose may be a doc comment, a
  test, a changelog, a ruling, or the commit message (Pass step 3).

## Validation state (as stated in the SKILL.md)

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  pass record named above.
- Not done: no agent has been observed with and without this skill, so
  it is unrated under `skill-trust-record` and untested in the
  sense of `fleet-skills-write`.
