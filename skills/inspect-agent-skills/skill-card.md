# Skill Card: inspect-agent-skills

## Description: Review AI agent skills before installation using the project's two-state SkillSpector step and source-aware semantic review. Use when asked whether a skill or downloaded skill folder is safe, trustworthy, installable, over-permissioned, or malicious, or when an intake review must state the Tier-1 scanner status honestly. The verdict vocabulary is the project's ADAPT / ADOPT-VERBATIM / REFERENCE / REJECT.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Review AI agent skills before installation, for continued installation, or for submission: resolve the exact artefact that will be installed (never the default branch), run the two-state SkillSpector step (pinned scan to a per-run mktemp report with findings by rule ID, or the NOT RUN (STANDARDS A1) header line with the manual line only), read the target source read-only, apply the ten-point semantic review including the runtime-generated-files clause, and close with an project verdict (ADAPT / ADOPT-VERBATIM / REFERENCE / REJECT).

## Requirements / Dependencies:

- A pinned SkillSpector install per STANDARDS A1 for the State A scan leg only; the manual line needs none
- Read-only inspection tools (find, rg, sed, jq, file, git diff) and the resolved target artefact at its pinned version or commit
- An offline OSV snapshot when the target is a private or health-data skill; otherwise that review proceeds on the manual line

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** An unpinned scanner run, or a manual-only review reported as a scan, misstates the project's Tier-1 state and launders the interim control under the scanner's name

**Mitigation:** SKILL.md replaces the scan step with the two-state project step: a pinned install per A1 or the verbatim NOT RUN header line, with the manual line named as the interim control and never as a scan (references/interim-control.md)

**Risk:** Executing a target skill's scripts to check them would give an unreviewed, untrusted artefact machine access before any verdict exists

**Mitigation:** The operating rules forbid executing target scripts for any reason, including to check them; review is read-only inspection and the scanner itself never executes the scanned skill

**Risk:** The scanner's live OSV lookups send dependency names and versions to OSV.dev, leaking the shape of a private or health-data skill's stack off the project

**Mitigation:** SKILL.md states the A1 default route for those classes (--no-llm with an offline OSV snapshot) and falls back to the manual line when no snapshot is available, rather than taking the live route

## Reference(s):

- [references/a1-gate-terms.md](references/a1-gate-terms.md)
- [references/interim-control.md](references/interim-control.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- [references/verdict-mapping.md](references/verdict-mapping.md)
- SKILL.md: 'Review Workflow' steps 1-2 (artefact-exactness, two-state scan step); references/a1-gate-terms.md: 'Pin discipline', 'Findings discipline'
- skill:§Review Workflow
- skill:§Operating Rules
- file:references/a1-gate-terms.md
- SKILL.md: 'Review Workflow' step 1 (runtime-generated files clause); 'Operating Rules' (do not execute scripts from the target skill)
- SKILL.md: 'Operating Rules' (offline-OSV note); references/a1-gate-terms.md: 'Default route for private and health-data skills'
- SKILL.md: 'Goal' (the procedure decides the disposition of a skill proposed for installation or review); description trigger family (safe / trustworthy / installable / over-permissioned / malicious)
- skill:§Goal
- file:references/interim-control.md
- SKILL.md: 'Review Workflow' step 2 (two-state project step, State B); references/interim-control.md: 'The naming rule'
- SKILL.md: 'Operating Rules' (do not execute scripts from the target skill); 'Review Workflow' step 1 (do not run installer scripts from the target)

## Skill Output:

**Output Type(s):** Security triage reports for AI agent skills proposed for installation, continued installation, or review, Project verdicts (ADAPT, ADOPT-VERBATIM, REFERENCE, REJECT) grounded in static evidence and semantic review, Scanner-status statements that keep the Tier-1 gate state honest under STANDARDS A1

**Output Format:** A concise security triage report in the project report shape: Source line with the resolved version or commit, the scanner-status line (pinned version+commit in State A, or the verbatim 'SkillSpector: NOT RUN (STANDARDS A1)' in State B), one project verdict, a signal overview, key evidence by rule ID or manual citation, a diagnosis, and guardrails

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
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:67da8b5b47f2 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
