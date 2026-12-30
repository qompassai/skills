---
name: fleet-census-reconcile
description: "Reconcile a file count against an independent NUL-delimited enumeration before the count is reported: the driver counts a tree itself (filenames as data, never through a shell), takes the harness's count as an integer or from a shell-free command, and returns AGREE (exit 0) or DISAGREE (both counts printed, exit 1). Ships a hostile-name fixture generator (spaces, leading dashes, an embedded newline, a trailing space, unicode, flag-shaped names) that any census harness can be pointed at as a standing control. Zero-dependency Rust, no state. Use when a census or count will carry a verdict — corpus censuses, extraction totals, coverage counts — or when a count looks surprising. Explicitly NOT an MCP tool: no state, no enforcement, no daemon."
metadata:
  content_label: sfw
---


# Census Reconcile

## Purpose

One job: make a count *reportable*. A count that carries a verdict is
believed only after two mechanically independent enumerations agree.
The driver is the second enumeration: it walks the tree itself,
filenames handled as data end to end, so a name
with spaces, a newline, a leading dash, or trailing whitespace counts
exactly like any other name — the classes of name that shell loops
silently lose.

Born from the spina landing incident (2026-12-08): an ad-hoc shell
loop word-split space-bearing filenames and reported a corpus census
of 246/260 against a true 249/253. The lane caught it by eye because
the number looked wrong; nothing mechanical stood in its way. This
driver is the mechanism that should have: the naive counter's figure
and the driver's figure disagree, and the disagreement — not a
judgement call — is what stops the number.

This is a text-and-trees utility, not a service: it holds no state and
makes no decision a caller could not recompute, so it is a skill —
**explicitly not an MCP tool** (project skill-first doctrine).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-census-reconcile/SKILL.md (~1268 est. tokens)
- Cargo.lock — 160 bytes
- Cargo.toml — 408 bytes
- rust-toolchain.toml — 98 bytes
- scripts/census-reconcile — 571128 bytes
- skill.yaml — 481 bytes
- src/json.rs — 13111 bytes
- src/lib.rs — 6648 bytes
- src/main.rs — 4606 bytes
- tests/cli.rs — 9413 bytes
