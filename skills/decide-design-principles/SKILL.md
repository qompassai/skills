---
name: decide-design-principles
description: >-
  The project's decision defaults: how to choose between two good options without stopping to ask the user. Check this skill before escalating any tradeoff, default, or "which way should I do this" question in a lane. Covers the tradeoff table (project option beats novel option, reversible beats irreversible, measured beats plausible, delete beats add), the working style (Tiger Style, ponytail minimal change, surgical edits), the separations that never bend (Bloch org separation, engine separation, native tooling only), and the never-happen list. Also carries the write-back rule: a decision the user makes once is written into this skill so it is never asked twice. Use when a lane is about to ask the user something a standing rule already answers, or when two defensible approaches compete. Trigger keywords: which should I use, tradeoff, default, ask the user, decision, design principles.
license: MIT
metadata:
  origin_lane: software-factory-adapt-20261230
---

# Design principles — decide without asking twice

One job: answer the questions lanes keep asking the user, from the
record, so the work does not stop. **Check order before any escalation:
this skill → `decide-project-goals` → the live `~/AGENTS.md` /
`~/MEMORY.md`.** If none of them answers, the question is genuinely the
user's — bring it as one decision, with options, not as an open
question. If the user rules on something this skill got wrong or did
not cover, the ruling is written back into this skill the same day
(Pax's act); a decision is never asked twice.

## Tradeoff defaults (two good options, pick by this table)

| Choice | Default | Why |
|---|---|---|
| Project tool vs external tool | Project tool | Native tooling only; externals are oracles/study unless the user names an exception |
| Reversible vs irreversible | Reversible | A banked copy and a branch can be undone; a deletion or a force-push cannot |
| Measured vs plausible | Measured | A gate number with a run artefact beats a convincing argument; unmeasurable is stated, never estimated |
| Delete vs add | Delete | Ponytail: the smallest form that solves the problem; nothing speculative |
| Boring local route vs hosted service | Local/free route | No-spend; every capability needs a working local/free route of record |
| Fix the class vs fix the instance | Fix the class | Prevention over cleanup: cure the defect and make the authoring gate unable to produce it |
| One consolidated worktree vs per-leg clones | One worktree, max agents inside it | user directive 2026-12-29; seats are retired as landings verify |
| Follow the record vs follow the summary | The record | Summaries drift; re-derive state from the artefact on the machine |

## Working style (not negotiable in a build lane)

- **Tiger Style**: safety > performance > developer experience;
  explicit contracts, bounded work, no hidden behavior.
- **Ponytail**: minimal change, every changed line traces to the
  request, match the existing style, clean up only your own mess.
- **Dual usability**: every tool works to surgical precision through
  code AND by hand; one surface only is an incomplete tool.
- **Investigate and reproduce first**: no fix from symptoms; the
  confirmed cause, reproduced, precedes any cure.
- **Plain language** (ISO 24495-1): get to the point, familiar words,
  technical depth in plain terms.

## Separations that never bend

- **Bloch law**: Qompass and NTRanch content — records, code, weights,
  skills — never cross; no cross-identity mention in public material.
- **Engine separation**: anything adapted for one engine gets
  equivalent tooling built in both orgs' own trees; no shared core.
- **Primo-only work**: builds, seats, clones on primo; hatch holds
  records and coordination. Never `~/workspace` on primo; name the
  machine with every path.
- **No CI in project repos; no reflinks or symlinks as project copies;
  regular copies only.** Secrets live in primo `pass`, never in files
  or chat.

## Never happen

- Never re-ask a decision the user already made inside its scope —
  cite the ruling and proceed.
- Never relay a lane's dismissal of a defect the user can see; a
  visible defect is real until reproduced otherwise.
- Never present a plan-scoped "done" as the thing's "done" (RE
  completeness contract: closure census + residual line, or it is not
  complete).
- Never attach a proof to the user's live editor or terminal, and
  never leave a driver running in it.
- Never send a file still being written; render to temp, verify,
  rename, present against final hashes.
- Never adopt third-party code, binaries, or models as dependencies
  without an user ruling — study them, adapt the mechanism, write
  our own.
- Never let a lane sit dead silently; a stopped worker is replaced in
  the same worktree, and a blocker only the user can clear is named
  once, in the roll-up, with the exact act needed.

## When this skill and the live record disagree

The live record wins (`~/AGENTS.md`, `~/MEMORY.md`, the programme's
own STATUS/record files), and the disagreement is a defect in this
skill: note it in the lane record so the skill gets corrected at the
next write-back.

## Guardrails

- Preconditions: the question is a genuine tradeoff or default choice, and this skill, decide-project-goals, and the live AGENTS.md / MEMORY.md have been checked in that order first.
- Forbidden: re-asking a decision the user already made inside its scope; presenting a plan-scoped done as the thing's done; adopting third-party code, binaries or models as dependencies without an user ruling.
- Stop conditions: none of the three sources answers the question — stop deciding from defaults and bring it to the user as one decision with options, not as an open question.
- user-escalation acts: the ruling itself, and any exception to a separation that never bends, are the user's acts; a ruling that corrects this skill is written back into it the same day (Pax's act).

## Outputs

- Artefacts: the decision of record — the option chosen, the default or ruling it rests on, and any write-back the ruling requires in this skill.
- Homes: the calling lane's record; write-backs land in this skill's SKILL.md the same day the ruling is made.
- Formats: a one-line decision citing its source (table row, standing rule, or dated user ruling), never an unattributed preference.
- Verification: the chosen option traces to a named row in the tradeoff table or a cited ruling; a decision with no traceable source is not reported as decided.
- Failure output: the unanswered question named as the user's, with the options and the cost of each — never a default invented to fill the gap.
