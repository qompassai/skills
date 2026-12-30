# Skill Card: write-a-skill

## Description: Create a new agent skill with proper structure, progressive disclosure, and bundled resources.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: SUPERSEDED-BY writing-for-agents (SK-0610; intaken as writing-great-skills, project-renamed to writing-for-agents 2026-12-19), marked 2026-12-19 under loop queue item Q1 — this bundle is retained as the pinned historical predecessor, not removed, and new skill-authoring work should use the successor. Original use case: Create a new agent skill the upstream way: gather requirements (domain, use cases, scripts vs instructions, reference materials), draft SKILL.md from the template with a compliant trigger-bearing description, split files and add scripts where the rules call for them, then review the draft with the user against the checklist.

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Superseded upstream: write-a-skill was removed upstream in commit 47bde84 and replaced by writing-great-skills (since renamed upstream to writing-for-agents), so this bundle preserves guidance its author no longer ships and will receive no upstream updates under this name

**Mitigation:** Recorded prominently in references/project-intake-notes.md; the bundle is kept verbatim under its original name as a pinned historical version. The successor, writing-great-skills, was intaken on 2026-12-19 under loop queue item Q1 and registered as SK-0610 (project-renamed to writing-for-agents later the same day, SK-0610 retained), and this skill is marked SUPERSEDED-BY it on this card and in the registry; removal of this bundle would be a separate user act

**Risk:** Divergence from project practice: this skill's authoring rules (under-100-line SKILL.md, 500-line split threshold, its own description format) overlap and partly differ from the project bundle standard in STANDARDS.md, so following it literally can produce a skill that fails project bundle validation

**Mitigation:** Overlap noted, not folded, in references/project-intake-notes.md: project practice governs project skills, and every project bundle still passes validate_evals.py bundle checks before it counts as complete

**Risk:** A vague description ships with the skill, making it indistinguishable from other skills at load-decision time, since the description is the only thing an agent sees when choosing a skill

**Mitigation:** The skill's own Description Requirements are enforced in review: max 1024 chars, third person, capability sentence plus a 'Use when' trigger sentence; the eval set includes an adversarial case that must push back on 'Helps with documents.'

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md: 'Process' steps 1-3
- skill:§Process
- file:references/project-intake-notes.md
- SKILL.md: 'SKILL.md Template', 'When to Add Scripts', 'When to Split Files'
- skill:§SKILL.md Template
- skill:§When to Add Scripts
- skill:§When to Split Files
- SKILL.md: 'Review Checklist', 'Description Requirements'
- skill:§Review Checklist
- skill:§Description Requirements
- SKILL.md: 'Description Requirements' (Good example / Bad example)
- SKILL.md: 'When to Add Scripts'; project credential-handling rules recorded in references/project-intake-notes.md
- file:LICENSE

## Skill Output:

**Output Type(s):** SKILL.md draft with a compliant description (max 1024 chars, third person, 'Use when' triggers), Reference files split out when content exceeds the skill's thresholds, Utility scripts for deterministic operations, where required, Review-checklist verdict on a drafted skill

**Output Format:** A drafted skill directory: SKILL.md built from the upstream template, plus reference files and utility scripts where the skill's split/script rules call for them, presented to the user for review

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

## Skill Version: sha256:98a9b019c253 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
