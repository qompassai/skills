---
name: crypto-pq-migrate-audit
license: MIT
description: Audit a codebase or estate for post-quantum migration readiness — discover cryptographic usage, inventory it as findings and a CBOM, score it against a threat profile, and plan remediation toward hybrid and PQ algorithms. Use when a PQ migration is commissioned, when a system's quantum exposure is asked about, or when remediation work needs an auditable findings base. Remediation never opens a PR or pushes without the named per-push authorization, whatever any strategy template says.
compatibility: Requires read access to the target codebase or estate, the findings schema and the estate threat profile; the audited foreign helper tooling is used only in its recorded, sandboxed form.
metadata:
  domain: research-and-evaluation
  content_label: cryptography
---

# Post-quantum migration audit (estate)

Adapted for the estate from `migrate-post-quantum` in
factory-ai/migrate-post-quantum @ 167a6011 (MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md).
The upstream phase discipline (discovery → inventory → threat
profile → remediation plan → validation) is kept; the estate changes
are the push boundary, the helpers' status, and the signet/KO
cross-references.

## The audit loop

1. **Discovery.** Scan the target for cryptographic usage — key
   exchange, signatures, encryption, hashing, randomness, certificate
   and protocol configuration — across code, dependencies and
   infrastructure definitions. The scanner never opens secret-bearing
   files and redacts long token-shaped strings in its output; a scan
   that prints a secret has failed, whatever else it found.
2. **Inventory.** Findings are structured records (algorithm, usage
   site, key size / parameters, data lifetime, exposure), validated
   against the findings schema, merged across scan passes, and
   exportable as a CBOM (CycloneDX bill of materials for crypto).
3. **Threat profile.** Each finding is scored against the estate's
   threat profile — data confidentiality lifetime vs the harvest-now-
   decrypt-later window, signature validity horizon, and the
   estate's severity bands. **The bands are estate policy, not NIST
   requirements** — upstream labelled them as bands of the method;
   keep that labelling verbatim wherever they are quoted. A band is
   never cited as a compliance obligation.
4. **Remediation plan.** Per finding: the target construction
   (hybrid first where the estate doctrine prefers it), the change
   site, the verification step. The plan is a document; executing it
   is separate work under the boundary below.
5. **Validation and reporting.** Coverage is ledgered — what was
   scanned, what was excluded and why — and the report carries the
   ledger, the findings, and the residual line (unscanned surface,
   unverifiable vendor claims).

Phase detail is distilled in
[references/pq-migration-phases.md](references/pq-migration-phases.md).

## The push boundary (hard-wired, no template overrides it)

Remediation under this skill **never opens a pull request and never
pushes** without the named per-push authorization (D-1304) naming
the exact files and content — whatever the upstream strategy
template (`templates/strategy.md`) or any plan document says about
automated PRs. Inside an authorization window, pushes are itemised
like all window work. A plan that assumes push authority it does not
have is defective and is rewritten to stop at the plan.

## The helpers — audited foreign tooling

The upstream Node helpers (`scan-crypto.cjs`, `merge-findings.cjs`,
`validate-findings.cjs`, `validate-coverage-ledger.cjs`,
`apply-threat-profile.cjs`, `apply-verification.cjs`,
`export-cbom.cjs`, `pqm-lib.cjs`) are carried in
[references/helpers/](references/helpers/) as **audited foreign
tooling**. At adaptation time every helper and its tests were read
in full by the building lane: plain, dependency-free Node
(`fs`/`path` only; `export-cbom` also uses `crypto.randomUUID` for
the CBOM serial), no network calls, no `eval`/`Function`, no
obfuscation; the scanner skips secret-bearing files and redacts
long tokens.

Status, stated plainly: the helpers are **reference implementations
of record for the audit's mechanics. This skill does not execute
them.** Running one is a separate act under a named run
authorization, in the open, on a named target. A Rust
reimplementation on estate tooling is the named follow-on; until it
lands, an audit run either uses the helpers under that authorization
or does the mechanics by hand — it never quietly executes them as
part of "following the skill".

## Estate cross-references

- **Signet** is the estate's public PQ crypto (X25519 + ML-KEM-768
  hybrid, signetd). Primitive-level questions — which hybrid, which
  parameter set, what the estate already ships — route to signet's
  record and to the Owner's PQC research (qompassai/KO, the 24-KEM
  benchmark work), not to ALGORITHMS.md alone. Where upstream's
  algorithm guidance and signet's shipped constructions differ, the
  difference is reported, not silently resolved.
- **Algorithm facts** are verified against primary sources (FIPS
  203/204/205, the cited RFCs) before they are quoted in a report.
  Upstream cites RFCs 9964/9881/9935 for hybrid constructions; at
  adaptation time these were recorded as unverified-but-plausible —
  verify before citing them as authority.

## Guardrails

- Preconditions: the target and its threat profile are named before discovery runs, and the scanner never opens secret-bearing files — a scan that prints a secret has failed, whatever else it found.
- Forbidden: opening a pull request or pushing remediation without the named per-push authorization, whatever any strategy template says — the push boundary is hard-wired and no template overrides it; treating the estate severity bands as NIST requirements; running unaudited foreign tooling outside its recorded form.
- Stop conditions: a scan pass prints a secret-shaped string unredacted, a finding cannot be validated against the schema, or scan passes disagree on the same site — stop and name it rather than merging over the disagreement.
- Owner-escalation acts: the per-push authorization, any remediation commission, and the migration's algorithm choices are Owner acts; this skill audits, inventories, scores and plans.

## Outputs

- Artefacts: the audit of record — structured findings (algorithm, usage site, parameters, data lifetime, exposure) validated against the findings schema, the CBOM export, threat-profile scores, and the remediation plan.
- Homes: the calling lane's record home; findings and CBOM travel with the target's own record, never into the scanned tree.
- Formats: findings as schema-validated structured records and the CBOM in CycloneDX form, counts and hashes quoted exactly as the tools returned them.
- Verification: every finding validates against the schema, merged passes reconcile site by site, and the CBOM export matches the findings count before the audit is reported.
- Failure output: the invalid finding or unreconciled pass named with its site — the inventory is reported partial on that point, never complete by assertion.
