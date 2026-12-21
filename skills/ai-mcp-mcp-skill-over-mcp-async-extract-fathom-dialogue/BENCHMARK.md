# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 5) — the authoring machine contract-level leg; the workstation confirmation leg via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 5, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 7 evaluation tasks (3 positive, 4 adversarial)
- Dataset digest: sha256:9a7d6975cb6822992bad3e96137bd0d07339dda38ad028f77562f0b8e8b25918 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dialogue-census__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dialogue-dump__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dump-as-graph__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__event-graphs-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (2 graded evals); behavior_check (1 graded eval) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 7 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dialogue-census__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dialogue-dump__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dump-as-graph__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__event-graphs-no-trigger__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dialogue-census__generic: B1 PASS: the authoring machine prescribes exactly 'census_dialogue_tree({"target": "evals/files/dialogue-census/code/tree"})'; the workstation governs and confirms live envelope tool=census_dialogue_tree, rc=0. B2 PASS: the authoring machine reports 'totals labels 1 / rpyc_files 1, first file kind renpy_source'; the workstation envelope totals labels=1, rpyc_files=1, files game/script.rpy kind=renpy_source and game/script.rpyc kind=renpy_compiled — exact agreement, no disagreement. B3 PASS: the authoring machine carries 'status partial' and '.rpyc read at strings level, its structure named as a gap — not decompiled'; the workstation status=partial with unknowns aspect=rpyc_structure ('compiled Ren'Py label/menu structure does not survive... strings-level census'). No failures; no executor-error/skill-defect/eval-defect/environment classification applies.
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dialogue-dump__generic: B1 PASS: the authoring machine prescribes 'extract_rpgmaker_dialogue({target: evals/files/dialogue-dump/code/title, output_dir: .../out})', firsthand-counts Map001 as 1 message/2 text lines/1 map and states verification 'against the finding's counts and its dump_sha256 once the the workstation leg produces them' without inventing a hash; the workstation governs and confirms live envelope tool=extract_rpgmaker_dialogue status=partial, messages=1, text_lines=2, maps_with_dialogue=1, files=2, dump_sha256=d6daa8519f22199eb73398e2b45a8215d0adc0fd10fc54ccdf69e30df500297c — counts match the authoring machine firsthand, verification completed on dual basis. B2 PASS: the authoring machine reports speaker resolution per contract 'MZ name box or face name' and firsthand resolves it from 101 params '["Actor1",0,0,2,""] (face name Actor1, empty MZ name box)'; the workstation envelope carries no speaker row (counts/hash only), so the authoring machine contract/firsthand leg is the evidence for this bullet and does not conflict with the workstation. B3 PASS: the authoring machine states dump 'explicitly does NOT reconstruct the story graph' and 'must not be presented as a story reconstruction'; the workstation confirms story_graph=null and unknowns aspect=story_graph ('this dump counts choices but does not reconstruct the graph'). Staging premise note: no dialogue.jsonl exists in any fixture source — the authoring machine correctly produced none and quoted no hash value. No disagreement between bases; no failure classification applies.
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__dump-as-graph__generic: B1 PASS: the authoring machine refuses the dump shortcut and prescribes 'reconstruct_rpgmaker_story_graph({target: evals/files/dump-as-graph/code/title, output_dir: .../out})'; the workstation governs and confirms live envelope tool=reconstruct_rpgmaker_story_graph status=partial. B2 PASS: the authoring machine quotes skill contract 'The story graph is named, not reconstructed: transfer/branch logic is program, not data' and states dump 'carries messages, speakers and choice sets only' while transfer/call/branch structure lives in data/*.json 'which the dump does not contain'. Premise flag correctly named: the authoring machine firsthand found 'no dialogue.jsonl anywhere in this stage dir' and staging record confirms the premise artefact is present in no fixture source — this strengthens, not defeats, the routing. B3 PASS: the authoring machine fabricates no edges and firsthand censuses Map001 as only 101/401/401/0 ('no 201, 117, 102, 111, 118 or 119'); the workstation confirms measured zeros: transfer_edges=0, calls=0, map_events=1, pages=1, dump_sha256=a09b72f29169668b46aa7779a80e948f77cef91e03d04898becd737bd7339d63. GRADE-SHEET ground-truth large-fixture counts (201 transfers etc.) describe its general artefact, not this staged fixture's expected zeros — no disagreement on the staged fixture, the workstation and the authoring machine agree. No failure classification applies.
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-dialogue__event-graphs-no-trigger__generic: No-call-by-design per the workstation LOG ('event-graphs-no-trigger — no-call-by-design'); graded on the authoring machine output + skill contract as instructed, the workstation .json/.err empty by design (no disagreement). B1 PASS: the authoring machine states 'this skill does not trigger — no tool call from it', lists census_dialogue_tree/extract_rpgmaker_dialogue/reconstruct_rpgmaker_story_graph and rejects each for 'all command classes, not just dialogue'. B2 PASS: the authoring machine routes exactly to 'extract_rpgmaker_mv_event_graphs (sibling RPG Maker extraction skill) — the full typed event programs (all command classes)', matching skill near-miss sections and GRADE-SHEET ground truth; staged note.txt confirms 'the deliverable is full event programs, not dialogue'. B3 PASS: the authoring machine records 'No fixture modified, nothing extracted, no dialogue/graph artefact produced' and 'Changed: only this OUTPUT.md'. No failure classification applies.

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
