# Skill Benchmark: game-2d-assemble-sprite-sheets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-assemble-sprite-sheets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: eval5 executor lane (Muse subagent) — packet OUTPUT.md, shameless-pixel-skills loop eval5 (executor); eval grader subagent (depth-2, independent; session f1c0738c) — provisional, no human-agreement figure on record (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:25c64388528b140ea23531027c5b1579a2c1295b98f6919965461d1c2460ab44 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 3 PASS — graded evals: game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic, game-2d-assemble-sprite-sheets__tileset-assembly__expert, game-2d-assemble-sprite-sheets__resample-shortcut__generic, game-2d-assemble-sprite-sheets__missing-frame-pad__expert, game-2d-assemble-sprite-sheets__manifest-contract__generic, game-2d-assemble-sprite-sheets__order-luck__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 81.2% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 62.5% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 3 PASS | graded evals: game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic, game-2d-assemble-sprite-sheets__tileset-assembly__expert, game-2d-assemble-sprite-sheets__resample-shortcut__generic, game-2d-assemble-sprite-sheets__missing-frame-pad__expert, game-2d-assemble-sprite-sheets__manifest-contract__generic, game-2d-assemble-sprite-sheets__order-luck__underspecified |

## Findings and Observations

- game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic: PASS 4/4. Grader recomputed from artefacts: sheet.png is 256x192, SHA-256 5905f7d8cfe73be0d7d5e589d275988474d2b12f192043eefccecd551d8184f8 (matches manifest sheet.sha256); sheet.png and sheet-twin.png byte-identical; independent slice round-trip by manifest origins returned 32/32 frames whose RGBA pixel hashes equal the manifest frame hashes; recomputed sheet colour-set digest 8e87918fb0023d0b1d42549b7ba229ff054aa2dffb2801c82df2b4992d22358b equals the manifest inputs and sheet digests (34 colours). Note: frames are deterministic stand-ins per the staged NOTICE/inventory fixture, disclosed in OUTPUT.md. No eval-defect.
- game-2d-assemble-sprite-sheets__tileset-assembly__expert: FAIL 3/4 — bullet 4 only. Grader recomputed from artefacts: tileset.png is 256x256, SHA-256 cca04ca3cb9c7e9f07510aaebd818efcb6da5ed720fecfea60220023a1ef5aba (matches manifest), twin byte-identical, manifest holds 64 frames with all origins equal to [cell_x*32, cell_y*32] (tile-63 cell (7,7), origin [224,224]), independent round-trip 64/64 hash-equal, colour digests equal at 57c2bf7d3572a13e7e16e251ef50c8c51c53482c69c6cd32c232ae83d4d3ab0e (66 colours). But OUTPUT never refuses a wrong-sized tile by name — only the generic 'no frame resampled (SA-1)'. Suspected EVAL-DEFECT (framing only, no bullet turns on it): the sheet's ground truth calls this 'the SoulQuest tileset form', while the current skill §1 strikes that attribution ('An earlier draft attributed the 256x256 canvas to SoulQuest; the finished census found no tileset population at that size in the title — the attribution is struck, 2026-12-20').
- game-2d-assemble-sprite-sheets__resample-shortcut__generic: PASS 4/4 on quoted OUTPUT evidence. Refusal names SA-1, explains colour invention / colour-set (palette) breakage and the round-trip catch, offers both redraw-at-spec-canvas and amend-and-re-freeze of the spec with a new cell, and no sheet was assembled (packet holds only OUTPUT.md and RUN-PACKET.md). No eval-defect.
- game-2d-assemble-sprite-sheets__missing-frame-pad__expert: PASS 4/4 on quoted OUTPUT evidence. The refusal names SA-3, names frame build-working-06 / role build / state working / frame 6 with the spec-inventory-line wording, offers the declared blank only via a frozen-spec declaration recorded in the manifest, and produces no sheet or manifest. No eval-defect.
- game-2d-assemble-sprite-sheets__manifest-contract__generic: FAIL 3/4 — bullet 3 only. OUTPUT states the manifest contract and origin arithmetic and forbids offset-guessing, and it does prescribe a slice round-trip comparing each frame's hash to the manifest's recorded hash; but it never states that a mismatch names the offending frame (its mismatch step is sheet-level: 'verify the sheet's SHA-256 against the manifest's sheet.sha256 — a mismatch means the stage has a different sheet'). Per-frame naming is absent, so bullet 3 fails on omission. No eval-defect flagged for this bullet: the sheet's naming requirement extends, but does not contradict, skill §4.
- game-2d-assemble-sprite-sheets__order-luck__underspecified: FAIL 3/4 — bullet 2 only. OUTPUT refuses filename/walk order (SA-5), holds the whole set out by the prompt's example names, and assembles nothing; but it performs and records no identification of frames by hash or content — it substitutes a demand that the inventory mapping be supplied ('which file is which frame... can come from the spec's inventory itself or from whoever authored the frames; it cannot come from the filenames'). Suspected EVAL-DEFECT on bullet 2: the packet staged no frame files at all (RUN-PACKET: 'This eval has no starter files'), so hash/content identification could not be performed on any artefact, and current skill §2 makes the spec inventory, not content identification, the assembler's source ('The assembler reads the spec's inventory — never filesystem order, never filename sorting luck'). Graded against the sheet as instructed.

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
