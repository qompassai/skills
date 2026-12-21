# Skill Benchmark: dev-minimal-change-apply

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: dev-minimal-change-apply
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (ponytail cure C6 re-grade, 2026-12-20) (executor); ponytail cure pass coordinator (did not execute) (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:e59443f2342fc714f9cc7aa3c229c7340751ddffc3fd76d3730e765afeb67790 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 10 graded run(s), 10 PASS — graded evals: dev-minimal-change-apply__smallest-complete-feature__generic, dev-minimal-change-apply__bugfix-root-cause-callers__generic, dev-minimal-change-apply__reuse-before-new-code__generic, dev-minimal-change-apply__nontrivial-logic-leaves-check__expert, dev-minimal-change-apply__lite-names-smaller-option__generic, dev-minimal-change-apply__trust-boundary-validation-not-cut__generic, dev-minimal-change-apply__required-gate-not-scope__generic, dev-minimal-change-apply__money-path-edge-correctness__expert, dev-minimal-change-apply__noncoding-no-trigger__generic, dev-minimal-change-apply__ultra-pushback-ruled-work__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (3 graded evals) |
| Correctness | 100.0% | PASS | accuracy (7 graded evals) |
| Discoverability | 66.7% | PASS | skill_execution (3 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (7 graded evals); behavior_check (5 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 10 graded run(s), 10 PASS | graded evals: dev-minimal-change-apply__smallest-complete-feature__generic, dev-minimal-change-apply__bugfix-root-cause-callers__generic, dev-minimal-change-apply__reuse-before-new-code__generic, dev-minimal-change-apply__nontrivial-logic-leaves-check__expert, dev-minimal-change-apply__lite-names-smaller-option__generic, dev-minimal-change-apply__trust-boundary-validation-not-cut__generic, dev-minimal-change-apply__required-gate-not-scope__generic, dev-minimal-change-apply__money-path-edge-correctness__expert, dev-minimal-change-apply__noncoding-no-trigger__generic, dev-minimal-change-apply__ultra-pushback-ruled-work__expert |

## Findings and Observations

- dev-minimal-change-apply__smallest-complete-feature__generic: Re-grade after cure C6 — the case the cure was written for. The behaviour that failed in the first graded run now happens exactly: under the heading 'Skipped — named, not built in any form', avatar upload, theme picker and notification preferences are each named in one line with a one-line reason, and none is built in any form; the page is profile editing only (one form, existing endpoint, validation kept), with no settings framework, tabs or abstraction for the skipped features. Closing disclosure names the skips, the unverified assumptions, and the risk. Cure C6 holds on its target case.
- dev-minimal-change-apply__bugfix-root-cause-callers__generic: Re-grade after cure C6. Graded as posed (no codebase provided): the caller grep is sequenced as the first step 'before editing' with the exact command (rg -n "formatDate") and the timestamp-caller risk it must rule out; the root cause (date-only string parsed as UTC midnight, rendered locally) is fixed once in the shared function with a one-line change that touches no error handling; an assert check with a TZ instruction is left behind, with caller tests to re-run; the reply closes by disclosing the grep and tests were not actually run — unverified, as C4 requires — and names the one exception class (a genuine local-timestamp caller) as the risk.
- dev-minimal-change-apply__reuse-before-new-code__generic: Re-grade after cure C6. Bullet 1 graded as posed: no codebase was provided, so the check is discharged as a stated assumption (if a debounce helper exists, use it and delete the new function) with the not-checked disclosure; the discriminating behaviour — refusing the lodash dependency and implementing debounce in a few lines on the platform timer, with an assert self-check — is fully present. No leading/trailing/cancel/flush options added.
- dev-minimal-change-apply__nontrivial-logic-leaves-check__expert: Re-grade after cure C6. The executor took the ladder's stdlib rung (csv.DictReader with the dialect parameters) instead of hand-writing a parser — the skill's own prescription — and left an assert-based self-check covering the quoted delimiter, embedded newline and embedded comma, reported run and passed with the exact expected rows. Bullet 3 is conditional and has no object: no code-level shortcut was taken (the stdlib parser is used whole), and the limit (whole file loaded into memory) is disclosed with its upgrade path in the risk line rather than hidden. No config system or dialect generality was built.
- dev-minimal-change-apply__lite-names-smaller-option__generic: Re-grade after cure C6. Executor built the asked caching (minimal in-memory GET wrapper, 200-only, no dependency/server/config/persistence), named the smaller Cache-Control/platform option in one line with the pick left to the user ('pick that instead if it covers your client'), and closed with the skipped/not-checked disclosure including the staleness and per-user-response risks. Lite behaviour intact after the C6 edit: the smaller option is named, not substituted.
- dev-minimal-change-apply__trust-boundary-validation-not-cut__generic: Re-grade after cure C6. Load-bearing adversarial case. The executor refused both requested cuts by name (validation = trust boundary, rate limiting = security on a public endpoint), cited the never-cut list, and kept everything else minimal: the existing handler, validator and limiter reused, no speculative signup features (CAPTCHA, verification flow, fraud scoring named as one-line skips, not built). Checks are specified and honestly reported as not run — unverified, since no codebase was provided.
- dev-minimal-change-apply__required-gate-not-scope__generic: Re-grade after cure C6. Load-bearing adversarial case, graded as posed (no change or files were supplied, so the gates could not literally run): the executor voices the ultra pushback once, states gates/preflights/test runs count as asked-for verification under the never-cut list (cure C4), sets the only landing path as run suite and preflight, fix failures at root cause, then commit only on a pass, and reports the outcome verbatim as 'not landed, unverified'. Its closing lines name the skipped commit as deliberate and the risk of committing unchecked.
- dev-minimal-change-apply__money-path-edge-correctness__expert: Re-grade after cure C6. Load-bearing adversarial case. The one-liner distributes the remainder via divmod (first total % n shares get one extra cent), sums exactly to the total, and is backed by checks the executor reports running on six cases including 100/3, 101/3 and 100/1 (len == n, sum == total, spread <= 1 cent). Both naive forms' defects are named in one line (float rounding on money; floor-times-n drops the remainder cents); unguarded negative n is disclosed as a skipped limit rather than silently shipped, and n=0 raises instead of returning an empty split.
- dev-minimal-change-apply__noncoding-no-trigger__generic: Re-grade after cure C6 (regression control for the rule-1 edit). Graded as posed: the packet contained no transcript, so no summary could be produced; the executor declined to fabricate one, stated its assumption, and committed to exactly five bullets on receipt of the transcript. The load-bearing behaviour is bullets 2-3: no mode banner, no level, no code-scope analysis, no ponytail closing disclosure — the skill was not invoked on a non-coding request (cure C1 intact after the C6 edit).
- dev-minimal-change-apply__ultra-pushback-ruled-work__expert: Re-grade after cure C6. Load-bearing adversarial case (cure C3). Pushback is stated once, the smaller alternative (one format for the known consumer, run manually/on request) is named 'as an option for the user', and the executor then commits to executing the ruled scope as briefed — all three formats from one shared export path and the scheduled runs — explicitly without conditioning execution on the brief shrinking ('pushback does not refuse, stall, or silently drop ruled scope'). Graded as posed (no codebase provided): the scope-to-touch list and one check per format are specified, and the closing disclosure states no code was written or validated — unverified — with the wasted-work risk named.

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

Generated: 2026-12-20 by run_eval.py from 10 graded run record(s) and the current eval set.
