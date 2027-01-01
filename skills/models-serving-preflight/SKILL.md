---
name: models-serving-preflight
description: "Baseline validity for engine/model/serving comparisons: before any comparison battery runs, the baseline arm's binary identity, GPU residency on the named device, backend log evidence, and throughput floor are proven in the same run, and the run writes a terminal VALID/INVALID verdict artefact (serve-verdict/1). Ships serve_gate, a zero-dependency Rust checker that adjudicates a run's verdict artefact against its brief's declared floors (serve-gate/1 manifest). Use when commissioning, running, or reporting any brokered GPU engine/model comparison smoke or battery (llama.cpp vs SGLang, GGUF quant comparisons, serving-stack evaluations), when a smoke's numbers are about to be reported, or when a previous run's validity is in question. Explicitly NOT an MCP tool: no state, no enforcement daemon."
license: Apache-2.0
compatibility: Requires the skill's own serve_gate Rust checker (cargo at the rust-toolchain.toml pin) and, for the runs it adjudicates, a brokered primo GPU seat with the baseline engine binary and its backend log present; verdicts from any other host are not this skill's artefacts.
metadata:
  domain: research-and-evaluation
---

# Serve Preflight — baseline validity for serving comparisons

One job: make a comparison run's numbers *claimable*. A comparison
is evidence about the baseline it measured; if the baseline was
the wrong binary, was not resident on the named GPU, or was
crawling at a fraction of its healthy rate, the numbers are
artefacts of the accident, not results — and in the incident this
skill was born from, nothing in the harness said so.

Origin: the SGLang collection evaluation smoke (2026-12-08/09). Its
llama arm ran a non-incumbent binary (`/usr/bin/llama-server`
instead of rose's bundled build), held 4,023 MiB on the GPU for a
9 GB full-offload launch, generated at 0.34–0.55 tok/s in a healthy
memory window, and its second run died mid-battery leaving no
artefact at all — the record read "re-run armed" for a run that
had already happened and died. Determination + rulings:
`records/` (§8); artefact
formats: `records/`.

## The rule

> **Baseline validity (standing rule, 2026-12-09).** No
> engine, model, or serving comparison number is reportable
> unless the baseline arm's validity is proven in the same
> run: (1) the baseline binary is the incumbent ,
> proven by path + sha256 + version string in the run report
> — a hardcoded path is a claim, not a proof; (2) after
> health, the server's weights are proven resident on the
> named device — per-pid GPU memory at or above the brief's
> residency floor, on the GPU whose name/UUID the brief
> declares; enumeration evidence (`CUDA_VISIBLE_DEVICES`
> accepted, `--list-devices` output) is not residency proof;
> (3) the server log shows the intended backend's device
> initialisation and no fallback backend — absence of
> positive evidence fails; (4) a fixed probe prompt clears
> the brief's throughput floor before the first battery
> case; (5) the run writes a terminal verdict artefact —
> no verdict artefact means the run is INVALID, never
> "armed" or "pending", and its numbers are artefact
> evidence only. A failed preflight aborts the arm in
> minutes and is a recorded result, not a retry reason.

## The preflight, mechanically

The harness (driver) performs, in order, before the first
battery case:

1. **Identity (P-1).** Hash the binary about to be launched;
   refuse unless path + sha256 match the brief-declared
   incumbent (or the brief names a deliberate alternate).
   Record path + sha256 + version string in the report.
2. **Residency (P-2).** After health, sum the server process
   tree's per-pid GPU memory **on the declared device** (pid →
   GPU-UUID mapping, never magnitude alone). Below the brief's
   floor (default: model bytes × 0.85) aborts the arm with the
   measured numbers recorded.
3. **Log scan (P-3).** The server log must contain the intended
   backend's device-init evidence and no fallback indicator.
   Pattern sets are versioned data beside the driver; a miss on
   a known-good server is a defect in the set, reported as such.
