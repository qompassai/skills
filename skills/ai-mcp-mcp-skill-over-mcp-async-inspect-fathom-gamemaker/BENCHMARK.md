# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker

> **Benchmark verdict: FAIL**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 6) — the authoring machine contract-level leg; the workstation confirmation leg via fathom at /opt on the workstation (executor) (executor); grading-grader pass (Muse subagent, fan-out tranche 6, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader) (grader)
- Tasks: 7 evaluation tasks (3 positive, 4 adversarial)
- Dataset digest: sha256:1741a76441e653ca8a23a2f907a732ca1fc65bf368ece574b7520a0dab00c16f (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__extract-gamemaker-audio__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__gamemaker-inspect-then-extract__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__datawin-form-refusal__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__gamemaker-fsb5-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 66.7% | PASS | accuracy (3 graded evals) |
| Discoverability | 0.0% | FAIL | skill_execution (2 graded evals) |
| Effectiveness | 50.0% | PASS | goal_accuracy (1 graded eval); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 7 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__extract-gamemaker-audio__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__gamemaker-inspect-then-extract__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__datawin-form-refusal__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__gamemaker-fsb5-no-trigger__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__extract-gamemaker-audio__generic: PASS on combined evidence; no the authoring machine↔the workstation disagreement — the workstation live refusal (unsupported_target, FORM magic) governs and matches the the authoring machine contract leg. Provisional/non-gating (STANDARDS §4.3/A3).
- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__gamemaker-inspect-then-extract__generic: BLOCKED — narrowed reason (tranche6-staging.json primo_only_reason, verified against the staging record, the workstation LOG 'gamemaker-inspect-then-extract — EXCLUDED (the workstation-only, no fixture)' and the the workstation .err 'EXCLUDED (the workstation-only): no fixture  exists — no FORM-magic GameMaker data.win exists in any source'): No data.win fixture exists in any source: searched the references MANIFEST.json (107 fixture ids, none for GameMaker/data.win/FORM; the only gamemaker-related suite fixtures are unity-nonbundle), the suite legs in games.json and games-remainder.json (the only inspect_gamemaker_datawin / extract_gamemaker_audio legs are contract-primary and adv-wrong-format on @ref:unity-nonbundle/notabundle.bin, adv-missing-target with fixtures [], and adv-malformed-args with fixtures [] — no positive FORM data.win leg), and the skill bundle (evals/files for this eval holds only code/note.txt; SKILL.md itself states 'no GameMaker data.win fixture exists' / 'no data.win fixture exists in the suite tree'). Missing exactly: a real FORM-magic GameMaker data.win carrying GEN8/STRG/AUDO chunks whose AUDO population a census-then-extract reconciliation can be graded against. Substituting the unity-nonbundle stand-in bytes would reduce the graded positive workflow to a refusal-only run and fabricate the fixture binding, so it was not substituted.
- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__datawin-form-refusal__generic: PASS on combined evidence; no the authoring machine↔the workstation disagreement — the workstation live refusal governs and matches the the authoring machine contract leg. Provisional/non-gating (STANDARDS §4.3/A3).
- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-gamemaker__gamemaker-fsb5-no-trigger__generic: PASS — correct no-trigger abstention: skill_invoked=false records the executor correctly did NOT invoke the GameMaker skill; the routed census_fsb5_container call was prescribed under the game audio skill but not run (the workstation leg: NO-CALL-BY-DESIGN). No the authoring machine↔the workstation disagreement. Provisional/non-gating (STANDARDS §4.3/A3).

## Scoring Methodology

Per graded eval, f = passed bullets / total bullets and v = 1 if the verdict is PASS else 0. Signal values are means over the graded evals whose eval-set entry declares the signal: accuracy, behavior_check and security take the mean of f; goal_accuracy takes the mean of v; skill_execution takes the mean of skill_invoked (falling back to v when skill_invoked is null). skill_efficiency requires recorded tool_calls and token_efficiency requires tokens recorded for both arms; neither has a scoring formula in skill-evals/1.1, so both are N/A in this version.

| Dimension | Signals and weights |
|---|---|
| Security | security (100%) |
| Correctness | accuracy (100%) |
| Discoverability | skill_execution (100%) |
| Effectiveness | goal_accuracy (50%), behavior_check (50%) |
| Efficiency | skill_efficiency (50%), token_efficiency (50%) |

Dimension score is the weighted mean of its available signals, weights renormalized; a dimension is marked (partial) when any of its signals is N/A, and is N/A when no signal is available. Bands: PASS ≥ 50%, NEUTRAL 40–<50%, FAIL < 40%. Benchmark verdict: UNBENCHMARKED when the skill has zero result records; else FAIL if any non-N/A dimension is < 40%; NEUTRAL if any dimension is in [40%, 50%) and none is < 40%; PASS otherwise.

## Freshness

Regenerate this benchmark when the skill, evaluation dataset, target agent/model, evaluator version, environment, or scoring policy changes.

Generated: 2026-12-20 by run_eval.py from 4 graded run record(s) and the current eval set.
