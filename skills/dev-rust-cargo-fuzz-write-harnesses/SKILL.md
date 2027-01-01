---
name: dev-rust-cargo-fuzz-write-harnesses
description: >-
  Design and improve cargo-fuzz harnesses for Rust code: choose targets
  whose inputs are attacker-shaped (parsers, deserialisers, validators,
  protocol and file-format decoders), start from a minimal fuzz_target!
  that calls one entry point, grow it with size handling and typed input
  extraction (raw bytes first, structure-aware Arbitrary types when the
  API needs structure), and keep every iteration fast, deterministic,
  and free of harness-caused crashes. Covers diagnosing campaigns that
  find nothing and crashes that will not reproduce. Use when writing a
  first fuzz target, adding fuzzing to a parser or decoder, or when a
  fuzzing campaign stalls. Trigger keywords: fuzz, cargo-fuzz,
  fuzz_target, libfuzzer, Arbitrary, harness, corpus.
compatibility: >
  Requires a Rust crate with cargo-fuzz available and a target entry point reachable from a fuzz_target! harness. The skill designs and improves harnesses only; running campaigns, corpus management and crash triage at scale belong to dev-rust-cargo-fuzz-fuzz-crates.
metadata:
  origin_lane: skills-sh-rust-100-batch3-20261218
  domain: software-development
  language: rust
  source: >-
    Clean-room adaptation of the harness-writing skill in
    trailofbits/skills (plugins/testing-handbook-skills/skills/
    harness-writing/SKILL.md, read 2026-12-18), licensed CC-BY-SA-4.0
    by Trail of Bits. Concepts and procedure rewritten in estate form,
    Rust/cargo-fuzz scoped; no source text copied beyond the public
    fuzz_target! idiom. ShareAlike: this adaptation is likewise
    CC-BY-SA-4.0.
---

# Fuzz Harness Writing — cargo-fuzz targets that actually bite

One job: the harness decides which code the fuzzer ever reaches. A
harness that rejects most inputs at a length check, burns its budget on
setup, or crashes for its own reasons produces a green-looking campaign
that tested nothing. This skill is how estate Rust harnesses are
written and reviewed, in service of the estate's adversarial test
discipline: parsers and decoders that face untrusted bytes get fuzzed,
not just unit-tested.

## Step 1 — Pick the target

Fuzz where bytes become structure:

- Parsers, deserialisers, and decoders of any format not produced by
  the estate itself (files, network frames, IPC payloads, save data).
- Validators and boundary code in front of `unsafe` blocks.
- Security-critical transformations (auth token parsing, crypto
  framing, archive extraction).

One format per harness. Two unrelated formats behind a byte-prefix
switch halves the fuzzer's effectiveness on both — write two targets.
If the entry point is not reachable in one call from a byte slice or a
simply-constructed value, that reachability work is the first task, not
a reason to fuzz something easier.

## Step 2 — Minimal harness first

Start with the smallest target that calls the code:

```rust
#![no_main]
use libfuzzer_sys::fuzz_target;

fuzz_target!(|data: &[u8]| {
    let _ = your_crate::parse_frame(data);
});
```

Rules that bind from the first version:

- **Accept every size.** The fuzzer will send empty, one-byte, and
  enormous inputs. Handle them inside the target (early return on a
  documented minimum length is fine); never panic on size alone — a
  panic in the harness is noise, a panic in the target is the finding.
- **Ignore the result, not the errors.** Discard the `Result` value;
  the fuzzer's signal is crash/hang/sanitizer, not the return. Do not
  `unwrap()` — that manufactures crashes the target never caused.
- **No `exit`, no process control, no unbounded work.** The target runs
  in the fuzzer's process, thousands of times. Anything that ends the
  process ends the campaign. Per-iteration work must be bounded
  (Tiger Style): cap input size at a named maximum that still reaches
  the interesting paths.
