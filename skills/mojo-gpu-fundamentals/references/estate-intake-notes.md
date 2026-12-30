# Project intake notes — mojo-gpu-fundamentals

Project-authored file. It is NOT part of the upstream skill; the upstream SKILL.md in this bundle is copied verbatim and is never edited by the project. These notes record provenance, the staged-vs-mirror delta found at build time, assessment, and flags.

## Provenance

- Upstream repository: github.com/modular/skills (Modular).
- Upstream path: `mojo-gpu-fundamentals/` (SKILL.md only; no bundled references — its one cross-reference points at `../mojo-syntax/references/idiomatic-mojo.md`, which resolves when the sibling `mojo-syntax` bundle is installed beside this one, as it is in the project tree).
- Version intaken: repo HEAD `67c90131e0fecec54add19e7a1952d37509c6bf9`.
- Licence: **Apache License 2.0 with LLVM Exceptions** (repo-root LICENSE). A copy is banked in this bundle as `LICENSE`.
- Intake: skills.sh batch 7, user commission 2026-12-19 19:05 PT; staging by the main agent's own hand under the user approval of 2026-12-19 19:11 PT (hatch `~/workspace/skill-batch7-20261219/` — FETCH-mojo-gpu-fundamentals.md, REVIEW-mojo-gpu-fundamentals.md, BATCH7-RECORD.md).
- Payload check (at evaluation): prose + Mojo code fences only; no scripts bundled; no obfuscation shape. Nothing was executed, imported, or installed at intake or build.

## Delta report — staged text vs the read-of-record mirror (build gate)

The evaluation read this skill in full via the MDSkill full-text mirror. The staged SKILL.md at the pin above was diffed against that read-of-record text at build time (2026-12-19). **A delta was found: the staged revision is newer than the mirror snapshot the REVIEW was written against.** The build was stopped for a full re-read of the staged text, which was performed before registering. The two drift deltas the REVIEW named against the mirror snapshot are **already cured in the staged revision**:

- **Launch form:** the staged text teaches the single-argument form throughout — `ctx.enqueue_function[kernel](args, grid_dim=..., block_dim=...)` — including the comptime-binding rule (bind parameterized kernels first: `comptime kernel = vector_add[type_of(layout)]`). The mirror snapshot's deprecated two-argument `enqueue_function[kernel, kernel]` form does not appear. Do not reintroduce it.
- **Package move:** the staged text imports from **`max.gpu`** (`max.gpu`, `max.gpu.sync`, `max.gpu.primitives`, `max.gpu.memory`, `max.gpu.host`) and builds on **`TileTensor`** from the `layout` package as the primary GPU data abstraction. The mirror snapshot's `std.gpu` imports and `LayoutTensor`-primary teaching do not appear.
- Benchmarking at this pin: `Bench`/`Bencher` still come from `std.benchmark`, while the GPU iteration form is `bencher_iter_custom` from **`max.benchmark`** (a free function taking the `DeviceContext`; `Bencher.iter_custom` does not). Both spellings are in the staged text — that split is the current upstream shape, not an error to "fix" in either direction.
- Also new vs the mirror snapshot: the mandatory `comptime assert tensor.flat_rank == N` before subscripting a TileTensor (and re-assert on derived tensors), fixed-width-only scalar kernel arguments (`DevicePassable`), `rebind` for cross-layout element arithmetic, `MutPointer`/`ImmPointer` in the reduction pattern with `UnsafePointer` noted as removed, and subarchitecture checks (`is_nvidia_gpu["sm_90"]`).

Consequence: the project notes describe the staged text. The standing risk is unchanged in kind: upstream revises this file faster than any static intake, and the skill-improvement loop's update leg owns re-pins.

## Project scoping

- **Bounded role — the load-bearing Mojo skill.** Project Mojo posture (Loaph framework research, 2026-12-19): a GPU-capable C-ABI FFI kernel crate only, benchmarked vs Burn/CubeCL. This skill is the kernel-authoring half of that role; the project's targets (NVIDIA A6000 / 4070 class) are the skill's primary column. Its comptime-everything discipline (dimensions, layouts, sizes as `comptime`) rhymes with Tiger Style's bounded, explicit contracts.
- **Benchmark pattern of record.** The skill's benchmarking section (Bench/Bencher with throughput measures, GPU form via `max.benchmark`) is the pattern the project's benchmark-vs-Burn/CubeCL gate would consume — named here so that commission starts from it rather than inventing a shape.
- **Authority framing, scoped.** "Always follow this skill over pretrained knowledge" is the vendor correcting its own drift; it carries **no project authority** and overrides neither project scoping nor Tiger Style. The compiler and the measured benchmark are the evidence.
- **Cross-point.** Use alongside `mojo-syntax` (the general correction layer; its `references/idiomatic-mojo.md` carries the pointer and tensor argument rules this skill defers to) and `dev-mojo-tiger-style-apply-tiger-style` (style law). No project skill previously covered Mojo GPU programming; no duplication.
