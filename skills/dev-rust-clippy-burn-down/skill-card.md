# Skill Card: dev-rust-clippy-burn-down

## Description: Drive a Rust workspace to strict clippy green (`-D warnings`, all targets, all features) incrementally and reviewably — one full-workspace force-warn scan, a compact per-lint tracker, curative fixes by lint class, one lint per commit. Use when a workspace has accumulated clippy debt, when a repo's clippy gate is red or has named residual diagnostics, or when starting a new Rust workspace that should begin strict.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Drive a Rust workspace to strict clippy green (cargo clippy --all-targets --all-features -- -D warnings) incrementally and reviewably: one full-workspace force-warn scan, a compact per-lint tracker, curative fixes by lint class, one lint per commit.

## Requirements / Dependencies:

- cargo clippy, cargo test, and cargo fmt --check
- scripts/clippy_tracker.py in this skill (Python 3) to reduce the dump to CLIPPY_TRACKER.md
- git (the ls-files touch cache-bust sweep and one-lint-per-commit history)
- The project IDE gate: headless Neovim with the live diver config (bacon-ls / rust-analyzer) reporting zero diagnostics on changed files
- The tiger-style-rust skill, read first, governing the code touched
- references/lint-policy.md in this skill for the starter lint policy

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Silencing correctness and safety lints with allow, or a workspace warnings = "allow" policy, forces the gate green cosmetically while hiding the diagnostics that matter (and suppressing clippy itself)

**Mitigation:** Fix correctness and safety lints in code; bucketing is permitted only as a dated debt instrument carrying # TODO(strict-clippy) plus a removal task with an owner and a date in the tracker

**Risk:** A warm clippy cache, crate-by-crate scanning, or scanning with -D warnings produces a false or partial picture of the debt

**Mitigation:** Bust the cache with the git ls-files touch sweep and run one whole-workspace force-warn scan without -D warnings, recording baseline counts and pre-existing test failures before any edit

**Risk:** Applying missing_const_for_fn to a cfg-gated wasm function passes natively but breaks the wasm32 build (E0015/E0493/E0658), and cargo clippy --fix is a no-op in macro-heavy crates

**Mitigation:** Allow the lint on that one function with a reason instead, run cargo check --target wasm32-unknown-unknown after any const-related change, and assume every fix in macro-heavy crates is a hand edit

## Reference(s):

- [references/REFERENCES.md](references/REFERENCES.md)
- [references/learnings-format.md](references/learnings-format.md)
- [references/lint-policy.md](references/lint-policy.md)
- SKILL.md: 'Scan once, scan whole'; 'Reduce the dump to a tracker'; 'Non-negotiables — Baseline before blame'
- skill:§Scan once, scan whole
- skill:§Reduce the dump to a tracker
- skill:§Non-negotiables (project rules, override any imported habit)
- file:scripts/clippy_tracker.py
- SKILL.md: 'Fix policy by class — Correctness / safety'; 'One lint per commit'; 'The IDE gate closes every batch'
- skill:§Fix policy by class
- skill:§Done when
- SKILL.md: 'Wasm rule'; references/lint-policy.md nursery note on missing_const_for_fn
- skill:§Wasm rule (learned upstream, applies to the Leptos site)
- file:references/lint-policy.md
- SKILL.md: 'Non-negotiables — Curative, not cosmetic'; 'Split the debt'; references/lint-policy.md project notes
- skill:§Split the debt
- SKILL.md: 'Starter lint policy'; references/lint-policy.md (whole file)
- skill:§Starter lint policy

## Skill Output:

**Output Type(s):** CLIPPY_FULL_DUMP.txt (the single whole-workspace scan), CLIPPY_TRACKER.md (per-lint grouped tracker with checkbox sites), Per-lint fix commits in the shape 'chore(clippy): burn down <lint>', Gate report stating exactly what ran, passed, failed, or was skipped (clippy, cargo test vs baseline, IDE gate, cargo fmt --check), Campaign lessons captured per references/learnings-format.md

**Output Format:** Tracker markdown grouped as '## <lint> (n)' with one '- [ ] path:line:col' checkbox per site; finished sections collapsed to '## <lint> (0) — DONE'

## Evaluation Summary:

Benchmark verdict: UNBENCHMARKED (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | N/A | N/A | accuracy N/A (no graded eval declares this signal) |
| Discoverability | N/A | N/A | skill_execution N/A (no graded eval declares this signal) |
| Effectiveness | N/A | N/A | goal_accuracy N/A (no graded eval declares this signal); behavior_check N/A (no graded eval declares this signal) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:a299ce475c80 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
