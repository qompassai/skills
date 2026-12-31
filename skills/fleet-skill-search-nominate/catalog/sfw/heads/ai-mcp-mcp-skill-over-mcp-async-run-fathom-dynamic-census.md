---
name: ai-mcp-mcp-skill-over-mcp-async-run-fathom-dynamic-census
description: >-
  Run fathom's dynamic census over a core file: the scripted plain-gdb
  lane (dyn_census.py driver + fathom-dyn.sh wrapper on primo) that
  censuses a core's regions and searches declared patterns, emitting
  fathom-dyn-census 1 JSON where NT_FILE is the mapping truth and
  PT_LOAD is the content truth, elided regions are first-class, and
  every hit is stamped via core or backing-file. Also covers the
  live route: the watchpoint family (watch_set / watch_hits /
  watch_clear) over a seat session, via the fathom_watch_agent
  ptrace helper. Use when a core file needs a dynamic census for
  fathom RE work, when setting up or re-running the fathom-dyn
  gate battery, when a live target's address accesses need
  censusing, or when asked about launch/attach routes for a title
  (those are refusals without a per-title user execution ruling).
  Trigger keywords: fathom-dyn, dynamic census, dyn_census.py, core
  file census, NT_FILE, PT_LOAD, elided region, FATHOMDYN-ENV,
  FATHOMDYN-RULING, ptrace_scope, gcore, watch_set.
compatibility: Requires primo with the fathom-dyn lane installed (dyn_census.py driver and fathom-dyn.sh wrapper), plain gdb, and a core file or seat session the task names.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  content_label: sfw
---


# Fathom Dynamic Census — the core-first gdb lane

Fathom's extraction surface is entirely static; this lane is its
one dynamic instrument, built and gated as the fathom-dyn pilot
(2026-12-01). It is a scripted pipeline plus this skill — honestly
not-MCP, no fathom repo code — following the IL2CPP rung's
precedent: a debugger session is stateful, long, and
authorization-gated, none of which fits an MCP tool call.

Sources of record, read before running anything:
`~/workspace/gef-fathom-20261201/PILOT-RECORD.md` (what shipped,
its gates, its remainders) and
`~/workspace/gef-fathom-20261201/DETERMINATION.md` (why plain gdb,
the authorization matrix, the environment landmines). Where this
skill and those records disagree, the records win.

## Home and shape (primo)

`~/.local/share/pax/fathom-dyn-20261201/`

- `fathom-dyn.sh` — the wrapper: env-discipline layer 1, hashes
  the driver, invokes `gdb -nx -batch`.
- `dyn_census.py` — the driver (gdb Python): env assert, core
  parse, region census, pattern search, JSON emission.
- `probe.c` / `patterns.json` — the project-owned probe target and
  the declared census script (2 planted patterns + 1 negative
  control).
- `check_census.py` — the independent ground-truth checker
  (binutils readelf + a second address derivation; shares no code
  with the driver).
- `run-gates.sh` — the gate battery: build → gcore → refusal
  controls → twin census runs → checker.
- `evidence/` — probe binary, cores, census JSON (+ twin), gate
  logs.

Run the lane through the wrapper, never by invoking the driver
under a hand-rolled gdb command — the wrapper is half the
environment discipline.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-run-fathom-dynamic-census/SKILL.md (~3579 est. tokens)
