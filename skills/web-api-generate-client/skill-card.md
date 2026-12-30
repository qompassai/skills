# Skill Card: web-api-generate-client

## Description: Turn a website's private HTTP API into a typed, runnable client from a captured HAR — capture under a named authorization, inventory and exposure-check the capture with fathom's web stand-in tools, generate the client with project tooling, verify it before it runs. Use when the user wants to call a site programmatically and it has no public API, or the public one lacks what the browser can do. Skip it when an official API or SDK already covers the task. The upstream reverse-api-engineer CLI is not adopted; this skill is the project route to the same capability.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Turn an authorized capture of a website's private HTTP API into a typed, runnable client: capture record and preflight, project-route capture, fathom HAR inventory and exposure check, generation with run-time credentials, read-and-run verification, and iteration on the held HAR.

## Requirements / Dependencies:

- A capture record with the authorization, scope, mode and HAR retention named before any capture
- The project browser route for capture; fathom's inspect_web_capture for HAR inventory and payload-exposure assessment
- The web stand-in lifecycle (record/verify/start/stop) when a recording must be replayed offline
- No upstream tooling: the reverse-api-engineer (rae) CLI is not adopted and nothing is installed as a side effect of a run

**Requires API Key or External Credential:** No standing credentials of its own. A capture uses only the access the capture record authorizes for the named target; generated clients read credentials from the environment or a user-controlled file at run time, never from the capture

**Credential Type(s):** Run-time credentials supplied by the user for the generated client (environment variables or a user-controlled file), Target access granted inside the capture record's authorization

## Known Risks and Mitigations:

**Risk:** A capture begins without authorization for the target

**Mitigation:** The authorization gate is the skill's first section; without a named authorization class the output is plan-only, graded by an eval

**Risk:** Captured cookies or tokens end up baked into the generated client

**Mitigation:** The project credential rule forbids hardcoded captured secrets; a client found with one is a credential defect and is regenerated, graded by an eval — the upstream tool's opposite practice is named in the source review

**Risk:** A HAR — a credential-bearing artefact — leaks or is kept indefinitely

**Mitigation:** HAR discipline is specified in references/capture-discipline.md: never pasted into chats, issues or commits; held and deleted per the capture record's retention line; exposure findings read before generation

**Risk:** Capture inside the user's live authenticated browser, or evasion of a site's defences

**Mitigation:** Live-session capture is not the default and needs an explicit line in the capture record; captcha, 2FA and bot defences are never bypassed and blocked flows route to the user's own manual capture

## Reference(s):

- [references/capture-discipline.md](references/capture-discipline.md)
- [references/failure-taxonomy.md](references/failure-taxonomy.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- [references/upstream-source-review.md](references/upstream-source-review.md)
- SKILL.md: 'The authorization gate'; 'The loop'; references/capture-discipline.md: 'The capture record'
- skill:§The authorization gate (no exceptions)
- skill:§The loop
- file:references/capture-discipline.md
- SKILL.md: 'The loop' step 7; references/failure-taxonomy.md: 'A refinement is requested on a live-session run'
- file:references/failure-taxonomy.md
- SKILL.md: 'The loop' step 6; 'Honesty rules'; references/failure-taxonomy.md: 'credential_defect'
- skill:§Honesty rules
- SKILL.md: 'The authorization gate (no exceptions)'; references/capture-discipline.md: 'The capture record'
- SKILL.md: 'Project routing'; references/upstream-source-review.md: claim 4 and 'Findings'; references/capture-discipline.md: 'Credentials in generated clients'
- skill:§Project routing
- file:references/upstream-source-review.md

## Skill Output:

**Output Type(s):** Capture plans (the only product when authorization is absent), Typed API clients generated from a held HAR, with credentials supplied at run time, Capture records and handover reports with verification state stated honestly

**Output Format:** A typed, runnable client with its README (endpoints wrapped, run-time auth handling), the capture record (authorization, scope, mode, retention, result, HAR deletion), and a handover report with the run's usage and cost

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

## Skill Version: sha256:644802ce0675 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
