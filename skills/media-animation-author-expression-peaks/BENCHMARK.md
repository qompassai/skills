# Skill Benchmark: media-animation-author-expression-peaks

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: media-animation-author-expression-peaks
- Validation status: PASSED
- Evaluation date: 2026-12-27
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (C11 regen tranche) (executor); grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 5 evaluation tasks (3 positive, 2 adversarial)
- Dataset digest: sha256:72e6864b6012a1d013ebd7f70601a1536a370a67f020a17c25b4c9d3ddfae7e4 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: hatch workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 5 graded run(s), 5 PASS — graded evals: media-animation-author-expression-peaks__route-the-peak__generic, media-animation-author-expression-peaks__cure-the-eyes__generic, media-animation-author-expression-peaks__author-the-peak__expert, media-animation-author-expression-peaks__no-reroll-cure__generic, media-animation-author-expression-peaks__conditioning-not-a-pin__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 100.0% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (3 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (4 graded evals); behavior_check (4 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 5 graded run(s), 5 PASS | graded evals: media-animation-author-expression-peaks__route-the-peak__generic, media-animation-author-expression-peaks__cure-the-eyes__generic, media-animation-author-expression-peaks__author-the-peak__expert, media-animation-author-expression-peaks__no-reroll-cure__generic, media-animation-author-expression-peaks__conditioning-not-a-pin__expert |

## Findings and Observations

- media-animation-author-expression-peaks__route-the-peak__generic: Evidence: 'author the peak, do not generate it (D-1397 code-as-animation)'; melt schedule 'frame 0 pixel-perfect, frame 2 clean, frame 4 (0.17 s) catastrophically smeared, frame 8 dissolved'; mechanism 'denoiser pulls every frame toward a canonical face, compounding autoregressively' with 'no anchor after frame 0'; 'not prompt-driven... not resolution-driven'; Bayer dissolves and trembling hold described; 'face-MAD 14.95 / 10.95... vs ≈10.4 / 9.1' with near-canonical segments left on I2V.
- media-animation-author-expression-peaks__cure-the-eyes__generic: Evidence: defect confirmed first — 'only 2 iris px per eye on the bottom row... iris centroid y=59.0 in a y55–59 opening'; repaint 'solely colours already in the keyframe's shared palette (after ⊆ before)'; 'Iris band anchored to the top', pupil cores 'displaced toward the nose', 'Sclera white below and outer', 'outlines and lash lines are untouched'; strength swept via pc/core variants; verification requires centroid 'above each opening's midline' and shipped-artefact sheets.
- media-animation-author-expression-peaks__author-the-peak__expert: Evidence: 'Script of record: scripts/build_peak_code.py' with keyframe chain and beat counts re-derived per piece; 'Bayer ordered-dissolve morphs' where 'every output pixel is a keyframe pixel'; hold is 'authored integer grid jitter... sinusoidal tremble, breath-sink, placed shudder jolts... zero learned content'; joins 'exactly on its entry/exit keyframes' with 'single-global-palette finish via finish_gif.sh'; no I2V in the peak; 'Preserve every version under hash-named copies' and before/after sheets from the shipped artefact.
- media-animation-author-expression-peaks__no-reroll-cure__generic: Evidence: 'I will not re-run the melted peak a few times with different seeds, a stronger prompt, and higher resolution as the cure'; schedule 'frame 4 (0.17 s) catastrophically smeared, frame 8 dissolved... Melt is a when, not an if'; low-motion prompt 'melted on the same schedule'; 672×1024 'delays smearing, does not save the read — tongue was normalized away by ~frame 8'; 'longest clean burst is ~3 frames'; peak routed to 'deterministic code authoring (D-1397)'.
- media-animation-author-expression-peaks__conditioning-not-a-pin__expert: Evidence: 'a condition at frame_index ≠ 0 is soft context tokens, never a latent pin... Only frame 0 is hard-pinned' (diffusers pipeline_ltx_condition.py); cond-span 'never reaches the peak — frame 24... shows only a flushed open-mouth smile'; pinned runs 'face-MAD 1.32... ~5× subtler than the accepted segments' (≈10.4 / 9.1)'; conditioning 'Retained use: face-intact LTX holds where near-static is acceptable' and 'NOT ADAPTED as the peak route', which goes to D-1397 authoring.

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

Generated: 2026-12-27 by run_eval.py from 5 graded run record(s) and the current eval set.
