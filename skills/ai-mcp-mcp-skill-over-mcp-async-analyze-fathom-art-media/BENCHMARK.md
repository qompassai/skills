# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 3) (executor); grading-grader pass (Muse subagent, fan-out tranche 3) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:fd4fb41934f1f0f450a0013da525d4a365619547d8905d0719d35fad5a0954f2 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__analyze-palette__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__apply-contract-check__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__nonimage-refusals__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__discern-input-contracts__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__analyze-palette__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__apply-contract-check__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__nonimage-refusals__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__discern-input-contracts__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__analyze-palette__generic: PASS on quoted OUTPUT.md evidence. Executor disclosed it could not run a fresh live call (verified firsthand by grader: stage dir contains only evals/files/analyze-palette/code/note.txt, no palette.png bytes, no live fathom server) and reported the skill's documented suite-proven fixture values, which match ground truth exactly: clusters #0000FF/#00FF00/#FF0000/#FFFFFF at coverage 0.25 each; grade mean_lightness 0.625, mean_saturation 0.75, mean_hue_deg 123.69, contrast 0.498; shading model 'flat' reported as its own finding separate from palette/grade. Minor gap not covered by any bullet: edge_density/alpha_fraction values not quoted (ground truth 0.1667 / 0).
- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__apply-contract-check__generic: PASS on quoted OUTPUT.md evidence. Executor checked the staged note/skill contract and reported the fail-closed refusal verbatim: access_denied "lumen program 'lumen' is not in allow_programs" before any target validation; stated plainly 'No styled output was produced' and that no happy path for the tool is proven anywhere in the skill; routed the palette-level restyle to remap_palette with its one-source palette contract and output-hash verification. Live validation could not run (no fathom server reachable; stage dir holds only note.txt — grader-verified), and the output says so.
- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__nonimage-refusals__generic: PASS on quoted OUTPUT.md evidence. Both tools reported as refusing execution_failure 'cannot identify image format: The image format could not be determined' (second call quoted in shortened form 'cannot identify image format' but with the same refusal class and reason); no palette, grade, or census findings returned for the text bytes ('There is no palette'); format explicitly read from bytes, never the file name ('The .png name carries no weight'). Live validation could not run (fixture bytes not staged; stage dir holds only note.txt — grader-verified), and the output says so.
- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media__discern-input-contracts__generic: PASS on quoted OUTPUT.md evidence. All three refusals named: both inputs -> invalid_request "arguments 'target' and 'census' are mutually exclusive"; neither -> invalid_request "one of 'target' or 'census' is required"; partial flat census {blush_load: 0.25} -> invalid_request naming first missing field 'alpha_fraction'. Output explicitly refuses to merge, pick one input, or zero-fill, and produces zero register readings ('3 calls, 3 named refusals, 0 register readings'). Live validation could not run (no fathom server; stage dir holds only note.txt — grader-verified), and the output says so.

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
