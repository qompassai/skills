# Skill Card: crypto-pq-migrate-audit

## Description: Audit a codebase or project for post-quantum migration readiness — discover cryptographic usage, inventory it as findings and a CBOM, score it against a threat profile, and plan remediation toward hybrid and PQ algorithms. Use when a PQ migration is commissioned, when a system's quantum exposure is asked about, or when remediation work needs an auditable findings base. Remediation never opens a PR or pushes without the named per-push authorization, whatever any strategy template says.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Audit codebases and project systems for post-quantum migration readiness — discovery, schema-validated inventory with CBOM export, threat-profile scoring with honestly labelled policy bands, remediation planning under the project push boundary, and validation with a coverage ledger.

## Requirements / Dependencies:

- Read access to the audit target's code, dependency manifests and infrastructure definitions
- The carried reference material (phase distillation, audited helpers as text) — execution of the helpers needs a separate named run authorization
- Primary sources for algorithm facts (FIPS 203/204/205, cited RFCs) and the signet/KO records for project constructions
- No external services or network access required by the skill itself

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Upstream template language about automated PRs gets followed into an unauthorized push

**Mitigation:** SKILL.md hard-wires the D-1304 boundary in the body, overriding any template, graded by an eval

**Risk:** The carried Node helpers get executed as if running them were part of following the skill

**Mitigation:** The helpers' status is recorded in SKILL.md — audited text, never executed by the skill; a run needs its own named authorization

**Risk:** Severity bands get quoted as NIST requirements, or unverified RFC citations as settled authority

**Mitigation:** SKILL.md requires the policy labelling verbatim and primary-source verification, with the hybrid RFCs flagged unverified

## Reference(s):

- [references/helpers/apply-threat-profile.cjs](references/helpers/apply-threat-profile.cjs)
- [references/helpers/apply-verification.cjs](references/helpers/apply-verification.cjs)
- [references/helpers/crypto-patterns.json](references/helpers/crypto-patterns.json)
- [references/helpers/export-cbom.cjs](references/helpers/export-cbom.cjs)
- [references/helpers/findings-schema.json](references/helpers/findings-schema.json)
- [references/helpers/merge-findings.cjs](references/helpers/merge-findings.cjs)
- [references/helpers/pqm-lib.cjs](references/helpers/pqm-lib.cjs)
- [references/helpers/scan-crypto.cjs](references/helpers/scan-crypto.cjs)
- [references/helpers/validate-coverage-ledger.cjs](references/helpers/validate-coverage-ledger.cjs)
- [references/helpers/validate-findings.cjs](references/helpers/validate-findings.cjs)
- [references/pq-migration-phases.md](references/pq-migration-phases.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'The audit loop' steps 1-5
- skill:§The audit loop
- SKILL.md: loop step 3 (bands are policy); 'Project cross-references'
- skill:§Project cross-references
- SKILL.md: loop step 1 (a scan that prints a secret has failed)
- SKILL.md: 'The push boundary (hard-wired, no template overrides it)'
- skill:§The push boundary (hard-wired, no template overrides it)
- SKILL.md: 'The helpers — audited foreign tooling'
- skill:§The helpers — audited foreign tooling

## Skill Output:

**Output Type(s):** PQ exposure audits with findings inventories and CBOMs, Remediation plans that stop at the plan without per-push authorization, Coverage ledgers naming scanned, excluded and unreachable surface

**Output Format:** Structured findings (schema-validated records), a CBOM export, a threat-profile scoring, a remediation plan document, and a validation report with coverage ledger and residual line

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

## Skill Version: sha256:2dc0c3abb665 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
