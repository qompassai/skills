---
name: game-motion-apply-timeline-semantics
description: >-
  Timeline semantics for the project timeline compiler and motion-clip authoring: GSAP's model in
  project vocabulary — placement expressions (append, absolute, relative, label, previous-start/end
  anchors), nested clips, label markers, defaults inheritance, segment kinds (to/from/fromTo/set),
  compile-time resolution, ease catalogue (power/back/bounce/circ/elastic/expo/sine ×
  in/out/inOut, parameterised/free curves), stagger/distribution (each/amount, from
  start/center/end/edges/random, grid, distribution easing), value semantics (relative keys,
  per-target generators, rotation-path qualifiers), loop semantics; GSAP concepts with no project
  counterpart. Use when authoring/reviewing clip structure, specifying what the compiler must
  express, or translating GSAP-described references. Trigger keywords: timeline semantics,
  position parameter, stagger, nested timeline, labels, ease catalogue, fromTo, distribution,
  timeline compiler vocabulary. Judgement lives in game-motion-apply-design; this is its grammar.
metadata:
  category: animation-motion
  content_label: sfw
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
---


# Timeline Semantics — the authoring grammar of a clip

GSAP's timeline model is the most refined timeline semantics in common use.
The project does not build in GSAP and ships no JavaScript runtime; what
transfers is the *semantics* — the set of things an author can say about
placement, easing, and distribution — re-expressed for the project's model:

> Authoring proposes a clip → the compiler freezes it to a deterministic spec
> (D-1397) → the spec compiles to rig/curve data. Nothing is evaluated at
> playback that wasn't frozen at compile time.

Every mapping below is read through that filter. Where GSAP evaluates at
runtime and the project freezes at compile time, the mapping says so. Where no
project counterpart exists, §10 names it a **gap** — gaps are recorded, never
silently dropped.

**Provenance.** Mined from GreenSock's official `gsap-skills` repository
(github.com/greensock/gsap-skills, MIT, © 2026 GreenSock; cloned 2026-12-15 at
`aed9cfd`): skills gsap-core, gsap-timeline, gsap-utils, gsap-plugins,
gsap-scrolltrigger, gsap-performance. Rewritten as project vocabulary; GSAP
names are kept in the mapping tables so a GSAP-described reference can be
translated mechanically. GSAP the library (now fully free, all plugins, post-
Webflow) is a study oracle — project products are not built in it.

## 1. Core model

| GSAP | Project term | Notes |
|---|---|---|
| Tween | **segment** | One channel-set animated over one interval on one target set |
| Timeline | **clip** | An ordered composition of segments and sub-clips |
| Nested timeline | **sub-clip** | A clip placed inside a clip; freezes recursively |
| Playhead | **sample time** | Shipped clips are sampled, not played |
| Target | **target** | A rig node, part, glyph, or property channel set |
| vars | **segment parameters** | Duration, ease, value spec, stagger, loop |

A clip's total duration is *derived* — the latest end among its children —
never declared independently of them. (GSAP is explicit that a timeline
constructor "duration" is not a tween duration; the project makes the same
distinction a rule.)


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-motion-apply-timeline-semantics/SKILL.md (~4359 est. tokens)
