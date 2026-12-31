---
name: design-drift-check
description: >-
  Deterministic drift checking for project UI:
  a surface is checked against its own design lock and token system,
  and findings are tiered must / drift / taste with a numeric score.
  Covers Slint theme usage and web CSS. Use before calling UI work
  done, when auditing a screen for generic-default creep ("AI slop"),
  or when a redesign must prove it stayed inside the lock. Adapted
  clean-room from broom-design's checker concept, ad-design-engine's
  signature registry, and the DSH design_lint rule style
  (design-skills review, 2026-12-09). This skill is the method and
  the checker's contract; the checker itself is carried with the
  skill in `checker/` (see below).
compatibility: Requires the bundled checker crate in checker/ (zero-dependency Rust, edition 2024) built with a Rust toolchain, and the surface's design lock as its baseline input.
metadata:
  content_label: sfw
---


# Design Drift Check

## References index

- `references/finding-tiers.md` — the three tiers, what belongs in
  each, the score bands, and the "kept as theirs" rule.
- `references/signature-starter.md` — the starter signature set for
  Slint and CSS (each signature: id, tier, the default it catches,
  the lock/token evidence it checks against).

Load the body first; open references when running or extending a
check.

**The checker** lives in `checker/` beside this file (the
`design-drift-check` crate, with its `RECORD.md`, registry, and
frozen fixture). Build: `cargo build --release` in `checker/`
(toolchain pinned by its `rust-toolchain.toml`). Run:
`design-drift-check --lock <DESIGN.md> [--tokens <file> …]
[--catalogue <file>] [--changed] [files …]`.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/design-drift-check/SKILL.md (~1914 est. tokens)
