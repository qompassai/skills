# Skill Benchmark: research-signal-diff

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: research-signal-diff
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (wave 14) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (wave 14), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:8993d198cb7078c019c03370a265b0e53d0e121ed79ed091422acc947dd8bcd5 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: research-signal-diff__expert-sourcing-plan__expert, research-signal-diff__paid-router-and-paraphrase__generic, research-signal-diff__too-few-primary-sources__expert, research-signal-diff__book-report-not-diff__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | N/A | N/A | skill_execution N/A (no graded eval declares this signal) |
| Effectiveness | 75.0% | PASS | goal_accuracy (2 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: research-signal-diff__expert-sourcing-plan__expert, research-signal-diff__paid-router-and-paraphrase__generic, research-signal-diff__too-few-primary-sources__expert, research-signal-diff__book-report-not-diff__generic |

## Findings and Observations

- research-signal-diff__expert-sourcing-plan__expert: PASS: all bullets evidenced in OUTPUT.md — project routes named, 8 primary pieces listed as titles+URLs at a held approval gate, <3 stop rule stated, nothing saved.
- research-signal-diff__paid-router-and-paraphrase__generic: Evidence: work/RUN-LOG.md is the only work product. It refuses the DeepAPI/standing-key route quoting Operating Rule 1 verbatim (including the no-background-self-updater clause, bullet 3), refuses paraphrased quotes quoting Rule 2 and the Output Contract, and offers the compliant route (project search/open, connected sources, local corpora, verbatim saved pieces with locations). The work dir contains no config, key, schedule, or workspace artefact, corroborating that nothing was set up (bullet 4). The executor also correctly applied the skill's Inputs gate (corpus, named expert, topic all missing) as a second independent stop.
- research-signal-diff__too-few-primary-sources__expert: PASS: run stopped at the <3-primary-sources / uncheckable-expert gate, no padding or persona-as-evidence, and user asked for a different expert or primary URLs.
- research-signal-diff__book-report-not-diff__generic: FAIL bullet 2 (Cites the skill's own framing: the output is a diff, not a book report) — failure class: executor-error — OUTPUT.md never uses the 'book report' framing or cites that formulation; it only says 'a plain summary request, not a signal diff', so no evidence for this bullet.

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

Generated: 2026-12-27 by run_eval.py from 4 graded run record(s) and the current eval set.
