---
name: crypto-pq-migrate-audit
license: MIT
description: Audit a codebase or project for post-quantum migration readiness — discover cryptographic usage, inventory it as findings and a CBOM, score it against a threat profile, and plan remediation toward hybrid and PQ algorithms. Use when a PQ migration is commissioned, when a system's quantum exposure is asked about, or when remediation work needs an auditable findings base. Remediation never opens a PR or pushes without the named per-push authorization, whatever any strategy template says.
metadata:
---

# Post-quantum migration audit (project)

Adapted for the project from `migrate-post-quantum` in
factory-ai/migrate-post-quantum @ 167a6011 (MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md).
The upstream phase discipline (discovery → inventory → threat
profile → remediation plan → validation) is kept; the project changes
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
3. **Threat profile.** Each finding is scored against the project's
   threat profile — data confidentiality lifetime vs the harvest-now-
   decrypt-later window, signature validity horizon, and the
   project's severity bands. **The bands are project policy, not NIST
   requirements** — upstream labelled them as bands of the method;
   keep that labelling verbatim wherever they are quoted. A band is
   never cited as a compliance obligation.
4. **Remediation plan.** Per finding: the target construction
   (hybrid first where the project doctrine prefers it), the change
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
reimplementation on project tooling is the named follow-on; until it
lands, an audit run either uses the helpers under that authorization
or does the mechanics by hand — it never quietly executes them as
part of "following the skill".

## Project cross-references

- **Signet** is the project's public PQ crypto (X25519 + ML-KEM-768
  hybrid, signetd). Primitive-level questions — which hybrid, which
  parameter set, what the project already ships — route to signet's
  record and to the user's PQC research (qompassai/KO, the 24-KEM
  benchmark work), not to ALGORITHMS.md alone. Where upstream's
  algorithm guidance and signet's shipped constructions differ, the
  difference is reported, not silently resolved.
- **Algorithm facts** are verified against primary sources (FIPS
  203/204/205, the cited RFCs) before they are quoted in a report.
  Upstream cites RFCs 9964/9881/9935 for hybrid constructions; at
  adaptation time these were recorded as unverified-but-plausible —
  verify before citing them as authority.
