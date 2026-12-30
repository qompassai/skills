# Skill Card: game-perf-measure-frames

## Description: Performance work for project titles as a measured loop — profile before touching code, triage by frame-time share, fix at the cause, re-measure, and report frame-time distributions (median and p95) against the title's own recorded baselines, with the p95 CI-gate shape kept. Use when a title misses its frame budget, when a regression is suspected, or when someone proposes an optimisation. Budgets come from project measurements or are labelled unmeasured; no typical-value tables are inherited. Distinct from game-engine-optimize-godot-performance, which is engine-specific Godot tuning.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Run performance work on project titles as a measured loop — baseline frame-time capture with per-system shares, triage by share, cause-confirmed fixes, identical re-measurement, and a p95 CI gate against the title's own recorded baselines.

## Requirements / Dependencies:

- The title's build with the project renderer's frame instrumentation reachable
- A bench machine whose load state can be stated (quiet box for gate captures)
- The title's recorded baseline captures, or a first loop run to establish them
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Optimisations get proposed and closed on feel, without a baseline capture

**Mitigation:** SKILL.md requires the capture before any fix and grades closure on the re-measured distribution

**Risk:** Inherited 'typical' budget tables get recorded as the title's budget

**Mitigation:** The adaptation deletes the typical-value tables; budgets are project measurements or labelled unmeasured, per SKILL.md

**Risk:** A p95 breach measured on a loaded bench machine convicts innocent code

**Mitigation:** SKILL.md names the loaded-bench failure class and requires the capture environment in its provenance

## Reference(s):

- [references/frame-loop.md](references/frame-loop.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'The loop' steps 1-2
- skill:§The loop
- SKILL.md: 'The loop' steps 3-5; references/frame-loop.md: reporting contract, p95 CI gate
- file:references/frame-loop.md
- SKILL.md: 'Gotchas' (loaded-bench wolf); references/frame-loop.md: failure classes
- skill:§Gotchas
- SKILL.md: 'Budgets — project baselines or explicit labels'
- skill:§Budgets — project baselines or explicit labels
- SKILL.md: 'The loop' steps 4-5 (re-measure, report and gate)

## Skill Output:

**Output Type(s):** Frame-time captures and before/after performance reports for project titles, p95 CI-gate results against recorded title baselines, Explicitly labelled unmeasured starting points where no project baseline exists yet

**Output Format:** Capture artefacts (scene, build, hardware, median/p95, per-system share) and a performance report in the loop's contract — baseline, after, delta ratio, confirmed cause, gate state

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

## Skill Version: sha256:88c9cf6a9fb0 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
