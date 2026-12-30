# Skill Card: find-skills

## Description: Helps users discover and install agent skills. Use when the user asks to find or install a skill, or asks whether one exists for a task. Skip ordinary how-to questions that need no new capability.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Discover skills from the external open agent skills ecosystem (skills.sh): check the leaderboard first, search with the Skills CLI, verify a candidate's install count, source reputation, and GitHub stars before recommending it, and present verified options with install information — discovery only in this project; installs route through project intake.

## Requirements / Dependencies:

- Web access to the skills.sh leaderboard (https://skills.sh/) for the leaderboard-first step
- The Skills CLI via npx (`npx skills find`) for ecosystem search, when the leaderboard does not cover the need
- GitHub access to verify a candidate's source repository stars and reputation
- Project intake/provenance process for any install (references/project-intake-notes.md) — this skill is discovery-only in this project

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Step 6 instructs installing third-party skills with `npx skills add <package> -g -y` — a global install with confirmation skipped — which would land unvetted third-party code in the project

**Mitigation:** Recorded by name in references/project-intake-notes.md: in this project the skill is scoped to DISCOVERY ONLY; any install routes through the project intake/provenance process, never the -g -y route, and an eval tests exactly that branch

**Risk:** A plausible-looking search result is recommended without verification, importing a low-quality or untrustworthy third-party skill

**Mitigation:** Step 4 quality verification is mandatory before recommending: prefer 1K+ installs, caution under 100, prefer official sources (vercel-labs, anthropics, microsoft), treat sub-100-star repos with skepticism

**Risk:** The skill triggers on ordinary how-to questions that need no new capability, adding search overhead and noise

**Mitigation:** The skill's own scope limits it to find/install/exists questions; ordinary how-to questions are answered directly, and a no-trigger adversarial eval pins that boundary

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md: 'Step 1: Understand What They Need', 'Step 2: Check the Leaderboard First', 'Step 3: Search for Skills'
- skill:§Step 2: Check the Leaderboard First
- skill:§Step 3: Search for Skills
- file:references/project-intake-notes.md
- SKILL.md: 'Step 4: Verify Quality Before Recommending'
- skill:§Step 4: Verify Quality Before Recommending
- file:SKILL.md
- SKILL.md: 'Step 5: Present Options to the User'
- skill:§Step 5: Present Options to the User
- SKILL.md: 'When to Use This Skill'
- skill:§When to Use This Skill
- SKILL.md: 'Step 6: Offer to Install'; references/project-intake-notes.md (Step 6 flag)
- skill:§Step 6: Offer to Install

## Skill Output:

**Output Type(s):** Leaderboard-first survey of well-known skills for a domain, CLI search results for a specific capability (`npx skills find <query>`), Quality verification of a candidate (install count, source reputation, GitHub stars), Presented options with install information for the user to choose from

**Output Format:** A shortlist of verified candidate skills, each presented with name, purpose, install count, source, install information, and a skills.sh link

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

## Skill Version: sha256:602c4d6e1598 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
