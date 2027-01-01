---
name: models-eval-analyse-results
description: Analyse a completed model/agent evaluation run into decisions — per-task and per-slice breakdowns, failure clustering, and comparisons against the baseline run — instead of reporting a single aggregate score. Use after any project eval (phlow workflows, Clef, trial bars) produces results.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `nemo-gym-analyzing-results` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored tool-agnostically. -->

# Eval results analysis

An aggregate score is where understanding goes to die. Analyse in this order:

1. **Per-task table.** Every task's score, both arms (candidate vs baseline) where a comparison exists. Sort by delta, worst first — the regressions are the news.
2. **Slice by structure.** Group by the axes the work itself has (task family, difficulty, input length, tool use). A flat average hides a broken slice behind ten healthy ones.
3. **Cluster the failures.** Read the actual failing transcripts/outputs and name the failure classes (the project names failure classes in advance for new work; for analysis, cluster first, then check the clusters against the pre-named classes and report both). Count per class; the largest class is the next fix.
4. **Check the harness before the model.** Score anomalies that correlate with infrastructure (timeouts, truncation, environment errors) are harness results, not model results — separate them before concluding anything (the infra-vs-program classification: score anomalies that correlate with infrastructure are harness results, separated before any model conclusion).
5. **Write the decision-shaped summary.** What improved, what regressed, what is noise (with the spread that makes it noise), and the single next action the evidence supports. Raw result files are cited, not pasted.

## Guardrails

- Preconditions: the run is complete (or harvested as partial and labelled such), and the baseline run's results are on hand wherever a comparison is claimed.
- Forbidden: reporting a single aggregate score as the analysis; concluding a model regression from anomalies that correlate with infrastructure (timeouts, truncation, environment errors) — those are harness results, separated before any conclusion; pasting raw result files into the summary instead of citing them.
- Stop conditions: the failing outputs cannot be read — failure clustering cannot be done from scores alone, and the analysis stops at the per-task and slice tables with that gap named.
- user-escalation: none in the ordinary run — the single next action the evidence supports is proposed; acting on it is the commissioning task's decision.

## Outputs

- Artefacts: the decision-shaped analysis — the per-task table (candidate vs baseline, sorted by delta, worst first), the slice breakdowns, the failure clusters with counts per class checked against the pre-named classes, the harness-vs-model separation, and the summary (what improved, what regressed, what is noise with its spread, the single next action the evidence supports).
- Homes: the eval run's results record; raw result files are cited by path, not pasted.
- Formats: tables and the summary in the record's own form; every number traceable to the run's per-task outputs.
- Verification: the cluster counts and deltas recompute from the cited raw result files — an analysis whose numbers cannot be re-derived from its citations is not finished.
- Failure output: the named un-analysable leg (unreadable outputs, a missing baseline) with the legs that did complete — never a fabricated cluster or a delta against a baseline that was not run.