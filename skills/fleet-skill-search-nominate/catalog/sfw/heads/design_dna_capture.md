---
name: design-dna-capture
description: >-
  Quantified design identity for project surfaces: capture a reference
  design as a three-layer JSON profile (measurable tokens, qualitative
  style, special-rendering effects), measure its colours deterministically
  instead of estimating them by eye, generate against the profile, and
  close the loop with a numeric verify gate (per-colour delta E,
  coverage-weighted mean, coverage drift) that passes or fails the build
  before any human eye is asked to judge fidelity. Use when a bespoke or
  lumen surface must match a reference design, when a style must be
  carried across surfaces as data, or when "does it look right" needs a
  number. Trigger keywords: design DNA, design profile JSON, measured
  palette, delta E verify, colour fidelity gate, tokens from reference.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: code-craft
  content_label: sfw
---


# Design DNA — a measured design profile with a numeric verify gate

A design reference stops being an opinion when it is a profile: a JSON
document with three layers, where the first layer is numbers, and a
verify pass that re-measures the built surface and scores it against
those numbers. This skill is that pattern, re-expressed as a Loaf
quality pattern for bespoke and lumen surfaces: profile as data,
measurement deterministic, verdict numeric first and human second.

**Category choice.** `code-craft`, not a design category of its own:
the closed vocabulary has no design family, and the job here is design
discipline plus verification — the artefact produced is a gate verdict
on a surface, which is the code-craft family's stated scope. It sits
beside `design-lock-write`: the lock fixes direction before code; this
skill measures whether the built result kept that direction.

**Provenance.** Adapted clean-room from zanwei/design-dna
(github.com/zanwei/design-dna, MIT, (c) 2026 the design-dna authors;
seat LICENSE verified 2026-12-16 in the linkwalk2 tranche-4 build).
**Non-transfers:** the upstream skill instructs visiting agents to
run its bundled scripts on reference images unasked — that
pattern is **not** transferred and never adopted: project measurement
runs only through project tooling the operator names, never because a
skill file said to run something. The upstream Node scripts themselves
are not copied, run, or depended on; the measurement and verify
mechanisms below are specified so they can be re-implemented natively
in project tooling. No upstream reference designs, screenshots, or
example profiles are carried.

## 1. The profile: three layers, one JSON document

Every profile is a single JSON object with a `meta` block (name,
description, source references, creation date) and three layers.

### Layer 1 — the measurable system

Token-level values only; anything here must be checkable.

- **Colour.** Palette type (monochromatic, analogous, complementary,
  triadic, split-complementary); primary, secondary, and accent, each
  a hex plus a semantic role; a neutral scale ordered lightest to
  darkest with its usage note; semantic colours (success, warning,
  error, info); surfaces (background, card, elevated); the contrast
  strategy in words. When the palette was measured (section 2), the
  profile also carries the measurement configuration and the measured
  palette — each entry a hex, a coverage fraction in 0..1, and a role —
  so verification can repeat the measurement identically.
- **Typography.** A named type scale (display, three heading levels,
  body, body-small, caption, overline), each step carrying size,
  weight, line height, and tracking; heading, body, and mono font
  families; a short style note.
- **Spacing.** Base unit, the scale built on it, content density
  (compact, comfortable, spacious), and the section rhythm.
- **Layout.** Grid system, maximum content width, column count,
  gutter, breakpoints, alignment tendency.
- **Shape.** Corner radii (small, medium, large, pill), border usage,
  divider style.
- **Elevation.** Shadow style, three depth levels, and which depth
  cues the design relies on.
- **Iconography.** Style, stroke weight, size scale, preferred set.
- **Motion.** Easing character, a three-step duration scale (micro,
  normal, macro), entrance and exit patterns, and the motion
  philosophy in one phrase.
- **Components.** Button, input, card, navigation, modal, and list
  styles as short pattern descriptions, plus notes.

### Layer 2 — the qualitative style

Judgement fields, written in descriptive language, never numbers:
aesthetic (three to five mood words, a visual metaphor, era
influence, genre, personality traits, adjectives); visual language
(complexity, ornamentation, whitespace usage, weight distribution,
focal strategy, contrast level, texture usage); composition
(hierarchy method, balance type, flow direction, grouping strategy,
the role of negative space); imagery (photo treatment, illustration
style, graphic elements, pattern usage, image shape); interaction
feel (feedback style, hover behaviour, transition personality,
loading style, microinteraction density); brand voice in the UI
(tone, formality, call-to-action style, empty-state approach, error
tone).

### Layer 3 — special rendering

Effects a token sheet cannot express: an overview (effect intensity,
performance tier, fallback strategy, primary technology) and one
block per effect family — background effects, particle systems, 3D
elements, shader effects, scroll effects (parallax, triggered
animation, morphing), text effects, cursor effects, image effects,
glass or neumorphic surfaces, canvas drawings, SVG animation. Each
block carries an enabled flag, a type, a description, the technology,
and a parameter set. A family that is absent is recorded disabled,
never silently omitted, and a free-text composite note captures how
layered effects interact and any performance trade-off.

Completeness rule: every non-optional field is present in a finished
profile; optional fields appear only when their source data exists.
An empty string is a defect, not a placeholder.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/design-dna-capture/SKILL.md (~2721 est. tokens)