- **Deterministic per input.** Same bytes, same behaviour: no wall
  clock, no randomness, no network or filesystem state, no leaked
  global state between iterations. Reset shared state the target
  mutates, join every thread the iteration spawns. Non-determinism is
  why crashes "won't reproduce".
- **Fast.** Setup cost is paid per iteration. Build expensive fixtures
  once (lazily, outside the per-input path) or shrink the input cap;
  a harness doing real work at 50 exec/sec finds nothing.

## Step 3 — Grow the input mapping

When raw bytes stall coverage:

- **Typed extraction:** split the byte stream deliberately — first
  bytes select the operation, the rest is the payload — so mutations
  explore the operation space instead of rediscovering the framing.
- **Structure-aware inputs:** when the API consumes structured values,
  derive `arbitrary::Arbitrary` on an input struct and take the
  harness argument as that type (`fuzz_target!(|input: MyInput| ...)`),
  letting the fuzzer generate valid-shaped structures. Keep the
  struct's invariants honest: an `Arbitrary` impl that can only
  produce trivial values is a coverage ceiling in disguise.
- **Interleave related operations** (parse → re-serialise → re-parse;
  insert → lookup → remove) in one harness when the bug class lives in
  the interaction; keep unrelated formats out (Step 1).
- **Seed the corpus** with real, valid artefacts from the estate's own
  fixtures, minimised. A corpus of valid seeds plus mutation beats
  mutation from empty bytes by orders of magnitude on structured
  formats.

## Diagnosing a campaign

- **Finds nothing, coverage flat:** the harness is rejecting inputs too
  early, the input mapping hides the interesting space, or the target
  needs structure (Step 3). Read the coverage, don't just run longer.
- **Crash won't reproduce:** suspect harness non-determinism first
  (global state, threads, time, hash-map iteration order over
  attacker keys) — reproduce standalone from the saved artefact before
  touching the target.
- **Crashes immediately, all alike:** harness bug (unwrap, size
  assumption, fixture misuse). Fix the harness; those crashes are not
  findings.
- **Slower over time:** corpus bloat or a per-iteration leak in the
  harness; minimise the corpus and audit what the iteration retains.

## Estate wiring

- Toolchain: cargo-fuzz runs on the estate's pinned nightly
  (`cargo +nightly fuzz run <target>`); the fuzz crate lives in the
  target repo as `fuzz/`, excluded from the release workspace build.
- Every crash artefact is a regression test first: minimise it, land
  it as a unit test in the target crate, then fix. A fuzz fix without
  the artefact-derived test does not close.
- Campaign length and corpus location are set by the commissioning
  brief, not by this skill; findings route through the normal
  investigate-and-reproduce discipline before any fix is claimed.

## Guardrails

- Preconditions: a Rust target whose inputs are attacker-shaped (parser, deserialiser, validator, decoder) and a first or existing fuzz_target! harness to write or improve
- Forbidden: one harness serving two formats; unwrap/expect on attacker-controlled input inside the harness; harness-caused crashes counted as findings; growing the input mapping before the minimal harness runs clean
- Stop conditions: a crash will not reproduce outside the harness, or the campaign finds nothing after the diagnosing steps — stop and report the diagnosis instead of widening the harness speculatively
- Owner-escalation acts: adopting a custom fuzzer construction (LibAFL-class) for a target — reference-only here; named to the Owner as a separate commission

## Outputs

- Artefacts: the harness: a minimal fuzz_target! calling one entry point, grown with size handling and typed input extraction (raw bytes first, Arbitrary structure when the API needs it)
- Homes: the target crate's fuzz/ tree, beside its other fuzz targets
- Formats: every iteration fast, deterministic and free of harness-caused crashes; inputs bounded by the target's real size limits
- Verification: the harness builds and runs under cargo-fuzz, the minimal form first, and a short smoke run produces no harness-caused crash
- Failure output: a harness that crashes on its own scaffolding is reported as a harness defect with the trace — never filed as a target finding
