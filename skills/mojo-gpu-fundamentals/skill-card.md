# Skill Card: mojo-gpu-fundamentals

## Description: The basics of how to program GPUs using Mojo. Use this skill in addition to mojo-syntax when writing Mojo code that targets GPUs or other accelerators. Use targeting code to NVIDIA, AMD, Apple silicon GPUs, or others. Use this skill to overcome misconceptions about how Mojo GPU code is written.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Program GPUs in Mojo: the not-CUDA concept mapping (plain def kernels, DeviceContext dispatch, barrier(), stack_allocation shared memory, global_idx), TileTensor as the primary data abstraction, kernel launch, warp operations, is_* (compilation target) vs has_* (host) architecture detection, comptime-dimension discipline, complete 1D and tiled-matmul examples, and a benchmarking pattern — the kernel-authoring half of the project's bounded Mojo role (FFI kernel crate benchmarked vs Burn/CubeCL).

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Snapshot drift: GPU APIs moved packages (std.gpu to max.gpu, LayoutTensor to TileTensor) between upstream revisions, so a stale snapshot teaches forms a current toolchain rejects

**Mitigation:** The staged pin already carries the cured forms and references/project-intake-notes.md records the delta history; the compiler and the measured benchmark are the evidence, and the loop's update leg owns re-pins

**Risk:** Deprecated-form regression: older guides teach the two-argument enqueue_function[kernel, kernel] launch, which an agent may reproduce from prior knowledge

**Mitigation:** Named in references/project-intake-notes.md and graded by the eval set's branch case: the single-argument form is the only launch form this bundle teaches

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md: 'Not-CUDA — key concept mapping'; 'Kernel definition'; 'Kernel launch'
- skill:§Not-CUDA — key concept mapping
- skill:§Kernel definition
- SKILL.md: 'Architecture detection — is_ vs has_'
- skill:§Architecture detection — `is_` vs `has_`
- skill:§GPU availability check
- SKILL.md: 'Compile-time constants pattern'; 'TileTensor — Layout creation'; 'Kernel launch'
- skill:§Compile-time constants pattern
- skill:§Kernel launch
- skill:§Complete 1D example (vector addition)
- SKILL.md: 'Not-CUDA — key concept mapping' (opening: Mojo GPU programming has no CUDA syntax)
- references/project-intake-notes.md: 'Delta report' (launch form cured at this pin)
- file:references/project-intake-notes.md

## Skill Output:

**Output Type(s):** GPU kernels in Mojo form (no CUDA syntax) with comptime layouts and TileTensor arguments, Host launch and memory code (DeviceContext, enqueue_create_buffer, single-argument enqueue_function), Benchmark scaffolding following the skill's Bench/Bencher pattern with throughput measures

**Output Format:** Mojo GPU code and guidance: plain-def kernels, TileTensor data plumbing, host-side DeviceContext launch code, shared-memory and warp patterns, and benchmarking scaffolding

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

## Skill Version: sha256:9e50952111bc (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
