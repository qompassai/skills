# Sweep scripts — provenance, inputs/outputs, re-run verdict

Promoted 2026-12-20 (Class-2 skill programme, ) from the
2026-12-19 DISTANCE↔tracker reconciliation audit. Each file in
`references/scripts/` is a verbatim copy of the audit script of
record with only a provenance header comment added; the logic is
unchanged (verified line-for-line against the sources at copy
time).

## `scripts/clusters.py` — tier-1 cluster builder

- **Source :** the authoring machine
  `records/`
- **Inputs (hard-coded absolute paths):** the audit's own
  `RECONCILIATION.md` (§§9.1–9.3 tables, parsed as the named-pair
  evidence) and the register
  `records/`.
- **What it does:** unions the variant edges named in §9.2, the
  §9.1 class-A variant lists, and §9.3's within-register variants
  (eight targets read from a hand table in the script) into
  union-find components — tier 1 of the 3-tier census in SKILL.md.
- **Outputs:** the cluster census printed/written beside the audit
  (`clusters.json` in the audit's `s8-application/`).

## `scripts/sweep.py` — tier-2 systematic sweep

- **Source :** the authoring machine
  `records/`
- **Inputs (hard-coded absolute paths):** the same `DISTANCE.tsv`
  (877 keys, post-correction-2 state) and tier 1's `clusters.json`.
- **What it does:** generates candidate pairs by suffix stripping
  over §3's named classes, slugification equality, token-prefix
  relations with suffix-only remainders, and a token-set Jaccard
  ≥ 0.5 sweep, over pairs not already in a named component;
  adjudication (ACCEPT / FLAG / REJECT with reasons) is encoded
  explicitly in the script for that census's candidates.
- **Outputs:** `sweep-results.json` beside the script (in the
  audit tree) — 1,236 candidates: 24 edges accepted, 15 flagged,
  1,197 rejected with reasons logged.

## Re-run verdict: one-shots — do not re-run as-is

These are **one-shot audit scripts, not standing tools**, and this
section does not pretend otherwise:

- Both hard-code the 2026-12-19 audit's absolute paths and the
  register's state at that moment. `DISTANCE.tsv` has since been
  merged under the ratified rules (877 → 741 rows), so tier 1's
  baseline and the sweep's candidate population no longer exist
  as the scripts expect them.
- `sweep.py`'s adjudication is a hand-encoded verdict list for
  that census's 1,236 candidates, not a general rule engine; on
  any other register it would silently mis-adjudicate.
- Their value here is as the **worked machinery **: the
  exact generation and adjudication that produced the accepted
  census (120 clusters / 256 keys / 67 disagreeing), available to
  be read, adapted, and re-derived — pair by pair — when the next
  register reconciliation is commissioned. A future reconciliation
  writes fresh scripts against its own register state, following
  the rules in SKILL.md, and cites these as the precedent
  implementation.
