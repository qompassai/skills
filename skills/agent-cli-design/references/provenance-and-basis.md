# Provenance and basis

This file records only what `SKILL.md` itself states about the basis
this skill rests on. It adds no new procedure.

## Source 

- Rewritten 2026-12-17 for the project from `cursor/plugins`
  (https://github.com/cursor/plugins),
  `cli-for-agent/skills/cli-for-agents`, read at commit
  `21fd23b108e61ccfbc99f48a07a3168dbec8e052`. MIT License,
  Copyright (c) 2026 Cursor.
- Pass record: `records/`,
  for the the authoring machine record records/

## Project changes named in SKILL.md

- The runnable checklist.
- Stdout and stderr separation.
- The rule that a confirmation bypass never bypasses a gate.
- The observed cases.

## Observed cases and validation named in SKILL.md

Firsthand, 2026-12-17:

- `grove gen --help` answers "grove: --help needs a value" — the flag
  parser treats `--help` as an option that takes an argument.
- `bespoke skill-verify --help` looks up a skill named `--help` and
  returns a not-found error; its usage text lists every subcommand on
  one line, with no examples.

Both are rule 2 in `SKILL.md`. Neither is fixed in the skill; each
belongs to its repo's pass.

Validation named in `SKILL.md`:

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  pass record named above.
- The first two rows of the review checklist were run against the two
  tools above and found the failures listed.
- Not done: no agent has been observed with and without this skill. It
  is unrated under `skill-trust-record`.
