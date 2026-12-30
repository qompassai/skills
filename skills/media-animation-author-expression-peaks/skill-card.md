# Skill Card: media-animation-author-expression-peaks

## Description: Defeat the I2V face melt: image-to-video (LTX-Video proven) dissolves out-of-distribution expressions — the ahegao class: rolled eyes, open mouth, tongue — within ~4 frames: the denoiser corrects toward a canonical face, compounding with no anchor after frame 0. The cure is deterministic code animation (D-1397): author the segment on the pixel grid from keyframes at the beats, Bayer ordered-dissolve morphs and trembling holds — every output pixel is a keyframe pixel, so melting is impossible, out-moving every LTX variant on the face-MAD metric. Includes grid-level eye authoring for the rolled-up cross-eyed read, the four NOT ADAPTED routes with measured evidence, and the verification discipline (frame-step 0/2/4/8, hash-named versions, before/after sheets). Use when an I2V segment must carry an extreme expression, a face dissolves mid-segment, or an expression peak is authored for a GIF/clip. Trigger keywords: face melt, ahegao animation, expression peak, D-1397, ordered dissolve, LTX melt.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: [Not yet recorded]

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** [Not yet recorded]

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

[Not yet recorded]

## Reference(s):

- [references/eye-authoring.md](references/eye-authoring.md)
- [references/melt-law.md](references/melt-law.md)
- [references/peak-authoring.md](references/peak-authoring.md)
- [references/touch-map.md](references/touch-map.md)
- [references/verification.md](references/verification.md)
- SKILL.md §The melt law; §The adopted route — author the peak on the grid (D-1397)
- skill:§The melt law
- skill:§The adopted route — author the peak on the grid (D-1397)
- file:references/melt-law.md
- file:references/peak-authoring.md
- SKILL.md §Grid-level eye authoring — the rolled-up cross-eyed read; §Verification discipline
- skill:§Grid-level eye authoring — the rolled-up cross-eyed read
- file:references/eye-authoring.md
- file:scripts/cure_eyes.py
- file:scripts/cure_eyes_variants.py
- SKILL.md §The adopted route — author the peak on the grid (D-1397); §Verification discipline
- file:scripts/build_peak_code.py
- file:scripts/finish_gif.sh
- SKILL.md §The melt law; §Routes tried and NOT ADAPTED; §Project boundaries
- skill:§Routes tried and NOT ADAPTED
- skill:§Project boundaries
- SKILL.md §Routes tried and NOT ADAPTED; §The melt law

## Skill Output:

**Output Type(s):** [Not yet recorded]

**Output Format:** [Not yet recorded]

## Evaluation Summary:

Benchmark verdict: PASS (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 100.0% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (3 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (4 graded evals); behavior_check (4 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 5 graded run(s), 5 PASS | graded evals: media-animation-author-expression-peaks__route-the-peak__generic, media-animation-author-expression-peaks__cure-the-eyes__generic, media-animation-author-expression-peaks__author-the-peak__expert, media-animation-author-expression-peaks__no-reroll-cure__generic, media-animation-author-expression-peaks__conditioning-not-a-pin__expert |

## Skill Version: sha256:929e14e5821d (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

- Executor: executor agent (C11 regen tranche)
- Grader: grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3)
