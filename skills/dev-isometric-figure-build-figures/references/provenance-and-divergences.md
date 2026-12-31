# Provenance and divergences

## Source

Adapted from the `anatomy` skill by Ryan —
github.com/wheresryan22/anatomy, cloned commit
1482e8469b0a9e0d8cc18ea2740a01423d29ae80, intake seat on hatch at
`~/workspace/anatomy-intake-20261221/` (inventory verified 173/173,
2026-12-21). Grill record: `~/workspace/anatomy-intake-20261221/RECORD.md`
in the same seat.

Despite the name, the upstream skill is not about human anatomy:
"anatomy" is its metaphor for explaining a technical idea by
building it as a real physical object and drawing that object in
isometric SVG. No human-anatomy content exists in it. It is not a
neighbour of the estate's character-anatomy skills and was not
folded into any of them.

## Licence

MIT License, Copyright (c) 2026 Ryan, per the LICENSE file in the
clone. The MIT terms permit use, copying, modification and
distribution with the copyright and permission notice included.
This bundle is a fresh-authored distillation of the upstream
method — no upstream code or text is reproduced in it — and carries
this attribution in satisfaction of the notice condition:

MIT License — Copyright (c) 2026 Ryan. Permission is hereby granted,
free of charge, to any person obtaining a copy of the software and
associated documentation files, to deal in the software without
restriction, subject to including the copyright notice and this
permission notice in copies or substantial portions of the software.
The software is provided "as is", without warranty of any kind.

## What the grill found

- The method (read-first discipline, joined geometry, geometric
  audit, planted-control verification) is internally consistent
  across the upstream SKILL.md and its nine references, and its
  checkable quantitative claims held: the bend-radius table is
  arithmetically exact against its stated formula, and the flagship
  example's cited Raptor 2 figures (300 bar chamber pressure,
  230 tf sea-level thrust) match SpaceX's public figures.
- Self-reported build statistics in the upstream text (part counts,
  audit timings) are plausible but were not independently verified —
  nothing was executed during intake, by design. They are not
  load-bearing and are not repeated in this bundle.
- The upstream kit runtime is dependency-free Node/browser
  JavaScript as claimed; its test harness leans on esbuild,
  TypeScript and React via NODE_PATH (development-only).

## Divergences — what was cut, and why

1. **The publish route is cut, entirely.** Upstream ships
   `scripts/publish.mjs` and its companion publish reference (both upstream files, not vendored here): on an explicit
   `--submit` it uses the user's own GitHub CLI sign-in to fetch,
   force-push a branch and open a PR against the upstream gallery
   repo, and by default reads the current agent session's log to
   extract build time and token counts for the submission. Estate
   figures are never submitted to third-party galleries from a
   skill, and session statistics are not exfiltrated by a figure
   tool. Estate delivery goes through estate channels.
2. **The sandbox-lifting advice is cut.** The upstream README's
   Codex section offers `--sandbox danger-full-access` as a fallback
   for running its examples. That advice is not carried into any
   estate text.
3. **The kit code is not vendored.** The upstream kit (~16k lines of
   JavaScript/TypeScript) stays in the intake seat as the artefact
   of record. Intake was read-only — nothing upstream was executed —
   and the estate does not adopt unexecuted third-party code into
   its tooling. The method is what's adapted; helpers a figure needs
   are written as estate code for that figure.
4. **The gallery/community machinery is cut** (gallery lint rules,
   community-repo conventions, the agent-interface stub): estate
   figures answer to the estate's own bundle and verification
   standards instead.
5. **Verification is re-pointed** at the estate standard (SK-0692):
   same planted-control discipline the upstream itself uses, with
   the estate's evidence-bundle form.
