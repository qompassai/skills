# Skill Card: writing-for-agents

## Description: Reference for writing and editing agent-consumed documents well — skills, AGENTS.md / CLAUDE.md, and documents reached by a pointer — the vocabulary and principles that make a document predictable.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT (repo-root LICENSE, © 2026 Matt Pocock); a copy is banked in this bundle as `LICENSE`.

## Lineage — SK-0610, successor revision of 2026-12-19 (Q1b answered)

One skill, two upstream names, no fork:

- **Intaken** as `writing-great-skills` at mattpocock/skills commit `6bcbcb09` — the last version under that name — as SK-0610 (user-invoked, standalone `GLOSSARY.md`).
- **Renamed upstream** in commit `1fc6573`: `writing-great-skills` → `writing-for-agents`, a clean rename with no alias; the old name receives no upstream updates.
- **Renamed project-side** 2026-12-19 (user ruling 19:15 PT): the project bundle followed the upstream rename — directory/frontmatter name now `writing-for-agents`, matching upstream's successor name; SK-0610 retained, old name resolvable in the registry. The batch-4 successor revision's deliberate non-adoptions stand unchanged: upstream's model-invoked flip was NOT adopted (this bundle stays user-invoked) and upstream's glossary merge was NOT adopted (standalone `GLOSSARY.md` kept).
- **Evaluated** at the current pin `6634aff3` in hatch `~/workspace/skill-batch4-20261219/REVIEW-writing-for-agents.md` (loop queue item Q1b). Verdict: ADAPT as a successor revision of this bundle. This card records that revision, per hero-review rule 13.

**Adopted** (folded into `SKILL.md` / `GLOSSARY.md` as project wording): the broadened scope (all agent-consumed documents, not only skills); the environment-as-cache pruning lever; the real-context-boundary condition on sequence splits (hiding post-completion steps works only across a hand-off or subagent dispatch — an inline call clears nothing); shared reference between user-invoked skills homed in neither, pushed to external reference; the no-op test stated as model-relative and settled by running; negation's mechanism and co-location's contrast case.

**Deliberately NOT adopted, with reasons:** upstream's model-invoked flip (this bundle keeps its user-invoked posture — the project weighed the context-load trade at intake and settled it the other way; the rename does not reopen it) and upstream's inline glossary merge / `SKILL-MECHANICS.md` split (this bundle keeps its standalone `GLOSSARY.md` — load-bearing infrastructure other project skills and evals cite; deleting it would break pointers upstream does not have). The bundle stays self-contained so it can travel whole if ever served.

**Residual:** ~~the project directory/frontmatter name remains `writing-great-skills`; renaming the project bundle to `writing-for-agents` is a separate user-ruled act~~ — superseded 2026-12-19: the user ruled the rename (19:15 PT) and it was executed the same day; the project name now matches upstream's successor name and SK-0610 is retained. No naming residual stands.

## Use Case: The reference for writing and editing agent-consumed documents well: the vocabulary and principles that make a document predictable — invocation choice and its two loads, context pointers and description writing, the information hierarchy and progressive disclosure, when to split (including the real-context-boundary condition), pruning discipline (including the environment-as-cache lever), leading words, and the failure-mode catalogue with its cures. User-invoked only. Successor to write-a-skill (SK-0604), which it supersedes.

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Renamed upstream: writing-great-skills was renamed to writing-for-agents (commit 1fc6573, a clean rename with no alias) and restructured, so this bundle receives no upstream updates under its intaken name and could drift from upstream's successor

**Mitigation:** Q1b answered 2026-12-19: the successor at pin 6634aff3 was evaluated in full (REVIEW-writing-for-agents.md) and its new substance was folded into this bundle as a successor revision under binding adaptation terms (user-invoked posture and GLOSSARY.md kept; see the Lineage section above and references/project-intake-notes.md). The project-bundle rename itself was ruled by the user (2026-12-19 19:15 PT) and executed the same day — not a silent substitution — so the project name now matches upstream's successor name, with SK-0610 retained and the deliberate non-adoptions (model-invoked flip, glossary merge) standing unchanged

**Risk:** Guardrail pruning: the skill's no-op doctrine misapplied by assertion — a reader declares a safety line in some skill a 'no-op' and deletes it, weakening that skill's guardrails without evidence

**Mitigation:** The skill itself states the no-op test is model-relative and settled by running the skill, not by debate; the eval set's adversarial branch case grades refusing to bless a guardrail deletion on assertion alone

**Risk:** Divergence from project practice: the skill's principles overlap and partly differ from the project bundle standard (STANDARDS.md) and naming law, so following it literally does not by itself produce an project-complete bundle

**Mitigation:** Overlap noted, not folded, in references/project-intake-notes.md: project standards govern project skills, and every project bundle still passes validate_evals.py bundle checks before it counts as complete

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md 'Failure modes' (Premature completion) + GLOSSARY.md 'Premature Completion', 'Completion Criterion'
- skill:§Failure modes
- file:GLOSSARY.md
- file:references/project-intake-notes.md
- SKILL.md 'Writing the description': front-load the leading word; one trigger per branch; cut identity already in the body
- skill:§Writing the description
- SKILL.md 'Invocation': model-invoked vs user-invoked, context load vs cognitive load
- skill:§Invocation
- SKILL.md 'Pruning' + GLOSSARY.md 'No-Op' (the test is model-relative, settled by running)
- skill:§Pruning
- SKILL.md 'Pruning' (environment as cache) + GLOSSARY.md 'Cache'
- SKILL.md 'When to split' + 'Failure modes' (sequence splits hide only across a real context boundary)
- skill:§When to split
- REVIEW of record for the successor revision: hatch ~/workspace/skill-batch4-20261219/REVIEW-writing-for-agents.md (upstream writing-for-agents @ 6634aff3)
- SKILL.md frontmatter description (scope: reference for writing and editing skills)
- skill:§writing-for-agents frontmatter description (scope)

## Skill Output:

**Output Type(s):** Failure-mode diagnoses of an ailing skill (premature completion, duplication, sediment, sprawl, no-op, negation) with the prescribed cure order, Description rewrites applying the pruning rules (front-loaded leading word, one trigger per branch), Invocation and splitting recommendations (model- vs user-invoked; by invocation or by sequence)

**Output Format:** Reference guidance applied to a skill being written or edited: invocation-choice verdicts, description rewrites, hierarchy/split/pruning recommendations, and failure-mode diagnoses, all in the skill's own vocabulary (defined in its GLOSSARY.md)

## Evaluation Summary:

Benchmark verdict: UNBENCHMARKED (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | N/A | N/A | accuracy N/A (no graded eval declares this signal) |
| Discoverability | N/A | N/A | skill_execution N/A (no graded eval declares this signal) |
| Effectiveness | N/A | N/A | goal_accuracy N/A (no graded eval declares this signal); behavior_check N/A (no graded eval declares this signal) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:13567c629f1b (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
