---
name: fleet-hyperfine-benchmark
description: "The estate bench convention: any timing or peak-memory number cited as gate evidence (model trials, gate timings, ingest/census timings, before/after comparisons) is a hyperfine 2.0.0 run — warmup, ≥10 runs, JSON export with per-run peak memory — never a single-sample `time` reading. Covers the pinned install (Nix flake, primo seat), the wrapper invocation, and the exact shape of a compliant citation in a lane record. Use when a lane measures how long or how much memory a command takes and intends to cite the number, or when reviewing a record whose timing claims need checking."
compatibility: >
  Requires hyperfine 2.0.0 exactly, from the pinned Nix-flake primo seat named in the body (no deviation), and the bundled wrapper at scripts/hf-bench.sh; numbers are cited only from runs on that seat.
metadata:
  domain: research-and-evaluation
---

# Hyperfine Bench — the convention for cited timings

## Purpose

One job: make every number the estate cites as timing evidence mean
the same thing — a distribution, not a sample. Hyperfine
(sharkdp/hyperfine, dual MIT OR Apache-2.0) is adopted as-is and
wrapped, never forked: this skill is the convention, the wrapper, and
the citation shape around it.

## The rule

**A number cited as gate evidence is a hyperfine run. A single-sample
`time` reading is not evidence** — it carries no warmup discipline, no
spread, and no outlier signal, and on a shared workstation it can sit
anywhere in the distribution it pretends to summarise. (Proof run,
2026-12-06: the Polars reconciliation's old single sample, 1.39 s,
happened to land on the hyperfine mean of 1.382 s — but the same
distribution's max was 1.540 s, 11% higher, invisible to the sample.)

Numbers *not* cited as evidence (a lane's internal progress timing, a
log timestamp) are out of scope. GPU/VRAM numbers are also out of
scope: hyperfine measures command wall-clock and process counters
(peak RSS, CPU cycles/instructions on Linux); peak VRAM still comes
from the GPU tooling.

## Install — the primo seat (pinned, no deviation)

Seat: `~/.local/share/pax/hyperfine-20261206/` on primo.

- The flake (`flake/flake.nix` in the lane record,
  `~/workspace/hyperfine-adoption-20261206/`) pins nixpkgs rev
  `c555305170f8bdcc9d420912c04cdf3d6d61d08c` — the same rev as the F3D
  wrapper's flake — whose hyperfine is **2.0.0**, the version the
  batch-3 review assessed. Store path on primo:
  `/nix/store/h16jxqm3hiq60zk32dgngscmkv5dj14k-hyperfine-2.0.0`.
- **No deviation.** Unlike F3D, hyperfine is a pure CLI — no GL stack —
  and the nixpkgs build works on primo exactly as pinned. Verified
  2026-12-06: `nix build .#hyperfine`, `--version` → 2.0.0, controls
  below all run against the store binary.
- By hand: `nix run ~/.local/share/pax/hyperfine-20261206/flake#hyperfine -- --help`,
  or the devShell in the same flake.

## The invocation (both surfaces)

**By code** — the wrapper, resolved relative to this SKILL.md, run
where the command runs:

```sh
scripts/hf-bench.sh NAME OUTDIR -- COMMAND [ARGS...]
# writes OUTDIR/NAME.json (the evidence) and OUTDIR/NAME.txt (summary)
```

The wrapper pins the convention flags: `--warmup 3 --min-runs 10
--export-json`. Peak memory needs no flag in 2.0.0 — every run records
`memory_peak_resident`, and the console summary prints it. Overrides
exist (`HF_WARMUP`, `HF_MIN_RUNS`, `HYPERFINE_BIN`, `HF_FLAKE`) for
long-running benches where 10 runs are impractical — if you lower
`--min-runs`, the record says so and says why; a bench with fewer than
5 runs is a sample with better manners, not a distribution.

**By hand** — the same binary, same flags, at a terminal:

```sh
hyperfine --warmup 3 --min-runs 10 --export-json bench.json 'the command'
```

## What a compliant citation looks like

In the lane record, next to the claim the number supports:

> `polars-recon --mode polars` (primo, hyperfine 2.0.0, warmup 3,
> n=10): wall mean 1.382 s ± 0.058 σ, min 1.348 / max 1.540; peak RSS
> mean 544.0 MiB. JSON: `proof/polars-recon-polars.json`.

Required elements: **mean ± σ, min…max, n, peak-memory mean, host,
hyperfine version, and the JSON path.** The JSON (schema v2) carries
every run's wall/CPU/user/system time, peak resident memory, and
hardware counters — the citation is a summary *of* the JSON, never a
replacement for it. Comparisons (before/after, arm A vs arm B) are two
citations of this shape from the same host in the same session shape.

## The honesty rules (the skill is these rules)

- **A failing command fails the bench.** Hyperfine exits non-zero and
  the export is empty when the benchmarked command fails — never pass
  `--ignore-failure` for cited evidence, and never quote a timing for
  a command whose exit code you have not seen. The wrapper preserves
  the exit code end-to-end (proven by control, below).
- **Report the spread, not the flattering end.** Min-only citations
  are marketing. If outliers were detected, the record says so.
- **Same host, same session shape for comparisons.** Primo is a shared
  workstation; a comparison across load conditions is two unrelated
  samples. If the host was loaded, that is part of the record.
- **Non-deterministic workloads stay non-deterministic.** Hyperfine
  makes variance visible; it does not cure it. A wide σ is a finding
  about the workload, recorded as such.

## Re-validating the wrapper (positive controls)

From the skill dir, on primo (seat binary as `HYPERFINE_BIN`):

```sh
export HYPERFINE_BIN=/nix/store/h16jxqm3hiq60zk32dgngscmkv5dj14k-hyperfine-2.0.0/bin/hyperfine
scripts/hf-bench.sh control-sleep /tmp/hfctl -- sleep 0.5   # must exit 0; wall mean ≈0.501 s
scripts/hf-bench.sh control-fail  /tmp/hfctl -- false      # must exit 1; JSON empty
```

Both controls ran at adoption (2026-12-06): sleep measured
0.5009 s ± 0.0001 (n=10); `false` failed the bench in the first
warmup run with hyperfine's explicit error and no timing.

## Placement (Bloch law)

Hyperfine is pure mechanism — a content-blind measurement tool. The
binary, the wrapper, and this convention are shared-layer and cross
freely. Benchmark *results* stay in the records of the side that
produced them, as all lane records do.

## Provenance

Adopted 2026-12-06 under the repo-review batch-3 ADOPT verdict for
sharkdp/hyperfine (`~/workspace/repo-review-20261206/REPORT-BATCH3.md`
§2), Owner-commissioned the same day (walk 7). Lane record:
`~/workspace/hyperfine-adoption-20261206/RECORD.md` — pin evidence,
proof run, controls.

## Guardrails

- Preconditions: the command being measured is named exactly (name, outdir, full command line), and the seat is the pinned primo install — a timing taken anywhere else is not this convention's evidence.
- Forbidden: citing a single-sample `time` reading, a run without warmup, or fewer than 10 runs as gate evidence; editing the wrapper to make a number look better.
- Stop conditions: the positive controls fail (control-sleep's mean is not ≈0.501 s, or control-fail does not exit 1 with empty JSON) — the wrapper is re-validated before any measurement is cited.
- Owner-escalation acts: changing the pinned hyperfine version or the seat is a pin change proposed on the record, not a local substitution.

## Outputs

- Artefacts: the hyperfine JSON export (per-run timings and peak memory) for the named run, and the compliant citation in the citing lane's record.
- Homes: the caller-named OUTDIR for the run artefacts; the citation lives in the record that uses the number as gate evidence.
- Formats: hyperfine's JSON export; the citation in the exact shape this skill names (command, warmup, run count, mean/dispersion, peak memory).
- Verification: the positive controls pass in the same session (control-sleep ≈0.501 s, control-fail exit 1 with empty JSON); a number without its control run is UNVERIFIED.
- Failure output: the failed control or the missing export named — never a timing cited from a run whose controls were not run.

