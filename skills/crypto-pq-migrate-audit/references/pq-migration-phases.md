# PQ migration phases — distilled (project)

Distilled from the upstream phase documents in
factory-ai/migrate-post-quantum @ 167a6011 (DISCOVERY, INVENTORY,
ORCHESTRATION, REMEDIATION, VALIDATION-AND-REPORTING, WORKLIST,
CODEBASES, DEPENDENCIES, INFRASTRUCTURE, CORPORATE-SYSTEMS,
IDENTITY-AND-SIGNING, VENDORS, ALGORITHMS — MIT). The distillation
keeps the method; vendor and corporate-systems breadth that the
project has no surface for is summarised to its decision content.

## Discovery

- Scan surfaces: application code, dependency manifests and lock
  files, IaC/config, certificate stores' metadata (never key
  material), protocol configuration.
- Pattern base: the upstream `crypto-patterns.json` (carried with
  the helpers) names the algorithm/API patterns per language; extend
  it per project language rather than forking it silently.
- The scanner's hygiene is part of the method: secret-bearing files
  are skipped by name/class, token-shaped strings redacted in
  output.

## Inventory

- One findings record per (usage site, algorithm, parameters) —
  schema-validated, mergeable across passes without duplicates.
- The CBOM export is the inventory's portable form; its serial is a
  fresh UUID per export (the one place the helpers use randomness,
  and the reason is stated here so nobody has to re-derive it).

## Threat profile

- Score on: data lifetime needing confidentiality, signature
  validity horizon, exposure (network-facing vs internal), and
  migration difficulty.
- Severity bands are the method's policy bands. Quote them as
  policy. The project's hardening doctrine (PQ/hybrid preferred at
  design time wherever free; long-lived signatures first) sets the
  project's band thresholds where a target is project-owned.

## Remediation

- Hybrid constructions first where a classical counterpart must keep
  working; pure-PQ where the project controls both ends.
- Identity and signing migrate before bulk encryption where
  signatures are long-lived (certificates, firmware, documents) —
  a signature that must verify in 15 years has the longest horizon
  in the inventory.
- Vendor systems: the questionnaire route (upstream template kept in
  the staging copy) — a vendor's "PQ-ready" claim is recorded as a
  claim, with the evidence asked for named.

## Validation and reporting

- The coverage ledger is a deliverable: scanned, excluded (with
  reason), and unreachable surface are all listed. An audit whose
  ledger hides exclusions overstates its coverage — the report's
  residual line repeats them.
- Verification after remediation re-runs discovery on the changed
  surface and diffs the findings; a remediation that cannot be
  re-scanned is reported as unverified.
