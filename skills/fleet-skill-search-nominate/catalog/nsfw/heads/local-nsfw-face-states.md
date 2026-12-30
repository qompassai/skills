---
name: game-nsfw-face-specify-nsfw-face-states
description: >-
  Specify NSFW faces deterministically: the NTRanch adult-lane
  taxonomy (iki-gao, iki-kake, ahegao, torogao, ahetoro, mesugao,
  hanme, pleading, fucked silly; corpus extensions: trance
  spiral/vacant, corpus peak, defiance, compelled shock, gagging)
  in eight channels (lids, iris, pupils, brows, mouth, surface,
  fluid, gaze) with numeric bands, the user's face laws (pupils
  stay visible when rolled, tears mean crying, wink trap, fear
  trap, set differentiation), and proven Illustrious/WAI state
  recipes. Use when generating, re-rolling or reviewing faces for
  Strobe, Torogao, Hands-On or MoonDeep, when a face reads wrong
  (winking, crying, scared, samey), or codifying expression.
  Verification/candidate selection: game-face-measure-face-state.
  Trigger keywords: ahegao, torogao, iki-kake, iki-gao, mesugao,
  face state, expression spec, heart pupils, rolled eyes, crossed
  eyes, NSFW face, expression recipe, trance face, spiral eyes,
  vacant eyes, hypnosis face, gagging face, defiant face, corpus
  expressions.
metadata:
  content_label: nsfw
  category: character-art
---


# NSFW Face States — deterministic facial-feature specification

Terminology: platform terms (shape keys in Blender, blend shapes in
Unity, morph targets in glTF) follow the project register at
`~/workspace/engine-terminology-20261103/TERMINOLOGY.md` (D-655).

Built 2026-10-26 from the Torogao header rounds v5–v10 (the case
law: `~/workspace/logo-explorations-20261026/TOROGAO-V*-REPORT.md`)
and the user's eye verdicts on them. The premise: a face state is
not a vibe, it is a point in an eight-channel space. Generate to
the spec, measure against the spec (companion skill
`game-face-measure-face-state`), and a re-roll changes exactly one
channel at a time.

**Scope wall: NTRanch / adult lane only** — Strobe, Torogao,
Hands-On, MoonDeep cast work. Never all-ages or Qompass-side work.

## 1. The eight channels

Every face state is specified on all eight. A state description
that leaves a channel unstated is how accidents happen (the
unstated channel defaults to whatever the model feels like).

1. **Lids** — aperture per eye: visible eye-opening height ÷ eye
   width, per eye (L/R separately, always).
2. **Iris** — position per eye: centroid as fractions of the
   eye box (fx horizontal, fy vertical; **fy low = iris rides
   high**), plus visible iris height.
3. **Pupils** — form (heart / round / diffuse), solidity (solid /
   outline / ghost), size, findability at display size.
4. **Brows** — lowered-knit / raised-centre / raised-inner /
   relaxed / one-raised; brows carry the emotion's *valence*.
5. **Mouth** — closed / parted gasp / wide open / slack hanging /
   tongue-out / smirk, with openness graded.
6. **Surface** — blush/flush intensity and spread, sweat.
7. **Fluid** — tears, drool, saliva. Each fluid is OWNED by
   specific states (§3.3). An unowned fluid is a defect.
8. **Gaze/focus** — focused / losing focus / unfocused; crossing
   (convergence toward the nose) measured as pupil displacement.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-nsfw-face-specify-nsfw-face-states/SKILL.md (~2960 est. tokens)
- references/EXPRESSIONS-CENSUS.md — 13711 bytes
- references/FACE-STATES.md — 21497 bytes
- references/RECIPES.md — 6796 bytes