4. **Throughput floor (P-4).** One fixed probe generation
   (temp 0, 64 tokens) must clear the brief's floor (default
   10 tok/s for the 14B class on the A6000) before the battery;
   battery calls run under the brief's per-case timeout
   (default ~120 s, never the old silent 600 s).
5. **Sentinel (P-5).** `run-state-<engine>.json`
   (`serve-run-state/1`) at launch, updated per phase;
   `verdict-<engine>.json` (`serve-verdict/1`) on **every** exit
   path. A stale RUNNING state with a dead driver pid is closed
   INVALID/`interrupted` by the next launch. Retry launchers
   may auto-retry only contention-class invalidity.

## serve_gate — the claim gate

The in-driver checks abort a bad run; `serve_gate` stops its
numbers being *reported*. It adjudicates a run's verdict
artefact against the brief's `serve-gate/1` manifest (declared
incumbent path + sha256, device name + UUID, residency and
throughput floors, verdict file) and prints `serve-gate: PASS`
or `FAIL` with the measured numbers per check. Binary:
`serve_gate` in this skill's crate (zero-dependency Rust;
`cargo build --release` here). Usage:

```
serve_gate <MANIFEST> [--out <VERDICT_PATH>]
serve_gate --defaults
```

Exit codes: 0 PASS, 1 FAIL (a missing verdict artefact is a
FAIL, never a load error), 2 usage/manifest load error.

**Standing rule (P-7): no brokered GPU engine/model comparison
battery without a passed serve_gate preflight on file; the
broker admission packet names the verdict record.** The
drop-in brief clause is `BRIEF-CLAUSE.md` beside this file.

## Retry launchers (P-9)

Broker retry launchers for GPU work carry: a wall-clock cap in
addition to the attempt cap; a terminal STATUS line on every
exit path (`STATUS: DONE — …` / `STATUS: DOWN — <reason>`, the
`job-guards-apply` Rule T shape); and an escalation note in the
seat log after ~100 refusals, so a silent refusal storm is a
reported event. Auto-retry is limited to contention-class
outcomes (broker rc=3 admission refusal; rc=4 memory-guard stop
per the broker summary). An INVALID verdict of any other class
stops the launcher: it is a result, not a retry reason.

## Sibling relationships

- `model-route-pin` — the pin doctrine ("config is a
  claim; only a response is proof") is this rule's shape; the
  ladder governs *which model* served, this skill governs
  whether a *comparison baseline* was valid.
- `job-guards-apply` — Rule T terminal STATUS is the launcher
  discipline P-9 applies to broker retry loops.
- `pool_gate` — the sibling claim gate for selection/rerank
  experiments (candidate pools); serve_gate is its serve-side
  counterpart, deliberately a separate checker: the grammars
  do not stretch.

## Guardrails

- Preconditions: the brief declares its floors before the run, the baseline arm is the arm under test (binary identity proven in the same run), and the verdict artefact's home is named before any number is reported.
- Forbidden: reporting a comparison whose baseline validity was not proven in the same run; treating serve_gate as an enforcement daemon or an MCP tool — it is a checker over artefacts; softening a declared floor after seeing the run's numbers.
- Stop conditions: binary identity, GPU residency, or backend-log evidence disagrees with the brief, or throughput falls below the declared floor — the run's verdict is INVALID and the invalid verdict is the report.
- user-escalation: none in the ordinary run — a serving or engine decision the verdict feeds is the commissioning task's ruling, taken on the verdict artefact.

## Outputs

- Artefacts: one serve-verdict/1 verdict artefact per run, adjudicated by serve_gate against the run brief's declared floors (serve-gate/1 manifest form).
- Homes: the verdict artefact lives with the run's own record, named before the run starts; comparison numbers are reported only alongside it.
- Formats: the structured verdict artefact is the contract — prose summaries quote it, never replace it.
- Verification: serve_gate's VALID/INVALID adjudication over the artefact, with binary identity, GPU residency, and backend-log evidence checked in the same run.
- Failure output: an INVALID verdict artefact with the failed leg named — never a numbers-only report with the validity question left open.
