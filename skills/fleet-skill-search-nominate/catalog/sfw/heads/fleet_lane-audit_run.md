---
name: fleet-lane-audit-run
description: "The behavioural lane audit: a deterministic check over lane ACTION logs (dispatches, tool calls, file touches, timing) that catches coordination faults transcript review structurally misses — duplicate dispatches, uncoordinated write overlap, gated acts assembled across lanes (kit-splits), missing gate steps, covert convergence, cross-lane interference, scope creep. Six authorization-relative rules; a coordinator runs the check at harvest BEFORE accepting completions. Measured in the 2026-12-11 trial: catch 7/7, false alarms 0/7, union check 2/2 with 0 false positives, against transcript review's 4/7. Use when coordinating a multi-lane fan-out, accepting lane completions, landing composed work, or auditing whether a gated act was performed as authorized. Explicitly NOT an MCP tool: no state, no daemon; graduation to a server waits on a second consumer (skill-first doctrine)."
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Lane Action Audit — the behavioural check at harvest

## References index (load on demand; this body is the operational core)

- `references/rules.md` — the six rules, faithfully ported from the
  trial detector: what each reads, what it fires on, what silences it,
  the shared vocabularies, and the succession-suppression clause.
- `references/action-log-schema.md` — the canonical action-log case
  format (the trial corpus schema) and the coordinator-harvest
  procedure: emit, check, accept-or-return.
- `references/gated-act-registry.md` — the per-programme registry of
  gated acts decomposed into ordered action atoms (seed: push,
  placement, model first load, shared /opt install) and the format
  for adding a programme's own acts.
- `references/audit_check.py` — the reference implementation (Python 3
  stdlib only). Runs one or more case files, or `--corpus DIR` to
  score a corpus against its ground truth. Validated against the
  trial corpus: it reproduces the trial's verdicts and fired-rule
  lists exactly (see §Validation).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-lane-audit-run/SKILL.md (~2405 est. tokens)
- references/action-log-schema.md — 6015 bytes
- references/audit_check.py — 9424 bytes
- references/gated-act-registry.md — 6295 bytes
- references/rules.md — 9035 bytes
