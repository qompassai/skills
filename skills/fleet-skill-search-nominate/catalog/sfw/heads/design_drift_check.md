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

- full text: ~/workspace/custom-skills/design-drift-check/SKILL.md (~1466 est. tokens)
- checker/.gitignore — 8 bytes
- checker/Cargo.lock — 162 bytes
- checker/Cargo.toml — 585 bytes
- checker/RECORD.md — 9428 bytes
- checker/fixture/fail/dd01/DESIGN.md — 858 bytes
- checker/fixture/fail/dd01/app.css — 39 bytes
- checker/fixture/fail/dd02/DESIGN.md — 858 bytes
- checker/fixture/fail/dd02/app.css — 34 bytes
- checker/fixture/fail/dd03/DESIGN.md — 858 bytes
- checker/fixture/fail/dd03/index.html — 153 bytes
- checker/fixture/fail/dd04/DESIGN.md — 310 bytes
- checker/fixture/fail/dd04/tokens.css — 65 bytes
- checker/fixture/fail/dd05/DESIGN.md — 312 bytes
- checker/fixture/fail/dd05/app.css — 51 bytes
- checker/fixture/fail/dd05/tokens.css — 66 bytes
- checker/fixture/fail/dd06/DESIGN.md — 858 bytes
- checker/fixture/fail/dd06/app.css — 42 bytes
- checker/fixture/fail/dd07/DESIGN.md — 858 bytes
- checker/fixture/fail/dd07/app.css — 33 bytes
- checker/fixture/fail/dd08/DESIGN.md — 858 bytes
- checker/fixture/fail/dd08/app.css — 124 bytes
- checker/fixture/fail/dd08/catalogue.css — 126 bytes
- checker/fixture/fail/dd08/catalogue.slint — 151 bytes
- checker/fixture/fail/dd08/screen.slint — 197 bytes
- checker/fixture/fail/dd09/DESIGN.md — 858 bytes
- checker/fixture/fail/dd09/app.css — 130 bytes
- checker/fixture/fail/dd09/screen.slint — 84 bytes
- checker/fixture/fail/dd10/DESIGN.md — 858 bytes
- checker/fixture/fail/dd10/screen.slint — 88 bytes
- checker/fixture/fail/dd11/DESIGN.md — 858 bytes
- checker/fixture/fail/dd11/cards.css — 328 bytes
- checker/fixture/fail/dd11/tokens.css — 66 bytes
- checker/fixture/fail/dd12/DESIGN.md — 858 bytes
- checker/fixture/fail/dd12/app.css — 29 bytes
- checker/fixture/fail/dd13/DESIGN.md — 858 bytes
- checker/fixture/fail/dd13/app.css — 42 bytes
- checker/fixture/fail/p01/DESIGN.md — 884 bytes
- checker/fixture/fail/p01/host.rs — 91 bytes
- checker/fixture/fail/p02/DESIGN.md — 856 bytes
- checker/fixture/fail/p02/host.rs — 44 bytes
- checker/fixture/kept/DESIGN.md — 935 bytes
- checker/fixture/kept/app.css — 224 bytes
- checker/fixture/kept/tokens.css — 167 bytes
- checker/fixture/noplatform/DESIGN.md — 675 bytes
- checker/fixture/noplatform/app.css — 67 bytes
- checker/fixture/pass/DESIGN.md — 889 bytes
- checker/fixture/pass/app.css — 234 bytes
- checker/fixture/pass/host.rs — 337 bytes
- checker/fixture/pass/screen.slint — 455 bytes
- checker/fixture/pass/theme.slint — 304 bytes
- checker/fixture/pass/tokens.css — 167 bytes
- checker/registry.tsv — 2322 bytes
- checker/rust-toolchain.toml — 98 bytes
- checker/src/lib.rs — 7920 bytes
- checker/src/lock.rs — 12247 bytes
- checker/src/main.rs — 5502 bytes
- checker/src/registry.rs — 3950 bytes
- checker/src/report.rs — 3093 bytes
- checker/src/scan.rs — 45285 bytes
- checker/src/tokens.rs — 12125 bytes
- checker/tests/adversarial.rs — 12763 bytes
- checker/tests/validation.rs — 7711 bytes
- references/finding-tiers.md — 1071 bytes
- references/signature-starter.md — 2430 bytes
