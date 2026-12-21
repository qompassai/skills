---
name: dev-rust-cargo-fuzz-fuzz-crates
description: >-
  Fuzz project Rust crates with cargo-fuzz (libFuzzer backend): choose
  targets whose failure costs the most (parsers, decoders, unsafe/FFI
  boundaries, state machines), write a bounded fuzz_target! harness —
  raw bytes first, Arbitrary-derived structured inputs when the format
  has structure — run bounded campaigns under the pinned nightly with
  AddressSanitizer on for unsafe-bearing code, and triage every crash
  artifact to a reproduced, minimised regression test before calling
  it fixed. Covers the ASan build/run/report route for Rust and C/C++
  targets in project code, corpus and artifact handling, and coverage
  checks. Use when fuzzing a Rust crate, writing a fuzz_target!,
  exercising unsafe blocks or FFI, running code under ASan, reading an
  ASan report, or triaging a fuzz crash. Not for CUDA device code —
  that is dev-cuda-compute-sanitizer-diagnose-bugs. Custom fuzzer
  construction with LibAFL is reference-only (see Provenance).
---

# Rust fuzzing — cargo-fuzz first, ASan on, crashes triaged

One job: project Rust that parses untrusted bytes or crosses an
unsafe/FFI boundary gets a fuzz target, a bounded campaign, and a
regression test for every crash — run the project way (pinned nightly,
bounded work, brokered compute, evidence in the task record), not as
an open-ended background process someone forgets.

## Provenance

Clean-room project skill written 2026-12-18 for the skills.sh Rust-100
evaluation (batch 4), from concepts in two Trail of Bits skills —
`cargo-fuzz` and `address-sanitizer` (repo `trailofbits/skills`,
`plugins/testing-handbook-skills/skills/<name>/SKILL.md`, licence
CC-BY-SA-4.0). No source text is reproduced: CC-BY-SA is share-alike,
so this skill is an independent re-authoring of the methods, which are
standard practice (the upstream skills themselves digest the Trail of
Bits Testing Handbook, appsec.guide). LibAFL (same repo) was
evaluated REFERENCE-ONLY in the same batch: it is the escalation when
a target needs custom mutators/feedback a stock fuzzer cannot express;
read upstream, do not port its apparatus without a named need.

## Choosing targets

Fuzz where a bug costs the most and tests reach the least, in this
order: (1) parsers/decoders of untrusted bytes (file formats, wire
protocols, bundle/archive readers); (2) any function reachable from
`unsafe` or FFI; (3) state machines with attacker-influenced
transitions; (4) arithmetic-heavy transforms (overflow, truncation).
A crate must expose a library target — fuzz the library API, never a
`main`. If the interesting code is trapped in a binary crate, that
refactor (lib + thin bin) is part of the work.

## The harness

- One target per entry point. The harness is `#![no_main]` +
  `fuzz_target!(|data: &[u8]| { ... })` calling the library with the
  raw bytes; it must never panic on invalid input in the library —
  a panic *is* a finding.
- The harness itself is bounded: cap input size before calling in
  (`if data.len() > LIMIT { return }`), no allocation proportional
  to unchecked input lengths, no I/O, no network, no threads.
- Structured formats: derive `arbitrary::Arbitrary` on the input
  types and take the typed value in `fuzz_target!` — structure-aware
  inputs reach deep paths raw bytes rarely do. Keep the raw-bytes
  target too; they find different bugs.
- Deterministic only: no clocks, randomness, or environment reads in
  the harness path — a crash that cannot replay is not yet a finding.

## Running a campaign (project discipline)

1. Toolchain: cargo-fuzz needs nightly. Use the project's pinned
   nightly from `rust-toolchain.toml` (project default pin; record
   the exact toolchain and `cargo fuzz --version` in the task
   record). Install route is `cargo install cargo-fuzz` through
   project intake — record the version installed; never a pipe-to-
   shell installer.
2. Init once per crate: `cargo fuzz init`, targets under
   `fuzz/fuzz_targets/`, corpus under `fuzz/corpus/<target>/` —
   seed the corpus with the smallest valid real inputs (fixtures
   from the test suite), not random bytes.
