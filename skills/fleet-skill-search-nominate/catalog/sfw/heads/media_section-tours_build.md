---
name: media-section-tours-build
description: >-
  Build chaptered WebGL section-tour animations in the project
  grammar reverse-engineered from a reference tour (study:
  ~/workspace/mobbin-anim-templates-20261210/RECORD.md): clay
  diorama kit with one saturated accent and one warning accent
  used exactly once, fixed type column and bottom chrome over
  a full-bleed scene, chaptered vignettes on one eased camera
  path with scene state a pure function of progress, a
  forward-projected intent ribbon, a mid-tour scan-mode
  material inversion reusing the same geometry, hotspot
  glyphs and callout cards, and fade-through-background
  transitions closing in a loop. Ships as the wannier threejs
  cell fleet-section-tour (Qompass AI) and the boudoir
  catalogue template ranch-section-tour (NTRanch). Use when
  authoring, extending, or reviewing a section-tour
  animation, a chaptered story page, or a scan-mode scene.
  Trigger keywords: section tour, chaptered animation, intent
  ribbon, scan mode, clay diorama, fleet-section-tour,
  ranch-section-tour, scroll-scrubbed tour.
metadata:
  origin_lane: qompassai
  category: animation-motion
  content_label: sfw
---


# Section-tour animation — the project grammar

One job: every chaptered section tour in this project is built
from the same seven-point grammar, with an original scene per
brand. The grammar was reverse-engineered from a reference
recording (the user's upload; the source page is walled) and banked
in `~/workspace/mobbin-anim-templates-20261210/RECORD.md` —
that record is the study of record; this skill is the working
discipline.

## 1. The grammar (what transfers)

1. **Clay diorama kit + one accent + one reserved warning
   accent.** Untextured matte solids on a ground plane, soft
   environment geometry kept generic. ONE saturated accent is
   reserved for the hero's featured component, the ribbon,
   hotspot glyphs, active chrome states, and CTAs. A second
   warning accent appears **exactly once** in the whole piece.
2. **Fixed type column and bottom chrome** over a full-bleed
   canvas: left column (bold headline, short body, one text
   CTA) whose content swaps per chapter; bottom bar with
   prev/next at the edges, chapter pills centred, primary CTA
   at right. The overlay never moves with the scene.
3. **Chaptered vignettes, one camera path.** Self-contained
   dioramas sharing the world kit and lighting, visited on a
   continuous-feeling eased camera spline — slow push-ins,
   lateral tracks, rises; no cuts inside a chapter. Scene
   state is a **pure function of progress** `p ∈ [0,1]`, so
   the tour is scroll-scrubbed and auto-played from the same
   state function.
4. **The intent ribbon.** A forward-projected accent ribbon
   (blue→cyan gradient in the reference register) grows and
   shortens with travel along the hero's path. It is the
   piece's signature animated element; every variant has one.
5. **Mid-tour material inversion.** One chapter re-renders an
   earlier chapter's geometry in scan mode (dark void, point
   clouds, translucent ghost hero, glowing pale ribbon). A
   lighting/material inversion, never a new scene.
6. **Annotation layer.** Hotspot glyphs (ring/diamond) pulse
   gently on featured parts; the active hotspot opens a
   callout card (small-caps accent label, 3–4 lines, ×).
   Chapter pills cross-highlight with the featured part/mode.
7. **Fade-through-background transitions** between chapters
   (~0.8–1.2 s feel); long cubic-class ease-in-out everywhere;
   nothing bounces or snaps. The sequence closes with a fade
   to its first frame so it can run as an ambient loop.

**Negative test (what never transfers):** no composition,
geometry, copy, colour values, or asset from any reference.
Each variant's scene, story, and palette register are its
own; only the seven points above carry over.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-section-tours-build/SKILL.md (~1774 est. tokens)
- skill.yaml — 891 bytes
