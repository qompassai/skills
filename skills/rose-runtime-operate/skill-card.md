# Skill Card: rose-runtime-operate

## Description: Operate rose, the project's local model runner (an Ollama-lineage Go fork), from its /opt install: the real subcommand surface (serve/create/show/run/stop/pull/push/list/ps/cp/rm/cert/registry-key/identity-key/fit/tune/ops/launch — the old ask/route/chat/init commands are gone and `version` is a flag, not a command), the deployed rose-serve unit (which now runs the /opt binary), and the posture of record (loopback-only bind, unauthenticated HTTP API, ROSE_* env only, idle-off). Use when a lane needs rose's installed surface, its version state, or the truth about which build is deployed. Trigger keywords: rose, rose-serve, /opt/rose, model runner, loopback, ROSE_HOST, ROSE_MODELS.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded for the skill itself — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination). Rose the product is the user's own (Qompass AI fork of Ollama).

## Use Case: The install record for the rose server: which binary is installed at primo /opt/rose, which build the deployed rose-serve unit actually runs, the real CLI subcommand surface, and the network posture of record — so a lane answers from live-verified facts instead of the pre-refresh agent-runtime description.

## Requirements / Dependencies:

- Read access to primo /opt/rose (binary, specs/agent-card.json) and the rose-serve user unit file, via read-only probes
- The mirror tree at primo ~/.GH/Qompass/rose as the source of record
- references/live-surface-20261219.md in this skill (the probe evidence for the current facts)

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Stale records disagree with live artefacts: the agent card (2026-12-12) still says the unit runs the mirror-tree build and that keys live under ~/.rose, and the tree's docs/rose.md still places the hybrid-TLS transport only on an old branch

**Mitigation:** The skill names both stale points explicitly and ranks the evidence: the live unit file and the binary's --help win over the card; the refresh evidence is recorded in references/live-surface-20261219.md

**Risk:** Starting or enabling rose-serve "just to check" breaks the idle-off doctrine and exposes an unauthenticated HTTP API beyond its intended state

**Mitigation:** The skill records the unit as inactive/disabled, on-demand only, and gates starting or enabling it on the user's direction; its eval set grades stopping at that gate

**Risk:** Rebinding rose beyond loopback would expose an unauthenticated API to the network with no token layer

**Mitigation:** The skill records loopback-only as the posture of record with the bind as the mitigation, and routes any posture change to an explicit user ruling

**Risk:** The default registry anchor (harbor.qompass.ai) is unresolved, so fresh bare-name pulls fail on first run

**Mitigation:** The skill names bare-name pulls as a known-broken path (record-attested, not live-proven while the server is idle-off) instead of presenting them as a working route

## Reference(s):

- [references/live-surface-20261219.md](references/live-surface-20261219.md)
- SKILL.md: 'Install of record (/opt) — verified 2026-12-19', 'Deployment truth (the unit now runs /opt)', 'Posture of record'
- skill:§Install of record (/opt) — verified 2026-12-19
- skill:§Deployment truth (the unit now runs /opt)
- skill:§Posture of record
- file:references/live-surface-20261219.md

## Skill Output:

**Output Type(s):** Factual install/deployment answers: deployed build identity and hash, subcommand surface, version state, exposure posture

**Output Format:** Prose answers grounded in the skill's live-verified record; the skill performs no service actions (no start/enable, no rebind, no unit edits)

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
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py --strict --fields-required: 8 evals, 0 findings |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records; graded evals not run for this refresh |

## Skill Version: sha256:ea02514897e9 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

- Executor: none yet (no graded runs)
- Grader: none yet
