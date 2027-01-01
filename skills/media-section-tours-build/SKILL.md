---
name: media-section-tours-build
description: >-
  Build chaptered WebGL section-tour animations in the project
  grammar reverse-engineered from a reference tour (study:
  records/): clay
  diorama kit with one saturated accent and one warning accent
  used exactly once, fixed type column and bottom chrome over
  a full-bleed scene, chaptered vignettes on one eased camera
  path with scene state a pure function of progress, a
  forward-projected intent ribbon, a mid-tour scan-mode
  material inversion reusing the same geometry, hotspot
  glyphs and callout cards, and fade-through-background
  transitions closing in a loop. Ships as the wannier threejs
  cell section-tour (Qompass AI) and the the tool
  catalogue template ranch-section-tour . Use when
  authoring, extending, or reviewing a section-tour
  animation, a chaptered story page, or a scan-mode scene.
  Trigger keywords: section tour, chaptered animation, intent
  ribbon, scan mode, clay diorama, section-tour,
  ranch-section-tour, scroll-scrubbed tour.
compatibility: Requires the wannier threejs cell environment — the templates of record live as wannier cells (fleet-section-tour in qompassai/wannier, ranch-section-tour in NTRanch/boudoir) and both pin three 0.187.0; a tour built outside the cell shape or on another three version is not the grammar of record.
metadata:
  domain: art-and-media
---

# Section-tour animation — the project grammar

One job: every chaptered section tour in this project is built
from the same seven-point grammar, with an original scene per
brand. The grammar was reverse-engineered from a reference
recording (the user's upload; the source page is walled) and banked
in `records/` —
that record is the study ; this skill is the working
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

## 2. The two templates 

| Variant | Home | Address | Register |
|---|---|---|---|
| section-tour (Qompass AI) | wannier cell | `cells/typescript/templates/threejs/section-tour` in qompassai/wannier | pale clay, project blue `#2b50e0`, ink navy |
| ranch-section-tour  | the tool catalogue template | payload `templates/typescript/threejs/ranch-section-tour` in ~/app + a `link-record/1` enrolment (catalogue ) | warm clay, ranch red `#c03a2b`, dusk-plum scan |

Both pin three 0.187.0 (the wannier threejs cell pin) and
carry the template standard: full-text LICENSE with the
account-correct appendix holder (Qompass AI / Nice Thoughts
Ranch), README header kit Variant B in payloads, cell/entry
flake with the 11-field alphabetical metadata set.

Collection story (4 chapters): the medallion (hero orbit, hotspots)
→ the harbour (collection blocks joined by the A2A route ribbon)
→ the census (scan inversion) → the gate (seal-stamp finale,
ribbon bends around the single warning-orange crate).
Ranch story (4 chapters): the homestead (house + windmill
hero) → the network (road-ribbon joining barn/silo/tower)
→ the provenance (dusk scan inversion) → the barn gate
(brand-stamp finale, ribbon bends around the single
warning-orange crate).

## 3. Build discipline

- Payloads follow the wannier threejs cell shape
  (CELL-SHAPE.md ): wannier.yml, README with decision
  tree, `template/` payload, docs pack (architecture, gated
  snippets, dated links), flake. The the tool payload mirrors
  the same shape jinja-free — it builds as authored.
- Progress determinism: one `setProgress(p)` entry point
  drives camera, ribbon reveal, hotspot activation, type
  swaps, and scan crossfade. Autoplay and scroll-scrub are
  two drivers of the same function, never two animations.
- Render hook for previews: `?render` mode exposes
  `window.__setProgress(p)` and suppresses autoplay, so a
  headless Chromium harness can step frames deterministically.
- Gates before landing: wannier renders (defaults + named)
  build green, `wannier verify` rc=0, snippets typecheck
  against the pin, LICENSE checksum vs canonical modulo the
  appendix line; the tool side: `template_validate` +
  whole-catalogue census/`validate_all` after enrolment.
- **Validation order (user addendum, 2026-12-10 06:48 PT):**
  the template skills are validated by gunsmith BEFORE
  they land. A template whose skill
  validation fails does not land.
- Previews: phone-playable MP4 (H.264 High, yuv420p, AAC-LC,
  +faststart) rendered from the built project, plus captioned
  stills labelled with their class (finished) per the
  hero-review caption rule.

## 4. Extending a variant

- New chapter: add a vignette to the shared kit, extend the
  camera spline by one segment, add its pill + type content;
  the ribbon and the one-warning-accent budget are global —
  a new chapter does not get a second warning accent.
- New variant: new scene + story + register in the same
  grammar; SFW content enrols in the tool only as a
  link-record with the payload in its own home, per 
  law — content never crosses homes.

## Guardrails

- Preconditions: the template of record is chosen (fleet-section-tour or ranch-section-tour) and scene state is a pure function of progress before chapters are authored.
- Forbidden: spending either accent outside its grammar — the one saturated accent and the one warning accent are each used exactly once; a transition that is not fade-through-background; chapter state that depends on wall-clock time or interaction history instead of the progress value.
- Stop conditions: a chapter cannot be expressed on the one eased camera path — the grammar is extended deliberately in §4's form, never bypassed with a one-off scene.
- user-escalation: a new template (a third cell beside the two of record) is a commissioning decision for the user's programme, not an in-run invention.

## Outputs

- Artefacts: the chaptered section tour — clay-diorama vignettes on one eased camera path with scene state a pure function of progress, the forward-projected intent ribbon, the mid-tour scan-mode inversion on the same geometry, hotspot glyphs and callout cards, and fade-through-background transitions closing in a loop.
- Homes: the template's cell home — fleet-section-tour in qompassai/wannier or ranch-section-tour in NTRanch/boudoir, per the chosen template of record.
- Formats: the wannier threejs cell shape, three pinned at 0.187.0, with the fixed type column and bottom chrome over the full-bleed scene.
- Verification: the tour is played end to end — every chapter reachable on the one path, the loop closing cleanly, each accent spent exactly once.
- Failure output: the named grammar break (an accent overspent, a non-fade transition, state off the progress function) with the chapter that carries it — never a tour shipped off-grammar.
