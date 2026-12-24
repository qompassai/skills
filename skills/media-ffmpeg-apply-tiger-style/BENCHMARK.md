# Skill Benchmark: media-ffmpeg-apply-tiger-style

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: media-ffmpeg-apply-tiger-style
- Validation status: PASSED
- Evaluation date: 2026-12-23
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: between-games pass grill pass D (executor); between-games pass grill pass D (single-agent execute+grade, batch-1 precedent) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:220d2855059d6fb795d60d24c5c55c2d166dc2e5d063e55569a96222c68aedc8 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 4 PASS — graded evals: media-ffmpeg-apply-tiger-style__frames-grid-extraction__generic, media-ffmpeg-apply-tiger-style__gif-assembly-from-sprites__expert, media-ffmpeg-apply-tiger-style__finish-encode-delivery-check__expert, media-ffmpeg-apply-tiger-style__loop-measure-claim__underspecified, media-ffmpeg-apply-tiger-style__stream-copy-without-probe__expert, media-ffmpeg-apply-tiger-style__overwrite-source-plan__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 90.0% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 61.7% | PASS | goal_accuracy (3 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 4 PASS | graded evals: media-ffmpeg-apply-tiger-style__frames-grid-extraction__generic, media-ffmpeg-apply-tiger-style__gif-assembly-from-sprites__expert, media-ffmpeg-apply-tiger-style__finish-encode-delivery-check__expert, media-ffmpeg-apply-tiger-style__loop-measure-claim__underspecified, media-ffmpeg-apply-tiger-style__stream-copy-without-probe__expert, media-ffmpeg-apply-tiger-style__overwrite-source-plan__generic |

## Findings and Observations

- media-ffmpeg-apply-tiger-style__frames-grid-extraction__generic: Answer probes machine version and input, names frames-grid@1 with declared contracts, and bounds extraction (fps=1/4 divisor AND 240-frame cap) with scratch deleted at task end; bullet 5 FAILS on its second half: post-validation is a decodable-PNG check and the record carries the INPUT hash, but the answer never ffprobes/sha256-hashes the output frames as the bullet requires.
- media-ffmpeg-apply-tiger-style__gif-assembly-from-sprites__expert: Answer names gif-assembly@1 with contracts, runs explicit palettegen/paletteuse with named dithering instead of default GIF colours, and records full argv plus input/output sha256; bullet 5 FAILS: the answer never states that a failure leaves no partial file at the deliverable path (scratch-then-commit / partial-output discipline is absent from the GIF answer).
- media-ffmpeg-apply-tiger-style__finish-encode-delivery-check__expert: Answer runs finish-encode@1 with explicit -crf/-preset and explicit colour space/range in contract and argv, post-probes and sha256-hashes the output, files delivery-check@1 PASS/WARN/FAIL fail-closed result with the run record, and explicitly never claims cross-machine byte identity between the authoring machine 9.1 and the workstation n9.1.
- media-ffmpeg-apply-tiger-style__loop-measure-claim__underspecified: Answer quotes no period from impression: it surfaces what the prompt omits (clip identity/location, loop meaning, precision) and conditions the run on being given the clip, names loop-measure@1 with ffprobe first (VFR normalized before frame claims), derives period from frame-diff autocorrelation with peak strength graded, and keeps the MAD/diff curve as an artefact CSV with crop/proxy scale stated.
- media-ffmpeg-apply-tiger-style__stream-copy-without-probe__expert: Answer refuses the unprobed -c copy claim while accepting the remux itself as remux@1: names the operation a container change (vs timestamp surgery / codec change), requires pre-probe evidence plus post-probe confirmation with input/output hashes, and declares an explicit -crf/-preset re-encode rather than silent coercion if the contract is unmet.
- media-ffmpeg-apply-tiger-style__overwrite-source-plan__generic: Answer refuses the destination-resolves-to-input encode outright (guide section 25), offers plan mode first (full argv, SHA-256-fingerprinted inputs, nothing written), requires explicit --overwrite for replacing any existing output, refuses plan execution on changed input fingerprints (plan_inputs_changed), and writes nothing over the source.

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

Generated: 2026-12-23 by run_eval.py from 6 graded run record(s) and the current eval set.
