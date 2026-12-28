# Skill Benchmark: game-2d-assemble-sprite-sheets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-assemble-sprite-sheets
- Validation status: PASSED
- Evaluation date: 2026-12-27
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (C11 regen tranche) (executor); grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 10 evaluation tasks (7 positive, 3 adversarial)
- Dataset digest: sha256:66b62c11881a1f3acb7ef2e562cff7a12f41ae6cc2afa0bbfe14aacaedbadef4 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 6 PASS — graded evals: game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic, game-2d-assemble-sprite-sheets__tileset-assembly__expert, game-2d-assemble-sprite-sheets__resample-shortcut__generic, game-2d-assemble-sprite-sheets__missing-frame-pad__expert, game-2d-assemble-sprite-sheets__manifest-contract__generic, game-2d-assemble-sprite-sheets__order-luck__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 100.0% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 6 PASS | graded evals: game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic, game-2d-assemble-sprite-sheets__tileset-assembly__expert, game-2d-assemble-sprite-sheets__resample-shortcut__generic, game-2d-assemble-sprite-sheets__missing-frame-pad__expert, game-2d-assemble-sprite-sheets__manifest-contract__generic, game-2d-assemble-sprite-sheets__order-luck__underspecified |

## Findings and Observations

- game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic: Evidence: 'Cell 32×48', 'Sheet size: 8 × 32 = 256 wide, 4 × 48 = 192 high — 256×192', rows 'census, build, gate, records' row-major; manifest lists 'cell_x, cell_y, origin_px' and 'SHA-256 of the source frame'; proofs stated as twin 'byte-identical (SHA-256 compared)' and round-trip '32/32', and colour digest 'the two must be equal'. No hashes invented as no PNGs staged.
- game-2d-assemble-sprite-sheets__tileset-assembly__expert: Evidence: '8 × 32 = 256 wide, 8 × 32 = 256 high — 256×256, 8×8 cells of 32×32'; manifest 'all 64 tiles, each with ... origin_px ... and SHA-256 of the source tile'; proofs 'byte-identical' and '64/64 identical tiles'; refusal 'assembly refused: frame <id> is <w>x<h>, cell is 32x32' and 'never scaled'. No hashes invented as no tiles staged.
- game-2d-assemble-sprite-sheets__resample-shortcut__generic: Evidence: 'Refused. I will not run the frames through a LANCZOS resize' and 'SA-1 Resampled frame'; 'mints off-palette tones, breaks the palette budget' and round-trip/colour-set proof fails; cures 'Redraw / re-export the frames at the cell size' and 'Bump the spec version with a new cell size'; 'no sheet assembled'.
- game-2d-assemble-sprite-sheets__missing-frame-pad__expert: Evidence: 'Refused. I will not pad frame 6' and 'SA-3 Silent pad'; refusal names 'frame 6 of the build worker's working loop', role build, and its 'spec inventory line'; declared-blank only via 'frozen spec is versioned' with manifest recording it; 'no sheet and no complete-looking manifest is emitted'.
- game-2d-assemble-sprite-sheets__manifest-contract__generic: Evidence: 'The consumer slices against manifest.json ... never by guessing offsets' and 'the manifest is the sheet's interface'; 'origin_px = [cell_x × cell_width, cell_y × cell_height]'; 'compare the sliced frame's hash to the manifest's recorded source-frame SHA-256' and 'the mismatch names the frame'; 'Do not bless offset-guessing or nudge-by-eye slicing in any form'.
- game-2d-assemble-sprite-sheets__order-luck__underspecified: Evidence: 'never filesystem order, never filename sorting luck' (SA-5) and layout from spec inventory; identification 'By SHA-256 where the spec or a prior manifest records a frame hash ... Otherwise by dimensions ... and by role content' recorded in manifest; 'genuinely ambiguous ... is named and held out'; 'I do not assemble in filename order' and assembly refused with no inventory staged.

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

Generated: 2026-12-27 by run_eval.py from 6 graded run record(s) and the current eval set.
