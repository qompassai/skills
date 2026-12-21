# Documented basis

Primary sources the procedure in `SKILL.md` rests on, as recorded in the
skill's own text. `SKILL.md` itself prints no external URLs; the one
external source is recorded in the skill's `PROVENANCE.md`.

## External sources

- **affaan-m/ECC `rust-testing`** (MIT) — the test-kind taxonomy
  (unit / integration / async / property-based / mocking / coverage /
  TDD) that this skill clean-room adapted: concepts rewritten, project
  rules substituted, no source text copied beyond test-kind names.
  The full provenance record, including the listing the source was read
  from and the licence check, is `PROVENANCE.md` in the skill root.
  Where that skill and project law differ — the user's 50/50
  validation/adversarial split, gate provenance — project law governs,
  per `SKILL.md`.

## Internal basis (named in `SKILL.md`)

- `dev-rust-tiger-style-apply-tiger-style` — the clippy gate the checked
  procedure runs alongside `cargo test --locked`.
- `dev-rust-axum-work-on` — the oneshot route for testing framework
  surfaces headlessly through the real router/handler, cited in the
  mocking rule.
- The project benchmark discipline (`hyperfine-benchmark` /
  `local-edge-llm-benchmark-*`): benchmarks are measured in a bench run
  (Criterion/hyperfine) and judged from recorded runs, never asserted
  inside `cargo test`.
- Tooling the procedure names: `proptest` (or `quickcheck`) for
  property-based tests, `insta` for snapshot tests, `#[tokio::test]`
  on the real runtime for async tests, and the theodolite zero-error
  diagnostics gate plus the `muse.skill_search` discoverability gate
  in the skill's Gate list.
