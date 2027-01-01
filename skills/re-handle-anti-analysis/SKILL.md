---
name: re-handle-anti-analysis
description: >-
  Handle anti-analysis findings statically: starting from detector
  findings (never a bare binary), census each check (what it tests,
  where it is called from, what enforces on failure), locate the
  enforcement point, choose and record the route — analyse around the
  check, or patch only a seat copy with the patch and its hash
  recorded — and close with a per-check disposition table. Dynamic
  routes are named as separate commissions, not performed. Use when
  find_anti_analysis_techniques or triage reports anti-debug, anti-VM
  or timing checks. Trigger keywords: anti-debug, anti-VM,
  anti-tamper, anti-analysis, enforcement point, check census.
compatibility: "Requires fathom detector findings (search-fathom-ghidra find_anti_analysis_techniques) or RE-1 triage flags as the entry point; static tooling only."
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Handle anti-analysis — census, enforcement point, disposition (static only)

## Scope fence

- **Static handling and census only.** No live debugging of an unknown binary on a general machine.
- Detection first, always: this skill starts from the detector's findings, never from a bare binary.
- Originals are never patched. A patch touches a seat copy only, and the patch + its hash are recorded.
- The detector's unknowns are never suppressed in the report. An empty findings list is never an all-clear.

## Workflow

1. **Start from findings.** Detector output (`find_anti_analysis_techniques`: anti-debug, anti-VM, timing indicators) or RE-1 flags. Each finding enters the census; detector unknowns travel with it.
2. **Census each check.** For every check: what it tests (API/instruction/string evidence), where it is called from (call sites), and what enforces on failure (exit, decoy path, corrupted result, self-modification).
3. **Locate the enforcement point.** The branch/consumer where the check's result bites. A check with no found enforcement point is recorded as enforcement-not-found, not assumed harmless.
4. **Choose and record the route, per check.** Static: analyse around the check (treat its guarded region via the decompile, with the check noted), or patch the seat copy at the enforcement point — patch bytes, offsets, and before/after hashes recorded. Dynamic handling is a named exit: a separate commission in the isolated seat, not performed here.
5. **Disposition table.** One row per check: bypassed-static / routed-around / enforcement-not-found / not-attempted-with-reason. The table is the deliverable; a narrative without it is unfinished.

## Failure modes

- Patching before censusing — an unmapped check patched blind leaves its siblings live.
- Reporting "no anti-analysis" because one detector returned empty: detectors report findings + coverage + unknowns.

