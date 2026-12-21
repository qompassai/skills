---
name: game-2d-prepare-keeper-gates
description: >-
  Prepare the keeper gate for pixel-art work: the verdict pack
  the user's eye actually judges — judged-size stills at native
  1x and nearest-neighbour enlargement, the sheet and its hashes,
  a side-by-side panel against the reference bar's numbers, the
  mechanism-check table (spec conformance, palette counts, loop
  closure, twin-render identity), every frame captioned with its
  class (fixture / construction / finished), and a residual line
  — with the verdict block left blank for the user. Use when a
  sprite set is ready to be shown for a keeper decision, when a
  candidate is being presented on the strength of its metrics,
  or when a visual claim needs its evidence pack assembled.
  Trigger keywords: keeper gate, verdict pack, judged-size
  stills, side-by-side reference, user eye, class caption,
  keeper verdict preparation.
---

# Prepare keeper gates — the pack the user's eye judges

In this project a visual candidate is keeper only when the user
says so, looking at it. Numeric gates are a floor: they can prove
a sprite set is on-spec, in-budget, closed and deterministic —
they cannot prove it is good, and the project's record carries
candidate after candidate whose numbers passed and whose eye
verdict failed. This skill prepares the evidence for that
verdict and scrupulously does not deliver one. Its patterns are
folded from the project's existing keeper practice — the f3d
verdict packs (captioned class chips, hash-pinned captures), the
pixel post-chain's activation rule (captioned fixture /
construction / finished stills; "the user's eye, not a hash,
carries the quality verdict"), and the character-art keeper
chain — the gate order itself (human read at deployment size
first, structural audits second, numeric measurements as sanity
floors, never the primary verdict) is
`game-character-produce-character-art`'s Stage 3 order, adopted
verbatim — specialised here to pixel work at terminal scale.

## 1. The pack (all parts, or it is not a pack)

1. **Identity block** — set name, consumer, spec id + spec
   SHA-256, sheet SHA-256, date, authoring pass. Every artefact
   in the pack is hash-named; a still without its sheet's hash
   is an orphan.
2. **Judged-size stills** — every role at **native 1x** (the
   size the audience gets) and at an integer nearest-neighbour
   enlargement (4x is the project default for 32-48 px sprites),
   on the delivery background (terminal-dark for terminal
   surfaces). Enlargement is nearest-neighbour only; a smoothed
   preview is a misrepresentation (failure KG-3).
3. **Played loop** — for animated sets, the loop as the
   delivery surface plays it: a phone-playable clip (MP4,
   H.264/yuv420p) or the terminal capture, at delivery size,
   with the timing table from `game-2d-time-terminal-loops`
   beside it.
4. **Side-by-side reference panel** — the candidate still next
   to the reference bar stated as numbers (SoulQuest 48x64 /
   4-6 tones; Yusha 64-150 px / 32x32 tiles; the reference game <=3 tones)
   and, where a project-owned reference capture exists and its
   record permits display, the reference still itself at the
   same scale. Numbers always; borrowed pixels only with
   provenance.
5. **Mechanism-check table** — the floor, labelled as the
   floor: spec conformance (geometry arithmetic), palette
   counts per family vs budget, loop closure deltas, twin-
   render byte-identity (two hashes, equal), assembly
   round-trip result. Each row: check, expected, measured,
   pass/fail. No row may be worded as a quality claim.
6. **Class captions** — every frame and still captioned with
   its class: **fixture** (a test artefact), **construction**
   (real pipeline output, not keeper art), **finished** (only
   after an user keeper verdict on this exact artefact).
   Quality language ("crisp", "fluid", "polished") attaches
   only to finished-class frames.
7. **Residual line** — what the set still cannot do, what was
   not checked, what remains open. A pack without a residual
   line is incomplete by definition.
8. **Verdict block — blank.** PASS / REVISE / REJECT, date,
   and the user's words, to be filled by the user alone.

## 2. Presentation discipline

- **One element at a time** when the decision is about an
  element: the role under judgement large, the rest of the set
  present but subordinate. A wall of sprites is a way to not
  see any of them.
- **Phone-readable** — the pack renders on the user's phone:
  stills as PNG, clips as MP4 with faststart, no format that
  needs a desktop tool to open.
- **Contested traits go to the eye explicitly** — identity,
  expression, readability at 1x: named in the pack as the
  questions the verdict is answering, per the character-art
  discipline (the user's eye decides contested traits;
  deterministic repair is preferred over regeneration after).
- **The agent's summary of the pack states mechanism facts
  only** — counts, hashes, deltas — and stops. The first
  quality adjective in the record is the user's.

## 3. Sentinel discipline

Before a pack template is trusted, run it on two known cases:
a set the user has already rejected on sight (the pack must
present it without softening — its mechanism rows may pass;
the pack must still not call it anything but what it is) and a
set already keeper-approved (its finished caption traces to
the recorded verdict, not to the pack author's confidence).
A template that upgrades either one's class is void.

## 4. Failure classes

- **KG-1 Verdict theft** — any agent-authored quality verdict,
  adjective, or pre-filled verdict block. The pack prepares;
  the user decides.
- **KG-2 Proxy promotion** — a mechanism row (palette pass,
  closure pass, hash match) presented as evidence the art is
  good. Rows are floors; the pack says so on the table itself.
- **KG-3 Smoothed preview** — non-nearest scaling anywhere in
  the stills or clip.
- **KG-4 Class drift** — construction art captioned or
  described with finished-class language.
- **KG-5 Orphan still** — an image in the pack with no hash
  line back to its spec and sheet.
- **KG-6 Missing residual** — no residual line, or a residual
  line that names only trivia while a known gap (an unchecked
  terminal arm, an unplayed loop) stands unlisted.

## 5. Worked pack outline (construction proof )

The programme's own proof pack is this skill's worked example:
two frozen specs (the tool refinery workers 32x48, phlow pass
sprites 48x64), twin-rendered sheets with equal hashes across
runs, still boards captioned CONSTRUCTION at 1x and 4x, a
metrics table (frame geometry, tone budgets, opaque counts) —
and no verdict claimed anywhere in it. Its class is
construction; keeper art for either consumer remains an
user-gated commission after the verdict.

## 6. Boundary and per-org application

Upstream skills feed the pack: spec
(`game-2d-specify-sprite-sets`), palette
(`game-2d-enforce-palette-budgets`), assembly
(`game-2d-assemble-sprite-sheets`), timing
(`game-2d-time-terminal-loops`). This skill is the last step
before the user and the first step after: a REVISE verdict
routes repairs back to the named upstream skill, and the
repaired set returns as a new pack with new hashes — never as
an edited pack under the old identity.

- **the tool :** refinery worker packs; the stage's
  management-layer idiom frames the side-by-side panel.
- **phlow visualizer + lumen (Qompass):** pass-sprite packs for
  the collection visualizer; SFW surfaces throughout.
The pack format is identical across orgs; the artefacts inside
carry their own consumer's label and are never mixed in one
pack.
