---
name: models-adapters-build
description: >-
  Build closed-form, zero-gradient adapters (the Qwen4 census's most
  reproducible artefact class): capture final hidden states from a locally
  served model, solve detector vectors by ridge regression and compose them
  with per-class token masks into an lm_head LoRA; extract contrast (CAA
  diff-of-means) probe vectors with a permuted-label null shipped inside the
  artefact; construct FP64 Woodbury null-space rank-1 updates that steer one
  behaviour while preserving a named set. Every artefact banks with its
  construction record and is admitted only through a rebuild gate that re-runs
  the construction byte-identically. Zero-dependency Rust CLI (catb). Use when
  a behaviour looks linearly readable from hidden states (language/script
  steering, refusal measurement, feature probing) and a training run would be
  heavier, less reproducible machinery than the effect needs. Refusal-class
  probes are measurement only — no removal-class artefact is built. Explicitly
  NOT an MCP tool: no state, no enforcement, no daemon.
metadata:
  content_label: sfw
---


# Constructed Adapter Toolbench

## Purpose

Some adapters were never trained. The adapter-construction census
(2026-12-08) found the most-liked language-fix artefact on the Qwen4
hub is a closed-form ridge construction — 37 detector vectors solved
on final hidden states, composed with hand-built per-language token
masks into an lm_head-only LoRA, zero gradient steps — and its rank-1
derivatives ship byte-exact rebuild tools. The WSP steering artefact
is the same species (FP64 Woodbury null-space ridge). The most
downloaded steering vectors are diff-of-means extractions whose
author shipped the null controls and reported, honestly, that four
of five axes showed no confirmable effect.

This toolbench is that capability, project-side: three builders, one
capture tool, one rebuild gate. It exists so a constructed adapter
here carries the same evidence standard as the census's best
artefacts — construction record, null control, byte-exact rebuild —
instead of a training log and a hope.

This is a CLI, not a service: it holds no state between runs and
makes no decision a caller could not recompute, so it is a skill —
**explicitly not an MCP tool** (project skill-first doctrine). It is
usable two ways (dual-usability doctrine): an agent drives it
through the construction records it emits and verifies, and a human
drives it by hand through the command sequence below. Both surfaces
are the real surface.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/models-adapters-build/SKILL.md (~2425 est. tokens)
- Cargo.lock — 148 bytes
- Cargo.toml — 385 bytes
- data/languages.json — 15420 bytes
- data/refusal.json — 6775 bytes
- rust-toolchain.toml — 78 bytes
- skill.yaml — 593 bytes
- src/build.rs — 43686 bytes
- src/gguf.rs — 13893 bytes
- src/json.rs — 14357 bytes
- src/lib.rs — 2142 bytes
- src/linalg.rs — 10501 bytes
- src/main.rs — 9518 bytes
- src/probe.rs — 18173 bytes
- src/server.rs — 16673 bytes
- src/sha256.rs — 7028 bytes
- src/store.rs — 15856 bytes
- tests/gates.rs — 13783 bytes
