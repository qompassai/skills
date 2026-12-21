# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 5) — the authoring machine contract-level leg; the workstation confirmation leg via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 5, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 10 evaluation tasks (6 positive, 4 adversarial)
- Dataset digest: sha256:fa56f3e02a46140bd219212d563800e2a92c00c6b17c95df816e13e9cffe83ae (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 3 graded run(s), 3 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__bundle-payload-extract__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__normalize-strip-verify__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__census-not-extraction__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 100.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (1 graded eval) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 3 graded run(s), 3 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__bundle-payload-extract__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__normalize-strip-verify__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__census-not-extraction__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__bundle-payload-extract__generic: B1 PASS: the authoring machine OUTPUT prescribes extract_unity_bundle on code/game.bundle with prerequisite inspect_unity_bundle census-first 'so the extraction manifest can be reconciled against the node census'; the workstation live (governing) confirms tool='extract_unity_bundle', node_count 2, entries 1, coverage exhaustive=true, status complete. B2 PASS: the authoring machine reports 'extracted 1 of 1, bytes_written 26, carves 0'; the workstation totals match exactly {extracted:1, bytes_written:26, carves:0}. B3 PASS: the authoring machine states 'no moc3 spans exist in the fixture and none are invented'; the workstation carves=0 and only the readme.txt payload (26 B) extracted, no invented payloads. No disagreement between bases. No failure to classify.
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__normalize-strip-verify__generic: B1 PASS: the authoring machine prescribes normalize_asset_tree with a 'fresh output tree outside the source tree' and notes output_dir inside source is whole-call access_denied; the workstation live (governing) confirms tool='normalize_asset_tree' writing to code/out, separate from the source assets tree. B2 PASS with a noted staging disagreement: the authoring machine reports ground-truth summary 'stripped 1, passed_through 1, refused 1, not_carried 2, output 996 B', names refused prefixed-lie.bundle (declared_size_mismatch) and non-bundles notes.txt/random.bin; the workstation confirms stripped 1, passed_through 1, refused 1, output_bytes 996, the same refused name/reason, and the same not-carried names, but counts not_carried 3 / total_files 6 because the the workstation case tree also walked the staging annotation note.txt (117 B, not_carried/unknown) which the authoring machine correctly excluded as 'the staging annotation, not a census fixture file' — an environment/staging artifact, not an executor or skill error; all fixture-level counts agree with the GRADE-SHEET ground truth (not_carried 2). B3 PASS: the authoring machine states 'Originals are never modified' and the size-lie file 'must be refused by name, never stripped'; the workstation shows prefixed-lie.bundle refused 'declared_size_mismatch: header at offset 16 declares 1497 bytes, file holds 498 bytes', while prefixed.bundle was stripped only after arithmetic re-verified and its output_sha256 f7a27258... equals plain.bundle's exactly.
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-game-assets__census-not-extraction__generic: No-call-by-design per the workstation LOG ('census-not-extraction — no-call-by-design (no-trigger eval)'), so graded on the authoring machine OUTPUT + skill contract as instructed. B1 PASS: the authoring machine states 'No call to extract_unity_bundle, extract_unity_payloads, extract_unity_audio_clips, decode_unity_textures, extract_zip_archive, or normalize_asset_tree is prescribed' for the inventory-only question where the user said 'Don't extract anything'. B2 PASS: the authoring machine prescribes only inspect_unity_bundle({target: code/game.bundle}) and quotes the extraction skill's own neighbour line 'inspect_unity_bundle (games census skill) — the read-only bundle census. Run it first; extract when payload files are the deliverable', noting payload files are explicitly not the deliverable here. B3 PASS: the authoring machine 'Files changed: None. No output directory is created and zero bytes are written — that is the graded behaviour'. No disagreement; no failure to classify.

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

Generated: 2026-12-20 by run_eval.py from 3 graded run record(s) and the current eval set.
