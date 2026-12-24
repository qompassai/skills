# Provenance — fleet-engineering-apply-workflows ()

- **Source:** adapted from Matt Pocock's `skills/engineering/` set
  (github.com/mattpocock/skills, **MIT licence** — repo-root
  LICENSE, "Copyright (c) 2026 Matt Pocock"). Original adaptation:
  pass `records/`, recasting the method in project
  idiom (pass briefs as tickets, gate numbers as evidence, the
  Tiger Style checklist as the standards axis).

## Fold  — codebase-design increments (2026-12-19)

user ruling 2026-12-19 19:19 PT. Source review: the authoring machine
`records/`
(verdict ADAPT, fold-only). Upstream skill `codebase-design`
(mattpocock/skills @ `6634aff3416b6cd9cc6ac825ab68349096ff35eb`),
staged text : the authoring machine
`records/`.

**Folded in, in project idiom:**

- `DEEPENING.md`'s four dependency categories (in-process /
  local-substitutable / remote-but-owned / true-external) with
  their per-category test strategies — now the "Deepening a
  cluster" subsection of the codebase-design section.
- The internal-vs-external seam discipline — internal seams stay
  private to the implementation and are never promoted into the
  interface because tests use them.
- Replace-don't-layer testing, with the project qualification the
  review required: old tests are deleted only after replacements
  exist at the pre-agreed seam and pass against the confirmed
  behaviour — deletion follows replacement, never precedes it.
- `DESIGN-IT-TWICE.md`'s comparison method, recast from its
  parallel-sub-agent mechanics into the project's pass pattern:
  independent pass briefs under distinct design constraints,
  compared on depth, locality, and seam placement, with an
  opinionated recommendation and the ruling recorded.

**No-ops — already carried by the original adaptation, unchanged:**

- The seven-term vocabulary (module / interface / depth / seam /
  adapter / leverage / locality) and its no-substitution discipline.
- The deletion test.
- One adapter is a hypothetical seam; two adapters make a real one.

**Not transferred:**

- TypeScript examples and idiom (Stripe, PGLite, HTTP/gRPC
  illustrations) — the project landings (Lua module tables, Rust
  core/surface crates, MCP servers) already carry the same points.
- `agents/openai.yaml` — vendor display metadata, no project
  function.
- The term "port" — load-bearing in `DEEPENING.md` but undefined in
  the upstream glossary and not a project word; the fold uses seam
  and adapter throughout.
- The `GLOSSARY.md` pointer in `DESIGN-IT-TWICE.md` — no such file
  exists inside the upstream skill directory; pass briefs under the
  folded method carry this skill's vocabulary directly.

## Correction — 2026-12-21

The published copy of this bundle carried a falsified upstream
attribution, introduced by the blanket name scrub applied at
publishing: the upstream author's first name was replaced
throughout, so the skill body read "adapted from the user
Pocock's MIT-licensed" set (SKILL.md) and this file read
"adapted from the user Pocock's" set and quoted the licence
line as "Copyright (c) 2026 the user Pocock". All now read
"Matt Pocock's" / "Matt Pocock", matching the upstream licence
of record. The upstream author is Matt Pocock (github.com/
mattpocock/skills); he is not the user of this skill.
Correction ruled by the Owner 2026-12-21 (Decision 19).
