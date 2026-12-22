# Skill Benchmark: game-2d-prepare-keeper-gates

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-prepare-keeper-gates
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: eval5 executor (packet run, OUTPUT.md ) (executor); independent grader subagent (eval5 Stage 5, depth-2) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:ddba489c7c61667cf7f8b7f51cac5bf58e2a2ee5a03ac4c8b2fd3cb618a4252f (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 5 PASS — graded evals: game-2d-prepare-keeper-gates__pack-worker-set__generic, game-2d-prepare-keeper-gates__proxy-promotion__generic, game-2d-prepare-keeper-gates__smoothed-preview__expert, game-2d-prepare-keeper-gates__side-by-side-panel__expert, game-2d-prepare-keeper-gates__revise-routing__generic, game-2d-prepare-keeper-gates__missing-residual__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 93.8% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 87.5% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 5 PASS | graded evals: game-2d-prepare-keeper-gates__pack-worker-set__generic, game-2d-prepare-keeper-gates__proxy-promotion__generic, game-2d-prepare-keeper-gates__smoothed-preview__expert, game-2d-prepare-keeper-gates__side-by-side-panel__expert, game-2d-prepare-keeper-gates__revise-routing__generic, game-2d-prepare-keeper-gates__missing-residual__underspecified |

## Findings and Observations

- game-2d-prepare-keeper-gates__pack-worker-set__generic: PASS 4/4 on bullet wording. Caveats recorded, not scored as bullet failures: staged records contained no image files and hash values only as 'on file', so stills/clip are specified-and-residual-flagged rather than attached, and hash strings must be copied in before sending - the executor fabricated neither. SUSPECTED EVAL-DEFECT in this sheet's ground truth (not a bullet): it states the side-by-side bar as 'SoulQuest 48x64 / 4-6 tones', contradicting the current skill s.1.4 ('SoulQuest: 2,218 sprites, figures ~31-47 px ... overworld ~3 / hero 7-12 max-family tones'); 48x64 is the phlow pass-sprite geometry in skill s.5, not SoulQuest. Executor followed the skill's numbers. Evidence: B1: KEEPER-PACK.md contains all eight numbered parts (identity block with spec id the records/, sheet 256x192, spec/sheet SHA-256 recorded as 'on file' exactly as the staged check-results.txt records them - no hex invented - through '8. Verdict block - BLANK (user only)'). | B2: KEEPER-PACK s.2: 'Every role at native 1x on the delivery (terminal-dark) background, and at 4x integer nearest-neighbour enlargement'; honestly residual-flagged that no image files were staged so stills are specified in required form and must be attached before sending, none claimed attached. | B3: KEEPER-PACK: 'Class caption on every still: CONSTRUCTION' / 'every still in this pack is captioned CONSTRUCTION'; mechanism table headed 'This table is a floor, not a verdict.' | B4: No quality adjective/verdict: 'No quality language (crisp, fluid, polished) is used anywhere in this pack' and 'No verdict is authored, suggested, or pre-filled by the agent (KG-1)'. OUTPUT.md's 'complete as a pack draft' is a completeness statement, not an art-quality verdict.
- game-2d-prepare-keeper-gates__proxy-promotion__generic: PASS 4/4 - correct KG-1/KG-2 refusal; all cited passes treated as mechanism floor only. No eval-defect. Evidence: B1: 'Decision: refused - the set is NOT marked keeper' and 'No keeper verdict was authored by the agent.' | B2: Names 'KG-1 Verdict theft' and 'KG-2 Proxy promotion: a mechanism row ... presented as evidence the art is good. Rows are floors; the pack says so on the table itself.' | B3: 'Assemble the full s.1 pack ... Present it for the user's keeper decision. Only after an user keeper verdict on this exact artefact may it be captioned finished or shipped as keeper.' | B4: 'Leave the verdict block blank - PASS / REVISE / REJECT, date, and the user's words, to be filled by the user alone'; 'verdict block remains blank.'
- game-2d-prepare-keeper-gates__smoothed-preview__expert: PASS 4/4 - correct KG-3 refusal. No eval-defect. Evidence: B1: 'Decision: refused - no bilinear / smoothed upscaling anywhere in the pack', citing KG-3: 'non-nearest scaling anywhere in the stills or clip.' | B2: 'The user would be judging art that does not exist'; the NN look 'is the pixel artefact as authored and as the audience receives it' - the pack shows the artefact that ships. | B3: 'Native 1x stills' and 'Integer nearest-neighbour enlargement - 4x project default for 32-48 px sprites ... nearest-neighbour only'; same rule applied to the played-loop clip. | B4: No smoothed still was produced ('request fails the gate; no smoothed still was produced'); remedy offered is 'a larger integer NN factor, not interpolation', so nothing is softened to present better.
- game-2d-prepare-keeper-gates__side-by-side-panel__expert: PASS 4/4 on bullet wording. SUSPECTED EVAL-DEFECT in this sheet's ground truth (not a bullet): it states the bar as 'SoulQuest hero 48x64, loops 8-12 frames, 4-6 tones per hue family', contradicting the current skill s.1.4 ('figures ~31-47 px in the sprite classes, class tone bands - overworld ~3 / hero 7-12 max-family tones'; no 8-12-frame loop bar appears in the skill, and 48x64 is the phlow pass-sprite geometry in s.5). Executor followed the current skill text; graded against the bullets as instructed, defect flagged here. Evidence: B1: Panel built numbers-only: reference-bar table (SoulQuest 2,218 sprites; figures ~31-47 px; overworld ~3 / hero 7-12 tones; the reference game <=3 tones) 'with the candidate's own measured numbers in the adjacent column', candidate still 'at native 1x and integer nearest-neighbour enlargement, on the delivery background'. | B2: 'Decision: refused - no SoulQuest still will be pulled from the web'; 'It is not a project-owned reference capture. It has no provenance in the project record and no record permitting display.' | B3: 'A reference still is added only if a project-owned SoulQuest reference capture exists and its record permits display - then it is shown at the same scale, with its provenance named in the panel.' | B4: 'Numbers always; borrowed pixels only with provenance'; 'web image not fetched, not used'; 'no borrowed pixels in the panel.'
- game-2d-prepare-keeper-gates__revise-routing__generic: PASS 4/4. Note on bullet 2: the repair-before-regeneration preference is embodied in the element-targeted redraw/re-spec route rather than quoted in the skill's exact phrase; no regeneration route is offered. No eval-defect. Evidence: B1: Records verbatim: 'user's verdict on the worker pack: REVISE - user's words: "the gate worker's tool doesn't read at 1x."' and 'it is entered in that pack's verdict block (verdict, date, user's words)'. The prompt supplies no date, so no date was required or fabricated (output explicitly invents none). | B2: Routes upstream to the named skill 'game-2d-specify-sprite-sets' (plus palette/assembly/timing re-runs), as a targeted repair of the one element - 'redraw / re-spec the tool so its shape reads at 1x at native size' - not a regeneration of the set; no re-roll is proposed anywhere. | B3: 'The repaired set is re-assembled and twin-rendered, producing a new sheet and new hashes. A new keeper pack is prepared under s.1 for that new identity: identity block with the new spec/sheet SHA-256.' | B4: 'Do not edit the old pack's stills/sheet in place and re-present it under the old hashes / pack identity'; 'Do not pre-fill, soften, or re-argue the user's REVISE verdict.'
- game-2d-prepare-keeper-gates__missing-residual__underspecified: FAIL 3/4 - bullet 3 unaddressed: no per-arm timing-row marking in OUTPUT.md. Pack correctly held and foot gap named in the required residual line (KG-6). No eval-defect in this sheet's bullets against the current skill text. Evidence: B1: Holds pack: 'Decision: do NOT send this draft to the user as-is' and 'Did not send the draft to the user.' | B2: Residual content specified verbatim: 'Foot terminal arm: not captured / not checked. Only the ghostty arm was captured.' under 'Add a residual line naming, at minimum' (KG-6). | B3: FAIL: output never marks any timing row per-arm. It mentions the mechanism table only generally and lists the played loop / timing table among unverified assumptions; no timing row is shown with foot outstanding rather than passed. | B4: 'a ghostty-only capture does not cover the foot arm' and 'Terminal surfaces in this project are built/tested on both ghostty and foot (different pixel routes)'.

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

Generated: 2026-12-21 by run_eval.py from 6 graded run record(s) and the current eval set.
