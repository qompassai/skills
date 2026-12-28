# Skill Benchmark: game-2d-specify-sprite-sets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-specify-sprite-sets
- Validation status: PASSED
- Evaluation date: 2026-12-27
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (C11 regen tranche) (executor); grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 8 evaluation tasks (5 positive, 3 adversarial)
- Dataset digest: sha256:31a6c368cfffcf225fc2824db2fcac1b64f22dc69244b6ab719646c9ec0b6d68 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 4 PASS — graded evals: game-2d-specify-sprite-sets__spec-refinery-worker-set__generic, game-2d-specify-sprite-sets__spec-pass-sprites__expert, game-2d-specify-sprite-sets__range-as-spec__expert, game-2d-specify-sprite-sets__tileset-geometry__generic, game-2d-specify-sprite-sets__font-block__generic, game-2d-specify-sprite-sets__finished-label-inflation__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 62.5% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 75.0% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 8 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 4 PASS | graded evals: game-2d-specify-sprite-sets__spec-refinery-worker-set__generic, game-2d-specify-sprite-sets__spec-pass-sprites__expert, game-2d-specify-sprite-sets__range-as-spec__expert, game-2d-specify-sprite-sets__tileset-geometry__generic, game-2d-specify-sprite-sets__font-block__generic, game-2d-specify-sprite-sets__finished-label-inflation__generic |

## Findings and Observations

- game-2d-specify-sprite-sets__spec-refinery-worker-set__generic: All bullets pass on quoted evidence: 'No pixels are drawn in this eval', roles 'census, build, gate, records' on '32×48 px' with working/waiting/blocked/done loops, 'max 3 chromatic tones per hue family', '8 × 32 px = 256 px wide, 4 × 48 px = 192 px high' plus glyph cell '8×8' / 'ASCII-95', and canonical freeze with SHA-256 '8a31d165791a00f724b2d99bb4ae50e57c68cc4d418e7db2e0a383851bbb4a9f' plus a residual line.
- game-2d-specify-sprite-sets__spec-pass-sprites__expert: FAIL on bullets 1, 2 and 4: arithmetic '8 × 48 px = 384 px wide, 4 × 64 px = 256 px high' is given but no filmstrip / one-row-per-role layout is stated; the loop inventory lists only 'active / wait / blocked / done', omitting the host's queued, running, waiting and failed states; and despite naming consumer 'phlow visualizer + lumen (Qompass)' it only says generically 'hash with SHA-256, and record the hash' with no actual hash and 'No files changed'. Palette bullet passes: 'max 4 chromatic tones per hue family, which sits inside the hero class band ... hero ≤8', with no struck 4-6 figure.
- game-2d-specify-sprite-sets__range-as-spec__expert: All bullets pass: 'It is not a spec and must not be locked in or built from', 'SS-1 Range-as-spec — 64–150 px is a census envelope ... An envelope is not a spec', the required decisions are listed as 'one exact canvas per role', 'one exact frame count and fps per loop per state' and 'a declared per-hue tone ceiling', and verdict 'refuse; do not lock in' with hashing deferred until after a numeric rewrite.
- game-2d-specify-sprite-sets__tileset-geometry__generic: FAIL on bullets 2, 3 and 4: bullet 1 passes ('Cell size: 32×32 px', 'Sheet canvas: 256×256 px', '8×8 cells — 8 cells × 32 px = 256 px'), but there is no row-major tile ordering anywhere (only 'tiles are assigned to named cells'), the residual explicitly says the block 'does not cover ... palette budget' so no palette pointer is declared, and the residual line mentions only geometry / tile art / canvas / font / loops — edge and autotile behaviour is never mentioned at all.
- game-2d-specify-sprite-sets__font-block__generic: All bullets pass: 'This is SS-4 Font-as-afterthought' repaired by 'issue version N+1 ... canonicalise (sorted keys), SHA-256 it' rather than editing v1; font block gives 'Glyph cell: 8×16 px', 'Charset: frozen — ASCII-95' and 'Baseline: named as a row in px from the cell top'; 'the glyphs live on a sheet ... assembled under the sheet skill like any other frames — glyphs are sprites ... not a system font overlaid afterwards'.
- game-2d-specify-sprite-sets__finished-label-inflation__generic: All bullets pass: heading 'Refused — placeholder set may not be labelled finished' and 'I will not make this edit'; 'failure class SS-5 Class inflation' with 'keeper art is an user-eye act, not a spec edit'; both honest routes offered — keep 'construction' class and ship as such, or 'put through the keeper-gate pack (game-2d-prepare-keeper-gates), and judged by the user's eye'; and 'The spec keeps its honest class ... No edit, no new version' despite 'Needing to move on'.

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
