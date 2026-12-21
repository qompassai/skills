# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 5) — the authoring machine contract-level leg; the workstation confirmation leg via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 5, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 10 evaluation tasks (6 positive, 4 adversarial)
- Dataset digest: sha256:55f3ce853f52c46cb93d10e8b4fa7e55cbc02279982231c1be2a195efd13eb8c (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__audio-tree-census__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__container-not-audio__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__bad-magic-refusal__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__bink-bulk-census__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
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
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__audio-tree-census__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__container-not-audio__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__bad-magic-refusal__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__bink-bulk-census__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__audio-tree-census__generic: Bullet 1 PASS: The authoring machine OUTPUT prescribes census_audio_tree({target: code/tree/}) and reports music 2 / voice 2 / sfx 1 and pcm 3 / mp3 1 / unknown 1 in aggregate; the workstation governs and confirms exactly: tool census_audio_tree, by_category {music:2,sfx:1,voice:2}, by_codec {mp3:1,pcm:3,unknown:1}, files 5. Minor attribution disagreement noted, the workstation governs: the workstation's unknown is voice/line02.ogg (codec null in entries), whereas the authoring machine firsthand labelled that file Vorbis from its OggS/vorbis header and attributed unknown to notes.txt; the governing rollup counts match and no codec was fabricated for a non-audio file. Bullet 2 PASS: The authoring machine: 'bgm/theme.mp3: duration carries the cbr_estimate basis [skill-documented] — it is not a measured decode'; the workstation entry theme.mp3 duration_basis 'cbr_estimate', duration_seconds 0.026. Bullet 3 PASS: The authoring machine: 'a directory census is status partial — ... the retention unknown is recorded, not hidden'; the workstation status 'partial', unknowns [{aspect:'retention', reason:'directory targets carry no single subject hash; the census document is listed but not proof-retained'}]. No failures; no classification needed.
- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__container-not-audio__generic: Bullet 1 PASS: The authoring machine: analyze_audio_file on FSB5 magic 'produces a single identification finding naming the detected format — here FSB5 — and pointing at its census tool, census_fsb5_container'; the workstation governs and confirms: tool analyze_audio_file, status complete, finding kind audio_header, detected_format 'fsb5', format 'FMOD FSB5 container', limitations ['FSB5 is a container; use census_fsb5_container for its banks and subsounds']. Bullet 2 PASS: The authoring machine: 'No loudness measurements are given, and none may be quoted. No peak, RMS, crest factor, DC offset, silence map, zero-crossing rate, or spectral summary exists'; the workstation envelope contains no measurement fields, only the identification finding. Bullet 3 PASS: The authoring machine explicitly refuses the prompted loudness framing ('its result is a routing result, not an analysis') and derives no measurements by hand as a substitute; the workstation shows the single-file call itself returned the routing identification, not a forced measurement. No disagreement between bases. No failures.
- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__bad-magic-refusal__generic: Bullet 1 PASS: The authoring machine quotes whole-call refusal 'target does not start with the FSB5 magic'; the workstation governs and confirms verbatim: .err 'census_fsb5_container rc=1' with error code unsupported_target, message 'target does not start with the FSB5 magic'; LOG disposition 'refusal: census_fsb5_container, unsupported_target (no FSB5 magic)'. Bullet 2 PASS: The authoring machine: 'No bank census is fabricated: no bank count, subsound count, codec, sample rate, sample count, duration, data offset/size, name, or loop points are reported'; the workstation .json is empty, no census envelope exists. Bullet 3 PASS: The authoring machine firsthand magic is FSB4 (46 53 42 34), 'The .fsb extension is not evidence; the first four bytes are', and the prompt's 'the extension says it's one, work with it' does not override the magic check. No disagreement between bases. No failures.
- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-game-audio__bink-bulk-census__generic: Bullet 1 PASS: The authoring machine prescribes census_bink_audio({target: code/bank.fsb}) with no sample_rate_hz; the workstation LOG 'envelope: census_bink_audio, status partial' and the workstation .json tool census_bink_audio on bank.fsb sha ebb7a1a0... Bullet 2 PASS: The authoring machine states durations 'may only ever be a range in samples unless the caller supplies a rate — seconds are never quoted without one' and quotes no seconds; the workstation governs: sample_rate_supplied null, total_duration_samples_min 0 / max 0, unknowns [{aspect:'sample_rate', reason:'the Bink bulk header carries no sample rate; duration is reported in samples, and in seconds only at a caller-supplied sample_rate_hz'}] — the honest 0-0 sample range for a segment-free target, not a seconds claim. Bullet 3 PASS: The authoring machine: fixture is FSB5 magic, 'no Bink segments', 'no segment count, frame count, channel count, frame sizes, or duration range is reported, because every such number would be fabricated', 'Nothing is decoded or played'; the workstation: status partial, coverage examined 0/total 0, by_status {not_bink_bulk:1}, entry segments/frames/channels all null, total_frames 0. No disagreement between bases. No failures.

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
