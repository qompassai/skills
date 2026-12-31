---
name: dev-rust-clap-work-on
description: >-
  Work on clap 4.6.10 command-line interfaces in the project shape:
  every CLI follows the core/surface split — a framework-free core
  crate holding the domain service, and a surface crate that alone
  depends on clap, pins clap at =4.6.10 with the derive feature,
  defines the CLI with the documented derive API (Parser struct,
  Subcommand enum), delegates every operation to the core, and is
  exercised headlessly in-process through CommandFactory's
  debug_assert() checks and Parser::try_parse_from argument vectors.
  Covers the derive API surface, the Error/ErrorKind model, the
  feature graph, and the checked procedures for creating a CLI tool
  from the ardor scaffold / wannier cell, adding a subcommand, and
  upgrading the pinned version. Use when writing or reviewing a
  Rust CLI, a clap Parser/Subcommand definition, or a command-line
  tool for any project project. Trigger keywords: clap, derive,
  Parser, Subcommand, try_parse_from, debug_assert, CLI tool,
  command line.
metadata:
  origin_lane: rust-framework-templates-w4-clap-20261213
  content_label: sfw
---


# clap — the project CLI shape (core/surface cli-tool)

One job: every clap CLI in this project keeps the same shape — the
domain logic in a framework-free core crate that never names clap,
and all clap contact (the `Parser` struct, the `Subcommand` enum,
attributes, parsing, error presentation) in one surface crate
pinned to the census version — so the domain can be tested without
an argument vector, the CLI can be tested in-process without a
terminal, and a clap upgrade is one pinned-version event, never a
treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W4 (the clap lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Clap-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 19 — clap, version of record **4.6.10**
(`"max_stable_version": "4.6.10"`, crates.io API), licence
`"MIT OR Apache-2.0"`; the project relies on the Apache-2.0 option.
Docs digested from official sources only (https://docs.rs/clap/latest/clap/ at
4.6.10) into `references/docs-digest.md`. Companion artefacts:
wannier cell `cells/rust/templates/clap/cli-tool` (wannier repo),
boudoir link-record id `fw-clap` (`catalogue/templates/fw-clap.json`),
ardor scaffold `ardor/scaffolds/clap-cli-tool/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (4.6.10) digest
  of the official clap docs: core types and entry points, the
  derive bootstrap, the `Parser`/`CommandFactory` in-process test
  route, the `Error`/`ErrorKind` model, the full feature graph the
  scaffold's feature set is chosen against, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its
  official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-clap-work-on/SKILL.md (~2331 est. tokens)
- references/docs-digest.md — 8327 bytes
- skill.yaml — 936 bytes
