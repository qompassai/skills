---
name: ai-mcp-mcp-skill-over-mcp-async-match-stylized-sheet
description: >-
  Match a stylised character to its standing drawing sheet with lumen-fit's sheet module: drawing-replay fitting that derives 3D landmarks from the sheet's marks (head ratio, eye-line fraction, jaw taper, named lock shapes) before any custom work, register separation recorded as three independent decisions (head, proportions, fill) that must agree on one stylised register, and verification that re-measures the marks from front and profile projections with the refgap instrument. Use when a cel or stylised-real character must hold its sheet's marks measurably. Trigger keywords: lumen-fit sheet, fit_from_drawing, DrawingMarks, RegisterDecisions, verify_fit, register separation, cel, stylised-real.
---

# Match a character to its stylised sheet (lumen-fit sheet)

Registered skill **SK-0726**. The system of record is
`crates/lumen-fit/src/sheet.rs`, extending the lumen-fit crate. The
discipline: **the standing drawing is fitted first, before any custom
work** — a character that starts from its sheet's measured marks can be
verified against them; one that starts from an impression cannot.

## Drawing replay

`fit_from_drawing` derives a character's 3D landmarks from a standing
drawing set's marks (`DrawingMarks`):

- head ratio (heads tall),
- eye-line fraction,
- jaw taper,
- named lock shapes — carried verbatim, never paraphrased into geometry
  adjectives.

## Register separation

`RegisterDecisions` records head, proportions, and fill as **three
separate decisions**, each naming its register, and all three must agree
on one stylised register: `cel` or `stylised-real`. Register law is used,
not changed — the register definitions live elsewhere and this workflow
touches none of them. Non-stylised registers are refused by name, and
register disagreement between the three decisions is refused by name.
Averaging two registers into a compromise is exactly what separation
exists to prevent.

## Procedure

1. **Take the marks** from the standing drawing set. If a mark is not on
   the sheet, it is not invented here.
2. **Record the three register decisions** separately; resolve any
   disagreement by deciding, not by blending.
3. **Fit from the drawing** with `fit_from_drawing`.
4. **Verify** with `verify_fit`: the marks are re-measured from
   deterministic front and profile projections of the fitted landmarks,
   and both projections are gap-measured against the drawing-derived
   reference with the refgap instrument (p95 ceiling 1.0 mm).
5. **Read the asymmetries honestly.** Jaw taper is judged in the front
   view only — the profile carries no width information. That asymmetry
   is stated in the code; state it in the report too.
6. **Record** the marks, the three decisions, and both projection gaps.

## Gate shape of record

A synthetic drawing set (6.5 heads, eye line 0.52, jaw taper 0.62, three
named lock shapes) fitted under `cel`: every mark holds across front and
profile within tolerance, both projection gaps under the ceiling; the
same set is green under `stylised-real`. Adversarial legs, each failing
or refusing by name: an eye dropped 30 mm ("eye line"), register
disagreement, a non-stylised register, lock-shape drift.

## Limits, stated plainly

Projections are orthographic landmark projections, not rendered frames —
no eye verdict is claimed or implied by a passing verification.