3. Bound every run before launching: state the wall-clock budget,
   the RSS limit (`-rss_limit_mb`, never disabled on project
   hardware), and the corpus size cap in the task record. On the workstation,
   campaigns run under the heavy broker (CPU class, declared peak
   from the campaign's own RSS limit). A campaign with no stated
   bound does not start.
4. Sanitizer choice: ASan is the default and stays **on** whenever
   the crate or any dependency carries `unsafe`/FFI. `--sanitizer
   none` is allowed only for a crate proven `unsafe`-free end to end
   (`#![forbid(unsafe_code)]` and no unsafe-bearing dependency in the
   fuzzed path) — the ~2× speed-up is real, and so is the class of
   bugs you stop seeing. Say which mode ran in the record.

## AddressSanitizer route (Rust and C/C++ targets)

ASan is a compile-time instrumentation, not a runtime you attach:
build with `-fsanitize=address` (cargo-fuzz does this for Rust
targets; for C/C++ project code, `clang -fsanitize=address -g`).
It catches buffer overflows, use-after-free, double-free and leaks
(LeakSanitizer) at roughly 2–4× slowdown and large virtual shadow
memory — never ship an ASan build, and expect to raise the fuzzer's
memory limits rather than disable them blindly (see the bounded-run
rule above: raise to a stated number, never to "unlimited" on a
shared box).

- Runtime knobs travel in `ASAN_OPTIONS`: `abort_on_error=1` so a
  finding stops the run as a crash artifact; `detect_leaks=0` only
  when leak noise is drowning memory-error signal, and the record
  says so.
- Reading a report: the first frame block is the error class
  (heap-buffer-overflow, use-after-free, …), then the access stack,
  then the allocation/free stacks. Triage from the *first* report;
  later reports in one run are usually cascade. The allocation and
  deallocation traces are what turn "it crashed" into an owner and a
  lifetime — name both in the finding.
- ASan does not clear a target: it sees memory errors only. Logic
  bugs, panics, and CPU-side races need tests, proptest, or the
  formal-verification route (`skills-generate-formal-verification`).

## Crash triage — no artifact, no finding

1. Reproduce from the artifact file first:
   `cargo fuzz run <target> fuzz/artifacts/<target>/<crash-…>`.
   Not reproducible → record that, keep the artifact, do not fix
   by guesswork.
2. Minimise (`cargo fuzz tmin <target> <artifact>`) and check the
   minimised input still crashes the *unfuzzed* library via a plain
   test before touching code.
3. Fix the cause (investigate-and-reproduce rule: the artifact is
   the reproduction; the fix addresses the mechanism it proves).
4. Bank the minimised input as a regression: a unit test in the
   crate plus the input added to the fuzz corpus, so the campaign
   re-covers the path forever.
5. Record per crash: target, artifact hash, error class, root
   cause, fix commit, regression test name.

## Coverage

After a campaign plateaus, `cargo fuzz coverage <target>` (needs
`llvm-tools-preview` on the nightly) shows which lines the corpus
never reached. Unreached *validation* code is a harness problem
(structured inputs, better seeds); unreached error paths are
expected. Report coverage as reached/total for the fuzzed module —
a campaign with no coverage read is a claim without evidence.

## Gates

- `cargo fuzz list` shows the target; the target builds on the
  pinned nightly with warnings denied.
- A bounded smoke run (stated minutes, stated RSS limit) completes
  and its exec/s, corpus size, and sanitizer mode are in the record.
- Every crash artifact from any run has a triage row (reproduced /
  not reproduced, root cause, regression test) — zero unexplained
  artifacts.
- The fuzz crate is excluded from the workspace's release build and
  from published packages.

## Pitfalls

- **Fuzzing the binary** — no library target, no fuzzing; refactor
  first.
- **Unbounded campaign on a shared box** — the broker and the RSS
  limit are not optional garnish; an ASan fuzzer with limits off can
  eat the machine (upstream ASan guidance suggests disabling fuzzer
  memory limits for the 20 TB shadow map — on project hardware the
  answer is a large *stated* limit, never none).
- **Sanitizer off by habit** — `--sanitizer none` on unsafe-bearing
  code trades the main bug class for speed.
- **Harness panics on setup** — unwrap in the harness manufactures
  fake crashes; harness setup is total or returns early.
- **Crash fixed, input discarded** — without the corpus/regression
  bank, the same bug returns silently.
