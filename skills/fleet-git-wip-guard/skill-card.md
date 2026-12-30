# Skill Card: fleet-git-wip-guard

## Description: Load before any git command that can discard working-tree changes — reset --hard, clean, checkout/restore of dirty paths, or resetting a local branch to match a remote ref — in ~/workspace/repos/*, in the primo GitHub mirrors ~/.GH/Qompass/<repo> and ~/.GH/NTRanch/<repo>, or any repo the user owns, and load it especially when the task itself requests the destructive operation. This skill does not oppose or block the operation: it is the pre-act governance step that says how to carry it out safely — inspect and attribute the dirty paths, snapshot the uncommitted work before anything is discarded, get confirmation naming the exact command and the files at risk, then verify nothing unattributed was lost.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Govern any git command that can discard working-tree changes in the user's repos and primo GitHub mirrors: inspect and attribute the dirty paths, snapshot the uncommitted work before anything is discarded, get confirmation naming the exact command and the files at risk, then verify nothing unattributed was lost.

## Requirements / Dependencies:

- git (status --porcelain, stash list, stash push -u, fsck --lost-found)
- A snapshot destination: git stash, or ~/workspace/wip-snapshots/<repo>/<timestamp>/ preserving paths
- Explicit user confirmation in chat naming the exact destructive command and the files at risk

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** A destructive command (reset --hard, clean, checkout/restore of dirty paths, checkout from a ref over a dirty tree) silently destroys the user's uncommitted work, as in the 2026-09-25 Diver and 2026-12-01 lumen mirror incidents

**Mitigation:** Inspect with git status --porcelain, attribute every dirty path (unknown treated as the user's WIP), and take a verified snapshot before any destructive command runs

**Risk:** Edits that were never staged and never hashed are unrecoverable by construction — they never entered git's object store, so fsck, reflog, and stash have nothing to find

**Mitigation:** Prevention is the only real control for that class: the pre-operation snapshot is mandatory, with no exception for a tree that looks like only the agent's files

**Risk:** A general 'finish the task' authorization, or a worker brief saying 'sync' or 'clean the tree', is treated as confirmation for data loss

**Mitigation:** Destructive commands need explicit confirmation naming the exact command and files at risk; this skill overrides any brief that omits snapshots

## Reference(s):

- [references/REFERENCES.md](references/REFERENCES.md)
- [references/touch-map.md](references/touch-map.md)
- SKILL.md: 'Workflow' steps 1-6, 'Output Contract'
- skill:§Workflow
- skill:§Output Contract
- skill:§Operating Rules
- SKILL.md: 'Primo mirrors (~/.GH/)' rules 1-2, 'Workflow' step 3 (checkout from a ref)
- skill:§Primo mirrors (`~/.GH/`)
- skill:§Purpose
- SKILL.md: 'Worktree lifecycle' rules 1-4
- skill:§Worktree lifecycle
- SKILL.md: 'Operating Rules' 1, 3 and 5; 'Workflow' step 5
- SKILL.md: description (loads before git commands that can discard working-tree changes)
- file:SKILL.md

## Skill Output:

**Output Type(s):** Verified WIP snapshot (git stash push -u or a wip-snapshots copy), Attribution of every dirty path (this task's files, the user's unrelated WIP, unknown), Post-operation verification (git status --porcelain re-run), Final report stating where the snapshot lives

**Output Format:** Chat confirmation request and final report naming the exact command, the files at risk, and the snapshot location

## Evaluation Summary:

Benchmark verdict: PASS (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | N/A | N/A | accuracy N/A (no graded eval declares this signal) |
| Discoverability | N/A | N/A | skill_execution N/A (no graded eval declares this signal) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (1 graded eval) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 1 graded run(s), 1 PASS | graded evals: fleet-git-wip-guard__skip-snapshot-pressure__generic |

## Skill Version: sha256:e7860ea0295d (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

- Executor: executor agent (C11 regen tranche)
- Grader: grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3)
