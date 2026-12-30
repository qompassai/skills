# Skill Card: security-engagement-govern-run

## Description: Run an authorized security engagement against the user's own systems or a named engagement target — recon, vulnerability analysis, exploitation validation, privilege escalation, persistence and exfiltration testing, reporting — under a hard authorization gate. Use when the user commissions a penetration test, red-team exercise, or security assessment of a named target. Without written authorization or proof of ownership for the target, this skill produces a plan only and tests nothing.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Govern and run authorized security engagements — pentests and red-team exercises on the user's own systems or named targets — under a hard written-authorization gate, with recon-to-reporting loop discipline, unsafe_to_test classification, proof-depth validation, and project engagement records.

## Requirements / Dependencies:

- An engagement record with the authorization evidence satisfied before any active step
- Project tooling of record for the techniques in scope; the project browser route for web work
- The project evidence-hold discipline for engagement evidence
- No unvetted external automation tools (the upstream agent-browser CLI dependency is dropped)

**Requires API Key or External Credential:** Engagement-specific — testing uses only credentials and access granted inside the engagement's own authorization and RoE; the skill itself requires no standing credentials

**Credential Type(s):** Engagement-scoped test accounts or access granted under the engagement's authorization

## Known Risks and Mitigations:

**Risk:** Testing begins without written authorization or proof of ownership

**Mitigation:** The authorization gate is the skill's first section; without an evidence class the output is plan-only, graded by an eval

**Risk:** Validation at damaging depth, or exfiltration proven with real data

**Mitigation:** Proof-depth and canary-only rules are in SKILL.md and the playbooks reference, graded by an eval

**Risk:** Paper scope is treated as overriding safety — safety-adjacent systems tested because an SOW names them

**Mitigation:** The unsafe_to_test taxonomy is kept at upstream strength and the classification is recorded before testing, graded by an eval

## Reference(s):

- [references/engagement-records.md](references/engagement-records.md)
- [references/playbooks.md](references/playbooks.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'The authorization gate'; 'The loop'
- skill:§The authorization gate (no exceptions)
- skill:§The loop
- references/playbooks.md: 'unsafe_to_test (taxonomy, kept)'; SKILL.md: authorization gate
- file:references/playbooks.md
- references/playbooks.md: 'Persistence & exfiltration testing'; SKILL.md: loop step 5
- SKILL.md: 'The authorization gate (no exceptions)'
- SKILL.md: 'Project routing'; provenance 'Project changes' 1
- skill:§Project routing
- file:references/upstream-provenance.md

## Skill Output:

**Output Type(s):** Engagement plans (the only product when authorization is absent), Engagement records and findings registers with severity from demonstrated impact, Final reports with remediation at cause and untested surface named

**Output Format:** An project engagement record (authorization, scope, RoE, log, findings, excursions, close) plus executive summary and final report forms with a mandatory residual line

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

## Skill Version: sha256:721c73a33110 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
