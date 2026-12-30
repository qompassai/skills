---
name: game-nsfw-scene-judge-two-body
description: >-
  Judge a two-body (two-character) scene the project way: contact is
  a declared relation between named anchors on two rigs — authored,
  frozen, and evaluated like a clip — never emergent collision
  physics. A bounded corrector solves toward the declared
  relations (root offsets → G-4 IK limbs → G-4 look-at head/neck),
  contact events couple into G-2 state parameters as reaction, and
  the verdict pack is judged by 17 criteria in three classes
  (instrument gates / performance measurements / finished-form eye
  gates) with planted controls in the same run. Use when building,
  checking, or preparing a verdict pack for any scene where two
  rigs touch, lean, grip, or nearly touch. Trigger keywords:
  two-body, contact set, anchors, interpenetration, verdict pack,
  G-9, grip, ear-lean, reaction coupling, TS-1, planted controls.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: animation-gap-g9-20261211
  category: animation-motion
  content_label: nsfw
---


# Two-Body Verdict — the declared-anchor contact discipline

Prepared 2026-12-11 (gap G-9, preparation only — design +
verdict-pack spec + fixtures; **no solver exists yet**). Sources
of record: `~/workspace/animation-gap-g9-20261211/design/DESIGN.md`,
`design/VERDICT-PACK-SPEC.md`, and `RECORD.md` (Parts I + II,
sealed `63cd7c6e…`). The sibling lane's probe
(`tools/g9_contact.py`, a lane script — Python, numpy/scipy) is
the feasibility evidence: a working measure/classify instrument
plus a bounded root corrector, validated against the scene
record's own numbers. It is **not** shared-core code; a solver
lane's first act is to re-express its instrument law in the
project's Rust format machinery with the same controls as its
battery.

References index (load on demand, not by default):
- `references/verdict-criteria.md` — all 17 criteria (A1–A6,
  B1–B5, C1–C6) verbatim in substance, the pack contents
  checklist, and the fixture limits.
- `references/instrument-and-baseline.md` — the governing
  instrument's law, the FK convention, the rejected instruments
  and their controls, and the measured Solenne×Sable baseline
  the solver must close.

Plain-English version: two bodies in a scene do not "collide" —
the scene *declares* where they touch, approach, or stay clear,
in a document that freezes like a clip. Machinery measures every
frame against those declarations, corrects toward them in a
fixed bounded order, and reports whatever it cannot fix. Numbers
gate the instrument; the user's eye gates the scene.

## The model

- **Anchors are rig property; roles are scene property.** An
  anchor is a named point on one rig — `joint` (a joint origin),
  `centroid` (mean of named joint origins at pose time, e.g.
  `hand_palm.L`), or `offset` (joint origin + rig-local offset,
  e.g. `ear.L`). Both rigs in a scene carry the identical anchor
  name set (fixtures: 18 anchors per rig over the verified
  54-joint skins of Solenne cured `dd93ae6c…` and Sable cured
  `52d7d337…`). Offset-kind fixture values are PROVISIONAL probe
  values, labelled in the data.
- **The contact set** (`torogao-motion-contact/0`) declares:
  roles (two rigs, their clips, the staging relation), **pairs**
  `{id, a, b, mode, band, span, beats?, events}` with modes
  `hold` (sustained touch), `press` (touch with declared depth),
  `approach` (no touch intended — a distance *trajectory* is the
  relation; the ear-lean's beats 0.166/0.114/0.080 m), and
  `clear` (declared minimum separation); per-pair bands
  (`touch_max_gap`, `authored_depth_max` — wider than the 30 mm
  probe band is unmeasurable and refuses); and **authored zones**
  — joint-zone pairs classified *authored* (the grip: arm-chain ×
  torso) vs everything else, which classifies **unexplained**
  until declared. Zones are how a hand gripping a waist (authored
  insideness, expected) is distinguished from two forearms
  sharing a volume (unexplained, a defect).
- **Why declared, not physics**: neither reference game runs a
  body-contact physics solver. Hypno pins characters at 22 named
  anchor roots and corrects with FinalIK toward goals; Papakatsu
  spawns from presets and corrects with a hand-IK toward baked
  goals. The project builds the layer the references actually
  have. No physics engine is a design goal, ever, for this layer.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-nsfw-scene-judge-two-body/SKILL.md (~2470 est. tokens)
- references/instrument-and-baseline.md — 4773 bytes
- references/verdict-criteria.md — 6921 bytes
