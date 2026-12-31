---
name: build-sccache-distcc-operate
license: MIT
description: "Operate the project sccache setup and judge distcc fit: primo's Redis-backend selection (SCCACHE_DIR ignored, stats Cache-location is the proof), sccache 0.19.0 with cargo jobs cap 8 (not sccache scheduling), hatch's Redis-refusal bypass RUSTC_WRAPPER=, the systemd-run CUDA-flag scrub, the SOURCE_DATE_EPOCH='' Android trap, and broker memory accounting. Use when a build is slow, a cache looks cold, or distributed compilation is proposed. distcc is not used by the project; this skill teaches when it would and would not help a Rust/CUDA project."
metadata:
compatibility: Requires sccache on primo (0.19.0 of record) and hatch; Redis/Valkey backend on primo only. No distcc installation is assumed or instructed.
---

# sccache / distcc — project operation

Grounding: hatch `~/TOOLS.md` (sccache sections, proven
2026-11-12 to 2026-12-18) and hatch `~/AGENTS.md` (primo
heavy-compute / cold-cache trial, 2026-12-08, record
hatch `~/workspace/primo-heavy-trial-20261208/RECORD.md`), plus the
mozilla/sccache and distcc primary docs in references/.

## sccache — the project's actual configuration

- **Primo backend is Redis (shared), not the disk cache.** Primo's
  sccache config selects a shared Redis backend **over**
  `SCCACHE_DIR` — when Redis is configured, the disk-dir setting is
  ignored. Consequence (the cold-cache trial lesson, 2026-12-08):
  zeroing counters or clearing a directory does **not** make primo
  cold. A cold-cache claim is proven only by the **Cache location**
  line in `sccache --show-stats` (a fresh disk-only config), never
  by hit counters alone. The discharged trial used exactly that: a
  fresh disk-only config, zero hits, and drew a ~2.25 GiB
  MemAvailable delta peak — no cold premium; the standing
  cold-compile declared peak is 12 GiB, same as cargo.
- **Version / scheduling:** sccache **0.19.0** on primo. sccache does
  NOT schedule jobs — **cargo's job count governs** how many compiles
  are in flight through the daemon (autostarted on first client;
  the Redis/Valkey units are only the cache store). Job caps are
  project policy, set in cargo surfaces, not in sccache: primo
  `~/.cargo/config.toml` `[build] jobs = 8` for all non-interactive
  cargo (user hard cap, 2026-12-18), interactive fish
  `CARGO_BUILD_JOBS=4` (trial value), and the heavy broker sets no
  job count — brokered lanes inherit the cargo config. The systemd
  user environment carries `RUSTC_WRAPPER=sccache` and no
  `CARGO_BUILD_JOBS`. Changing a cap means editing those surfaces
  (backups beside the file), not restarting sccache.
- **Hatch is different — do not copy primo's setup onto hatch.**
  Hatch's sccache Redis backend **refuses connections** (found
  2026-12-08). Hatch builds therefore run with **`RUSTC_WRAPPER=`**
  (empty) to bypass the cache entirely; the artefact is unchanged.
  A hatch build that hangs or fails at the wrapper is diagnosed
  here first, not by "fixing" Redis on hatch.
- **Broker memory accounting:** sccache compiles **escape the
  brokered job's process group**, so the primo heavy broker accounts
  memory by **MemAvailable delta, never process-group RSS**. Do not
  "correct" a broker figure with RSS, and do not declare a compile
  peak from RSS for any sccache-backed build.

## Traps with names — check these before re-deriving

1. **systemd-run CUDA-flag trap (2026-11-30):** the primo systemd
   user-manager environment carries `NVCC_PREPEND_FLAGS` and
   `CUDAFLAGS` imported from the desktop session; detached
   `systemd-run` builds inherit them and die in nvcc
   (`Unknown option '-Wno-error=attributes'`). Plain SSH shells do
   not carry them, so the same build works interactively. Cure:
   **scrub `NVCC_PREPEND_FLAGS` and `CUDAFLAGS`** in the build
   script/environment before invoking cargo/nvcc under systemd-run.
2. **`SOURCE_DATE_EPOCH=''` Android trap (2026-11-12):** building
   for Android on primo (cargo-ndk → cc-rs → ring's C compiles)
   fails only at ring: clang rejects a set-but-empty
   `SOURCE_DATE_EPOCH` that arrives somewhere in the cargo-ndk →
   sccache chain, even though the var is unset in primo's shells
   and exporting a valid value does not survive `cargo ndk env`.
   It is a primo-local env defect, not a tree defect. First tries,
   in order: bypass sccache for the C compiler (`CC_<target>` to the
   bare NDK clang), or build on a host without the project sccache
   wiring. Do not re-derive from scratch.
3. **"Cache is cold / cache is helping" without stats:** run
   `sccache --show-stats`, read the Cache location line and the
   hit/miss counts together, and state which backend actually
   served the build. A claim from counters alone on primo is
   unproven (see the Redis-over-SCCACHE_DIR rule above).

## distcc — the project decision boundary (not used)

**Finding: the project does not use distcc.** No distcc mention
exists in hatch `~/TOOLS.md`, `~/AGENTS.md`, or `~/MEMORY.md`, and
no distcc skill exists in the project corpus (census 2026-12-30).
This section teaches the boundary so the proposal is judged, not
adopted by default:

- distcc distributes **C/C++ compilations** (preprocess locally,
  compile preprocessed source on volunteer hosts, pump mode aside).
  It does not distribute **rustc** work: the project's dominant build
  load is Rust, and Rust distribution is sccache's scheduler-shaped
  problem (sccache supports distributed compilation for some
  backends/compilers, which is a separate, named evaluation — not
  distcc). A distcc proposal for a Rust workspace is a category
  error; say so plainly.
- distcc could help only a large, homogeneous **C/C++** build with
  spare trusted hosts running **identical compiler versions and
  sysroots** — mismatched toolchains produce wrong or unreproducible
  objects, and distcc's trust model assumes a trusted network
  (volunteers receive preprocessed source and return objects; there
  is no strong authentication in the classic protocol). Project
  CUDA/nvcc work is additionally out of scope: nvcc flag handling
  is exactly where the project already has an env trap (above), and
  distcc does not carry the CUDA toolchain semantics.
- The project's actual bottleneck controls are already in force:
  sccache (shared Redis cache) + the cargo jobs cap + the heavy
  broker's one-job-at-a-time rule. Adding distcc would add a second
  scheduler fighting the broker's accounting (compiles already
  escape the process group under sccache; distcc volunteers would
  escape the machine). **Verdict of record: do not adopt distcc for
  the project's Rust/CUDA builds; revisit only for a named, large,
  pure C/C++ build on trusted, toolchain-identical hosts, as an
  user-ruled trial with before/after timings.**

## Diagnosis order

Slow build → 1. `--show-stats`: backend, location, hits.
2. Which wrapper actually ran (`RUSTC_WRAPPER` in this shell /
systemd env / cargo config)? 3. Job count from cargo surfaces, not
sccache. 4. Env traps: CUDA flags under systemd-run,
`SOURCE_DATE_EPOCH` on Android. 5. Only then compiler/toolchain.
