---
name: ai-mcp-mcp-skill-over-mcp-async-author-garment-patterns
description: >-
  Author garment patterns as data for lumen characters: panels in absolute millimetres under the garment-pattern/1 format, sew pairs verified for edge-length agreement at parse time, a per-panel bind-or-simulate placement decision, and bend-at-joint fit checks over a posed figure. The panel class vocabulary is closed and SFW-only. Use when a garment must be specified, sewn, and fitted measurably instead of sculpted by eye. Trigger keywords: lumen-garment, garment-pattern/1, PatternDoc, GTM-PATTERN, sew pair, bend line, bind simulate.
---

# Author garment patterns as data (lumen-garment)

Registered skill **SK-0722**. The system of record is
`crates/lumen-garment/src/pattern.rs`: format `garment-pattern/1`. A
garment is a document, not a sculpt: panels, seams, and placement
decisions are spec data that either parses and fits, or refuses by name.

## The format

- Panels are 2D outlines in **absolute millimetres** (points + named
  edges). Millimetres are the unit everywhere; a panel in any other unit
  is a defect, not a conversion task.
- Sew pairs are verified at parse time: paired edges must agree in length
  to within 1 mm, or the document refuses.
- Every panel carries its own placement decision: `bind` (follow the
  figure) or `simulate` (handed to a cloth stage). There is no
  garment-wide default to hide behind.
- The panel-class vocabulary is closed: bodice-front, bodice-back,
  sleeve, skirt-panel, trouser-leg, collar, cuff. Any other class refuses
  by name (`GTM-PATTERN-CLASS`). The vocabulary is SFW-only, completely —
  no other garment class exists in this tree in any form.

## Procedure

1. **Author panels in mm**, each with its class from the closed
   vocabulary and its named edges.
2. **Declare sew pairs.** Parse: edge lengths must agree ≤1 mm
   (`GTM-PATTERN-*` refusal otherwise — fix the pattern, not the check).
3. **Decide per panel: bind or simulate.** Record the decision on the
   panel itself.
4. **Fit over a posed figure** with `PatternDoc::fit`. The fit law: a
   panel covering a chain whose joint bends ≥20° must declare a bend line
   at the joint's distance (±2 mm) and cover chain length plus ease, else
   refusal by name (`GTM-PATTERN-BEND` / `GTM-PATTERN-FIT`).
5. **Check canonical form.** Twin parses of the same document produce
   identical canonical bytes — the document is a fixpoint, so diffs mean
   edits.
6. **Record** the document hash, the sew report, and the fit readings.

## Worked gate (the shape to reproduce)

A two-panel sleeve garment authored entirely in-test (120×545 mm panels,
sewn along the 545 mm edges) fitted on a posed arm chain (upper 280 mm,
elbow bent 35°, forearm 250 mm, ease 15 mm): sew report green, both
bend-at-joint checks green. Adversarial legs, each refused by name:
missing bend line, misplaced bend line, sew-length mismatch,
out-of-vocabulary class.

## Limits, stated plainly

The posed figure is a chain/segment abstraction (joint distances and
bend angles), not a skinned factory mesh; pattern-to-mesh draping is a
factory follow-on. `simulate` is a recorded decision — no cloth solver is
attached in this system.
