---
name: game-re-run-cleanroom
description: >-
  Run a clean-room rebuild as a specifier/porter split: a
  source-visible specifier writes a neutral behaviour contract and
  keeps its evidence in a separate ledger, and a source-blind porter
  implements from an allow-listed, hash-manifested packet in a fresh
  lane — so project rebuilds of studied behaviour are independent
  implementations, not transcriptions. Use when clean-room building
  a game system, mechanic, format reader, or behaviour slice for the
  corpus end-state, or when a rebuild's independence is questioned.
  Trigger keywords: clean-room, clean room, specifier, porter,
  behaviour contract, behavior contract, source-blind, packet,
  independent reimplementation.
metadata:
  content_label: sfw
  category: re-extraction
---


# Clean-Room Rebuilds — the specifier/porter split

The project's corpus end-state is a clean-room build of each studied
title with fleet-general tools. "Clean-room" is a working method,
not a label a lane pins on itself afterwards: two roles with
different inputs, a contract between them, and a verifier who
compares behaviour without leaking source. This skill is that
method, in project lane terms.

## The roles

- **Specifier** (source-visible). Studies the original — shipped
  binaries and data, census and extraction output, seat runs — and
  writes a **behaviour contract**: what the behaviour does, from the
  caller's view. Source addresses, traces, and the reasoning trail go
  in a separate **evidence ledger**. The specifier writes no
  implementation code.
- **Porter** (source-blind). Receives only the packet (below) in a
  **fresh lane** and implements the contract in project tooling. The
  porter never sees the original, the extraction tree, or the
  evidence ledger during the build.
- **Verifier**. Compares the porter's observable results against the
  contract — and against the original where a measurement route
  exists (`game-re-verify-tiers`). Reports failing inputs and values
  only, never source-derived explanations: an explanation that quotes
  the original's internals would contaminate the porter's next round.
- **Lander**. Records provenance, the contract revision built, the
  verification result and its limits. In project terms the lander is
  the coordinator who seals the record; only the lander lands.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-run-cleanroom/SKILL.md (~1540 est. tokens)
