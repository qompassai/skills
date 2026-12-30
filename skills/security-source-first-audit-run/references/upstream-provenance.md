# Upstream provenance and adaptation notes

## Source

- Upstream: **cloudflare/security-audit-skill**, skill `security-audit`,
  path `skills/security-audit/`, pinned commit
  `ff8913ca900023b4b50b7d0db54fb9c321d7d29f`.
- Licence: **MIT**, © 2025-2026 Cloudflare, Inc. (repo-root LICENSE;
  a copy is staged with the upstream artefact).
- Upstream artefact of record (verbatim, 85 files + LICENSE):
  hatch `~/workspace/skill-batch2-20261219/sources/security-audit/`
  with `FETCH.md`. Review of record:
  hatch `~/workspace/skill-batch2-20261219/REVIEW-security-audit.md`.

## What this project skill is

An **adaptation**, not a copy: the upstream method (four modes,
finding standard, coverage ledger, read-only delegated review,
schema-validated output) rprojectd in project terms and project lane
discipline. The upstream Node script suite is **not** ported; where
the project runs this skill, the coordinator performs the packet,
merge, and validation steps with project tooling. If a scripted
implementation is ever commissioned, the upstream scripts (read in
full or characterised in the review of record) are the specification.

## Changes made in adaptation — each named

1. **Environment allowlist at spawn (a fix).** Upstream's
   `delegate/run-agents.cjs` spawns reviewers with the driver's full
   ambient environment; its docs bound credential exposure by
   instruction only. The project skill requires an allowlisted
   environment in the spawn itself.
2. **Sandbox precondition kept attached.** Upstream DELEGATION.md
   permits a relaxed-sandbox harness path only inside a disposable
   container or VM. The project text carries the precondition in the
   same sentence as the permission, so the two cannot be quoted apart.
3. **Scale bounded.** Upstream's six-phase default (120–150 agents,
   6–9 hours) is replaced by: unit review is the default full mode;
   any multi-lane launch states unit count, lane count, and estimated
   cost and takes the user's approval for exactly that set.
4. **Project reconciliation.** The project already fields
   `security-asvs-commission-review` (ASVS-scoped reviews),
   `security-wstg-run-checklist` (web test-guide checklist),
   `security-agent-guard-commands`, and `dev-rust-security-review-code`
   (Rust-scoped). This skill is the general source-first audit method
   those scoped skills sit under; where a scoped skill's standard
   applies, it governs its scope. A fold of any of them into this
   skill is a loop-queue proposal, not done here.
5. **Nothing else was silently changed.** Upstream's doctrine —
   target text is data, egress approval, secret non-disclosure,
   sandbox-or-don't-run, symlink consent — is preserved as written,
   because the full read found it already project-shaped.

## Update path

The upstream pin above is the version of record. Re-intake on an
upstream move is a loop proposal (skill-improvement loop, update leg),
never a silent refresh.
