---
name: game-motion-grow-library
description: "Grow an project library of measured motion moves from studied reference films and clips, then recombine them into original work: the move-library data model (a move is a name, a technique family, measured parameters, job tags, and full source provenance), the study → measure → recombine workflow that feeds the animation-grammar atlas and the reference-frame intake pattern, the 45-family / 10-principle / 8-operator taxonomy, and the zero-dependency Rust checker that validates a library file against the model — a move with missing provenance, no real measurement, or an unknown family is refused by name. Use when breaking down a reference film or clip into reusable moves, growing or auditing a move library, or picking measured moves for a beat before authoring. Explicitly NOT an MCP tool."
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Motion Library — measured moves, studied then recombined

## Purpose

One job: turn *watching* reference motion into a *vocabulary* an
author can build from. A reference film or clip is studied once,
with instruments; what survives is a library of **moves** — each
one named, assigned to a technique family, carrying the
measurements that prove what it does, tagged by the job it does,
and traceable to the exact source window it came from. Original
work is then composed by picking moves and running the remix
operators on them until the result is a move none of the
references made.

The method is adapted clean-room from ronkenx9's
*motion-library-skill* (MIT; see `references/TAXONOMY.md` for the
attribution and what was carried over). The project adaptation
changes the evidence discipline, not the shape: the source
project's library is a brand-film corpus with hand-tagged
breakdowns; the project's floor is the atlas's — **a move is
measured or it is not a move**, and provenance is complete or
the move is refused.

This is a method plus a file format plus a checker, not a
service: **explicitly not an MCP tool** (project skill-first
doctrine).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-motion-grow-library/SKILL.md (~2172 est. tokens)
- Cargo.lock — 162 bytes
- Cargo.toml — 436 bytes
- examples/library.json — 2790 bytes
- references/MOVE-FORMAT.md — 7236 bytes
- references/TAXONOMY.md — 9650 bytes
- rust-toolchain.toml — 98 bytes
- scripts/move-library-check — 532232 bytes
- skill.yaml — 764 bytes
- src/lib.rs — 28760 bytes
- src/main.rs — 1745 bytes
- tests/cli.rs — 8412 bytes
