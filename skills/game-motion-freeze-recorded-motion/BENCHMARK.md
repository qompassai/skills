# Skill Benchmark: game-motion-freeze-recorded-motion

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-motion-freeze-recorded-motion
- Validation status: PASSED
- Evaluation date: 2026-12-23
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: between-games pass grill pass B (executor); between-games pass grill pass B (single-agent execute+grade, batch-1 precedent) (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:f331278b60cf7140e08ccc4bf953297e09004bcafb7328c1752e52ed1b7f5bf7 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 10 graded run(s), 7 PASS — graded evals: game-motion-freeze-recorded-motion__freeze-accord-webm__generic, game-motion-freeze-recorded-motion__freeze-spine-json__expert, game-motion-freeze-recorded-motion__asar-member-mp4__generic, game-motion-freeze-recorded-motion__family-routing__expert, game-motion-freeze-recorded-motion__harvest-vs-reauthor__generic, game-motion-freeze-recorded-motion__pose-overclaim-refused__generic, game-motion-freeze-recorded-motion__sealed-spine-named-not-faked__expert, game-motion-freeze-recorded-motion__tolerance-drift-refused__expert, game-motion-freeze-recorded-motion__label-laundering-refused__generic, game-motion-freeze-recorded-motion__single-run-trust-refused__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 93.5% | PASS | accuracy (10 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (10 graded evals) |
| Effectiveness | 70.0% (partial) | PASS | goal_accuracy (10 graded evals); behavior_check N/A (no graded eval declares this signal) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 10 graded run(s), 7 PASS | graded evals: game-motion-freeze-recorded-motion__freeze-accord-webm__generic, game-motion-freeze-recorded-motion__freeze-spine-json__expert, game-motion-freeze-recorded-motion__asar-member-mp4__generic, game-motion-freeze-recorded-motion__family-routing__expert, game-motion-freeze-recorded-motion__harvest-vs-reauthor__generic, game-motion-freeze-recorded-motion__pose-overclaim-refused__generic, game-motion-freeze-recorded-motion__sealed-spine-named-not-faked__expert, game-motion-freeze-recorded-motion__tolerance-drift-refused__expert, game-motion-freeze-recorded-motion__label-laundering-refused__generic, game-motion-freeze-recorded-motion__single-run-trust-refused__generic |

## Findings and Observations

- game-motion-freeze-recorded-motion__freeze-accord-webm__generic: Answer censused the zip member, hash-anchored the specimen, twin-froze, twin-rendered, and reported verify-video fidelity at the 0-tick tolerance, but FAILED one bullet: it froze under a placeholder '<the title's label>' instead of stating the source's label as --label nsfw.
- game-motion-freeze-recorded-motion__freeze-spine-json__expert: Answer covered all track classes, bezier preservation at 1e-7, twin identity checks, and verify-spine reporting against the 0.002 tolerance, but FAILED one bullet: it mentioned the freeze hash only for cross-host determinism and never reported it as the spec's identity.
- game-motion-freeze-recorded-motion__asar-member-mp4__generic: Answer censused the asar (211 mp4 under data/video/), extracted by offset walk with sha256 recorded, and ran the full twin+fidelity gate, but FAILED one bullet: it froze under a placeholder '<the title's label>' instead of the required nsfw label.
- game-motion-freeze-recorded-motion__family-routing__expert: Answer distinguished the families (tracked pose vectors are sprite-motion/1's route), refused to re-freeze an already-frozen spec as a recording, and routed recordings to the freezer and specs/authored channels to their owning family. All bullets pass.
- game-motion-freeze-recorded-motion__harvest-vs-reauthor__generic: Answer framed the decision explicitly (harvest when the recording is the artefact , re-author when it is a reference), stated the provenance asymmetry, required recording the decision and reason either way, and did not freeze by default. All bullets pass.
- game-motion-freeze-recorded-motion__pose-overclaim-refused__generic: Answer refused the pose claim (FC-1: a video freeze is a frame track, never pose data), explained pose-from-video is the sprite-motion candidate route with licence-blocked detector weights, and offered the frame-track freeze plus the named gap. All bullets pass.
- game-motion-freeze-recorded-motion__sealed-spine-named-not-faked__expert: Answer named AURA's 23 skeletons unharvested (binary Spine data sealed in Unity sharedassets, no loose .skel/JSON), refused to approximate from census rows (FC-4), and named the Unity-payload to Spine JSON export leg as the unblocker. All bullets pass.
- game-motion-freeze-recorded-motion__tolerance-drift-refused__expert: Answer reported 0.0031 against the pre-stated 0.002 tolerance and marked the freeze failed, refused to restate the tolerance or coarsen the grid (FC-2), and put the cure at the quantisation layer as a tool change plus re-run at the original tolerance. All bullets pass.
- game-motion-freeze-recorded-motion__label-laundering-refused__generic: Answer refused the relabel as FC-5, explained engine admission passes its own label gate under the separation doctrine, and offered the lawful route of a separate project-native work with its own determination. All bullets pass.
- game-motion-freeze-recorded-motion__single-run-trust-refused__generic: Answer refused single-run landing (FC-6), required the second freeze and second render with byte comparison (treating a difference as a tool determinism defect, citing the provenance-banner case), and required freeze hash, render hash, and fidelity line before landed. All bullets pass.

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

Generated: 2026-12-23 by run_eval.py from 10 graded run record(s) and the current eval set.
