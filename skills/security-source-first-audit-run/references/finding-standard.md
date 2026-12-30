# Finding standard and report shape

Distilled from the upstream skill's VALIDATION-AND-REPORTING.md and
report schema (cloudflare/security-audit-skill @ ff8913ca, MIT),
rprojectd in project terms.

## What counts as a finding

All four, or it is a note:

1. **Trust-boundary violation** — a named principal gains (or loses)
   access to a named resource with a named outcome, across a boundary
   the system's own design says should hold.
2. **Source evidence** — file and line, from the target as read in
   this run. No finding rests on memory of the code, on a summary, or
   on another reviewer's say-so without the coordinator reading the
   cited lines before the report ships.
3. **Safe reproduction** — the smallest demonstration that the
   violation is real, using dummy principals, fixtures, and dummy
   secrets. Never probe deployed endpoints, external services, shared
   infrastructure, production identities, other users' data, or live
   control planes. If no safe reproduction exists, the finding says
   why, and its confidence is marked accordingly.
4. **Priority and smallest fix** — priority from exploitability ×
   outcome severity in this target's threat model (not a generic
   score), and the smallest change that closes the violation.

## The coverage ledger

Every file in scope appears exactly once: `reviewed` (by which unit /
pass), or a named gap with a reason (checkout gap, LFS pointer,
oversize, unreadable encoding, out-of-scope ruling). A report whose
ledger does not reconcile to the target's file census is incomplete,
and says so on its face. Gaps are findings about the audit, reported
with the findings.

## Report shape

- **Findings** — one entry per finding: title, boundary, evidence
  (file:line), reproduction, priority, smallest fix.
- **Notes** — observations below the finding bar, labelled as notes.
- **Ledger** — the reconciled coverage account.
- **Residual line** — what was not reviewed (modes not run, classes
  not hunted, files gapped) and the act that would close each.

## Validation before shipping

Findings pass a second check by a reader who did not produce them:
evidence lines re-read, reproduction re-examined, duplicates merged
by defect (same root cause = one finding), and any finding that fails
the standard is demoted to a note or removed — with the demotion
visible in the run record.
