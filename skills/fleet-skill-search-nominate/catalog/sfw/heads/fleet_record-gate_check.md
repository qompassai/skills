---
name: fleet-record-gate-check
description: "The record gate: a lane is complete only when its record exists at the brief-named path and carries its gate verdicts. Ships lane_record_check, a zero-dependency Rust checker that classifies an expected record (or a manifest of them) as PRESENT (exists, gate section + verdict tokens, required sections found), MISSING (no file at the path), or HOLLOW (a file exists but records no gate outcome — the silent-completion shape). Use when accepting a lane's completion, writing a consolidated/coordinator accounting, closing out a fan-out, or auditing whether finished work can actually be claimed. Explicitly NOT an MCP tool: no state, no enforcement, no daemon."
metadata:
  content_label: sfw
---


# Lane Record Gate

## Purpose

One job: make a completion *claimable*. A lane's deliverable is not
its artefacts — it is the record at the path its brief named, carrying
the gate verdicts. Artefacts without that record are UNVERIFIED: the
work may be excellent, but nothing it did can be claimed, because the
evidence for its gates exists nowhere.

Born from the TSYOFT schema hunt (2026-12-08): the lane finished, its
artefacts survive in its seat (`usmap.py` + two staged `.usmap`
files), and its commissioned final record was never written — so its
four-class gate decode and corrupted-schema control can never be
claimed, and the programme had to re-derive the position from other
lanes' records (determination of record:
`~/workspace/tsyoft-zen-schema-20261208/DETERMINATION.md` §0). The
hunt was even marked complete in the registry. Nothing mechanical
stood between "the lane ended" and "the lane is done". This checker
is that mechanism.

This is a text-and-trees utility, not a service: it holds no state
and makes no decision a caller could not recompute, so it is a
skill — **explicitly not an MCP tool** (project skill-first doctrine;
the bloch server-side assessment is in the build record,
`~/workspace/lane-record-gate-20261208/RECORD.md` §4).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-record-gate-check/SKILL.md (~1993 est. tokens)
- Cargo.lock — 161 bytes
- Cargo.toml — 427 bytes
- rust-toolchain.toml — 98 bytes
- rustfmt.toml — 66 bytes
- skill.yaml — 546 bytes
- src/lib.rs — 14813 bytes
- src/main.rs — 5606 bytes
- tests/record_gate.rs — 9073 bytes
