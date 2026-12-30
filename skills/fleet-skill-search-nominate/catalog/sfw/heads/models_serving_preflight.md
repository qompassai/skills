---
name: models-serving-preflight
description: "Baseline validity for engine/model/serving comparisons: before any comparison battery runs, the baseline arm's binary identity, GPU residency on the named device, backend log evidence, and throughput floor are proven in the same run, and the run writes a terminal VALID/INVALID verdict artefact (serve-verdict/1). Ships serve_gate, a zero-dependency Rust checker that adjudicates a run's verdict artefact against its brief's declared floors (serve-gate/1 manifest). Use when commissioning, running, or reporting any brokered GPU engine/model comparison smoke or battery (llama.cpp vs SGLang, GGUF quant comparisons, serving-stack evaluations), when a smoke's numbers are about to be reported, or when a previous run's validity is in question. Explicitly NOT an MCP tool: no state, no enforcement daemon."
license: Apache-2.0
metadata:
  content_label: sfw
---


# Serve Preflight — baseline validity for serving comparisons

One job: make a comparison run's numbers *claimable*. A comparison
is evidence about the baseline it measured; if the baseline was
the wrong binary, was not resident on the named GPU, or was
crawling at a fraction of its healthy rate, the numbers are
artefacts of the accident, not results — and in the incident this
skill was born from, nothing in the harness said so.

Origin: the SGLang fleet evaluation smoke (2026-12-08/09). Its
llama arm ran a non-incumbent binary (`/usr/bin/llama-server`
instead of rose's bundled build), held 4,023 MiB on the GPU for a
9 GB full-offload launch, generated at 0.34–0.55 tok/s in a healthy
memory window, and its second run died mid-battery leaving no
artefact at all — the record read "re-run armed" for a run that
had already happened and died. Determination + rulings:
`~/workspace/sglang-fleet-20261208/PREVENTION.md` (§8); artefact
formats: `~/workspace/sglang-fleet-20261208/VERDICT-FORMAT.md`.

## The rule

> **Baseline validity (standing rule, 2026-12-09).** No
> engine, model, or serving comparison number is reportable
> unless the baseline arm's validity is proven in the same
> run: (1) the baseline binary is the incumbent of record,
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


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/models-serving-preflight/SKILL.md (~1660 est. tokens)
- BRIEF-CLAUSE.md — 2068 bytes
- Cargo.lock — 154 bytes
- Cargo.toml — 456 bytes
- rust-toolchain.toml — 98 bytes
- src/gate.rs — 13147 bytes
- src/main.rs — 5140 bytes
- src/manifest.rs — 14213 bytes
- src/sha256.rs — 7835 bytes
- src/verdict.rs — 26905 bytes
- tests/adversarial.rs — 14921 bytes
- tests/validation.rs — 7450 bytes
