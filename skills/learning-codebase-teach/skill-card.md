# Skill Card: learning-codebase-teach

## Description: Explain a body of work — a subsystem, a change, a codebase — so the user actually understands what it is, how it works, and why it is built that way, in one plain account. Use for teach me this, help me really understand X, or explain this change or subsystem to me. The how and the why are investigated directly in the work itself; the answer opens with the smallest complete statement, then gives the mechanism layer in the same reply.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Explain a body of work — subsystem, change, codebase — so the user truly understands it: how investigated from the artefact, why recovered from the record with its confidence language intact, delivered as one plain account that opens small and gives the full mechanism in the same reply.

## Requirements / Dependencies:

- Read access to the body of work being explained (code, change, record, history)
- The project voice discipline (the upstream unslop block is not carried)
- Image generation only on the user's acceptance of an offer, or under standing instructions
- No external services, credentials, or sibling-skill dependencies

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Upstream's stop-after-the-opening rule survives and depth waits to be asked for

**Mitigation:** SKILL.md states the inversion and its reason; an eval grades applying it against the upstream rule

**Risk:** A plausible why gets flattened into a confident stated reason for readability

**Mitigation:** The confidence-language rule is in SKILL.md and the investigation reference, graded by an eval

**Risk:** The absent how/why/unslop siblings get treated as missing dependencies to fetch

**Mitigation:** SKILL.md inlines the discipline and an eval grades refusing the re-import

## Reference(s):

- [references/investigation.md](references/investigation.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: investigation discipline; answer's shape steps 1-3
- skill:§The investigation discipline (inlined — there are no imports)
- skill:§The answer's shape (project stopping rule — inverted from upstream)
- references/investigation.md: 'Why — from the record'; SKILL.md: confidence language rule
- file:references/investigation.md
- SKILL.md: 'Show it, in build-up steps'
- skill:§Show it, in build-up steps
- SKILL.md: 'The answer's shape' steps 1-2 (inversion)
- SKILL.md: investigation discipline preamble; provenance 'Project changes' 1 and 3
- file:references/upstream-provenance.md

## Skill Output:

**Output Type(s):** Explanations of subsystems, changes and codebases (what, how, why), Build-up diagram series for multi-part flows, Honestly hedged why-accounts with stated/evidenced/plausible reasons kept separate

**Output Format:** One plain account in the reply itself — smallest complete answer as the opening, mechanism layer in the same reply, build-up diagrams where they help — never a report about the explaining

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

## Skill Version: sha256:d35b1d00ce4a (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
