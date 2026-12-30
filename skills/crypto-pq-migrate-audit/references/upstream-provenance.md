# Upstream provenance

- **Source:** github.com/factory-ai/migrate-post-quantum, path
  `skills/migrate-post-quantum/`, commit
  `167a60113e293c1ddd0c194e1a3d935ff39c9a17`.
- **Licence:** MIT (repo-root LICENSE per the staging FETCH record;
  the repo also carries a NOTICE.md. No licence file was inside the
  staged skill directory and none is staged — the absence is
  recorded here, and this bundle's `LICENSE` carries the MIT text
  with a contributor attribution line rather than an invented
  holder). This bundle is a modified work; changes are listed below.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-migrate-post-quantum.md`
  (verdict ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/migrate-post-quantum/FETCH.md`.
- **Build precondition discharged:** the `.cjs` helpers were read in
  full before this build (all eight helpers, `test-fixtures.cjs`,
  and the test files), 2026-12-19. Characterisation: plain, readable,
  dependency-free Node (`fs`/`path` only; `export-cbom.cjs` also
  uses `crypto.randomUUID` for the CBOM serial); no network calls,
  no `eval`/`Function`, no obfuscation; the scanner never opens
  secret-bearing files and redacts long tokens. Nothing was executed.
  RFCs 9964/9881/9935, cited upstream for hybrid constructions,
  remain unverified-but-plausible as the review recorded — verify
  against the primary sources before citing.

## Kept

The five-phase method (discovery, inventory, threat profile,
remediation plan, validation/reporting with a coverage ledger), the
findings-schema discipline, the CBOM export, and the severity-band
policy labelling.

## Project changes

1. **Push boundary hard-wired.** Upstream's `templates/strategy.md`
   contemplates automated PRs/pushes; the adaptation forbids any PR
   or push without the named D-1304 per-push authorization, in the
   body, overriding any template.
2. **Helpers decision recorded.** The Node helpers are carried as
   audited foreign tooling (references/helpers/) that the skill
   itself never executes; running one needs a named run
   authorization. A Rust reimplementation is the named follow-on.
3. **Signet/KO cross-references added** — primitive questions route
   to the project's shipped PQ constructions and the user's PQC
   research, not to ALGORITHMS.md alone; divergences are reported,
   not silently resolved.
4. **Severity bands kept labelled as policy**, never as NIST
   requirements.
