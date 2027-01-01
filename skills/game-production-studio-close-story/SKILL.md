---
name: game-production-studio-close-story
description: Close a completed studio story. Runs the closure checks (artifacts-out exist and parse, tests and build results on record, evidence present for visual stories, writes stayed inside the domain grant), collects any outstanding gate verdicts, stamps the story record with its evidence, updates the state file, and writes the decision log entries. Use when a dev-story run hands off for closure, or when the user says "close story <id>" or "is this story done". Do NOT use to close a story whose work is incomplete or whose deterministic checks fail — those return to game-production-studio-execute-story, and this skill will say so.
metadata:
  domain: research-and-evaluation
---

# Studio Story Done — closure with evidence

## Purpose

"Done" is a claim, and this skill makes the claim cost something: the
artifacts exist, the checks ran, the evidence is attached, the
verdicts are on record, and the state file says so. A story closed
without its stamp is how projects end up with sixteen "finished"
features nobody can find.

## Inputs

- The story file and the dev-story work record (checks, evidence,
  verdicts, deviations).
- Gate registry, project config, state file and decision log —
  artefact names, homes, and formats per the single definition in
  `game-production-studio-start` (`skills/game-production-studio-start/references/artefact-schemas.md`).

## Procedure

1. **Deterministic closure checks first:**
   - `artifact-exists` and `artifact-parses` on every artifact-out
     named in the story.
   - `tests-pass` / `build-clean` — results from the work record, and
     re-run cheap checks rather than trusting a stale transcript when
     there is any doubt about which build produced them.
   - `evidence-present` — for visual stories, the run-and-observe
     screenshot exists and is the file the record points at.
   - `domain-grant` — the actual write set of the dev run stayed
     inside the story's grant; any out-of-grant write is named, not
     smoothed over.
   - `registry-intact` — if the story touched the registry, catalog,
     or config.
2. **Collect outstanding verdicts.** Any gate named by the story that
   has not run (`code-review`, `test-coverage`, `art-direction`) runs
   now via `game-production-studio-gate-check`, or is recorded NOT ASSESSED
   with the reason (process weight, unavailable seat). NOT ASSESSED
   is a legitimate stamp entry; a missing entry is not.
3. **Write the evidence stamp** onto the story record: date, seats
   that worked it, each check and its result, evidence paths, gate
   verdicts verbatim in the fixed vocabulary, deviations and any
   user risk-acceptances with their dates.
4. **Update the state file.** Story status → done; the phase progress
   note refreshed; if this was the last story of an epic or a phase,
   say so and name the transition gate that comes next.
5. **Decision log.** One line per decision actually made during the
   story: the decision, why, who decided. Routine implementation
   detail is not a decision; a changed assumption, an accepted risk,
   or a scope trade is.
6. **Propagate.** If artifacts-out touch shared systems, note the
   dependents for the `producer` — closure is where cross-domain
   change is announced, so the next story is never surprised by it.
7. **Report and point forward.** Closed story, stamp summary, and the
   single next step (next ready story, or the gate/skill that should
   run next).

## Gates

Closure *is* a gate moment but runs no new judgment of its own beyond
collecting the story's named gates — chiefly `test-coverage`
(reviewer seat: `qa-lead`). The deterministic layer failing anywhere
means the verdict of this skill is FAIL, with the failing check
named.

## Failure behavior

- Any deterministic check fails: the story is **not done**. Return it
  to `game-production-studio-execute-story` with the failing check as the brief.
  Never stamp around a failure, never relabel a failed check as a
  concern.
- The user accepts the risk and orders closure anyway: close it, and
  the stamp shows the failed check and the acceptance, dated. The
  record stays honest even when the decision is generous.
- The work record is missing or cannot be matched to artifacts (no
  proof which run produced these files): do not reconstruct a story
  from vibes. Send it back for a real work record, or re-run the
  checks that can still be run and stamp exactly which were re-run.

## Outputs

- Artefacts: the evidence stamp on the story record (date, seats that
  worked it, each closure check and its result, evidence paths, gate
  verdicts verbatim, deviations and any dated user risk-acceptances),
  the updated state file, and the decision log entries.
- Homes: the stamp lands on the story record itself; phase and
  progress state lands in the project state file; decisions land in
  the decision log — artefact names, homes, and formats per the single
  definition in `game-production-studio-start`.
- Formats: gate verdicts in the fixed vocabulary only; one
  decision-log line per decision actually made.
- Verification: every artifact-out named in the story was checked
  `artifact-exists` and `artifact-parses`, and the stamp names exactly
  which checks ran and which were re-run.
- Failure output: the failing check named, and the story returned to
  `game-production-studio-execute-story` with that check as the brief —
  never a stamp written around a failure.
