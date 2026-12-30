---
name: ai-mcp-mcp-skill-over-mcp-async-match-stylized-sheet
description: >-
  Match a stylised character to its standing drawing sheet with lumen-fit's sheet module: drawing-replay fitting that derives 3D landmarks from the sheet's marks (head ratio, eye-line fraction, jaw taper, named lock shapes) before any custom work, register separation recorded as three independent decisions (head, proportions, fill) that must agree on one stylised register, and verification that re-measures the marks from front and profile projections with the refgap instrument. Use when a cel or stylised-real character must hold its sheet's marks measurably. Trigger keywords: lumen-fit sheet, fit_from_drawing, DrawingMarks, RegisterDecisions, verify_fit, register separation, cel, stylised-real, angle weights, priority normalised, strictness instruction.
compatibility: Requires lumen-fit (crates/lumen-fit, the sheet module — fit_from_drawing, DrawingMarks, RegisterDecisions, verify_fit) in the lumen tree, and the character's standing drawing sheet.
metadata:
  content_label: sfw
  covers_tools:
    - lumen-fit sheet
    - fit_from_drawing
    - verify_fit
  generated_from: character-production adaptation landings, 2026-12-25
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

## Per-angle weights

When the sheet's views disagree about a mark, the conflict is resolved
on a **declared weighting** over the views, not by blending and not by
taste. Each view in the drawing set carries two independent numbers,
declared when the marks are taken:

- **Priority** (0–100 per view; 0 = do not reference this view).
  Priorities are **normalised across the view set**: the priorities in
  force sum to 100, and the record carries the raw values, the
  normalised values, and the normalisation factor. A priority-0 view's
  evidence is excluded and named as excluded.
- **Strictness** (0–100 per view): an **instruction to the fitter** —
  how firmly to hold that view's evidence. Strictness is **explicitly
  not an error metric**: not a match rate, not a tolerance, not a
  ceiling adjustment, in either direction. It is not normalised, not
  summed, and no arithmetic on it yields a measured quantity.

Refusals, by name: a priority or strictness outside 0–100
(`ANGLE_WEIGHT_RANGE`); raw priorities summing to zero
(`ANGLE_WEIGHT_EMPTY`); a view in the set with no declaration
(`ANGLE_WEIGHT_UNDECLARED`). In-contract weights are
normalised-with-record; there is no silent rescaling.

Two bounds on what priority can do. It resolves conflicts between
views; it cannot create information a view does not carry — jaw taper
is judged in the front view only, and no profile priority buys the
profile width testimony. And the weighting never moves a gate:
`verify_fit`'s p95 ceiling is set in advance, and reading strictness as
room against that ceiling is the named failure class
**`STRICTNESS_AS_TOLERANCE`** — a report that does it has no verdict.

## Procedure

1. **Take the marks** from the standing drawing set. If a mark is not on
   the sheet, it is not invented here.
2. **Declare the weights.** One priority + strictness per view in the
   drawing set, under the weighting rules above; the declaration is
   recorded with the marks and frozen with them.
3. **Record the three register decisions** separately; resolve any
   disagreement by deciding, not by blending.
4. **Fit from the drawing** with `fit_from_drawing`, holding each
   view's evidence at its declared strictness and resolving view
   conflicts in the declared priority order.
5. **Verify** with `verify_fit`: the marks are re-measured from
   deterministic front and profile projections of the fitted landmarks,
   and both projections are gap-measured against the drawing-derived
   reference with the refgap instrument (p95 ceiling 1.0 mm).
6. **Read the asymmetries honestly.** Jaw taper is judged in the front
   view only — the profile carries no width information. That asymmetry
   is stated in the code; state it in the report too.
7. **Record** the marks, the three decisions, both projection gaps,
   and the weighting (raw and normalised priorities, strictness per
   view, any excluded view named).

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
The weighting is a declaration surface over the existing instruments,
not a new measurement: it adds no statistic, loosens no ceiling, and
certifies nothing the projections did not measure.

## Guardrails

- Preconditions: the sheet's marks are read from the standing drawing set first (head ratio, eye-line fraction, jaw taper, named lock shapes), and the three register decisions (head, proportions, fill) are taken as independent decisions before any fitting.
- Forbidden: inventing a mark the sheet does not carry — a mark not on the sheet is not estimated into existence; blending registers when the three decisions disagree (disagreement is refused by name, never averaged); reading strictness as a tolerance or percentage allowance (STRICTNESS_AS_TOLERANCE); expecting priority to create information a view does not carry (jaw taper is judged in front only — the profile carries no width information).
- Stop conditions: the register decisions disagree — stop and decide, do not blend; or a view in the set has no declared priority (ANGLE_WEIGHT_UNDECLARED), a priority is outside 0–100 (ANGLE_WEIGHT_RANGE), or the raw priorities sum to zero (ANGLE_WEIGHT_EMPTY) — the weighting refuses by name and no fit proceeds on it.
- Owner-escalation acts: any visual likeness verdict is the Owner's eye; this instrument reports measured marks and gaps, it does not see the character.

## Outputs

- Artefacts: the sheet-match record — the DrawingMarks derived from the sheet, the three RegisterDecisions, the declared weighting (raw priorities, normalised values, and the factor; strictness per view), and the verify_fit re-measurement from front and profile projections with the stated jaw-taper asymmetry named in the report.
- Homes: the calling lane's record home; residuals are named in the same breath as the verdict.
- Formats: the sheet module's own result shapes, quoted exactly as returned.
- Verification: verify_fit re-measures the marks from the projections after fitting; the weighting record carries raw values, normalised values, and the factor — no silent rescaling.
- Failure output: the refusal by name (register disagreement, ANGLE_WEIGHT_UNDECLARED, ANGLE_WEIGHT_RANGE, ANGLE_WEIGHT_EMPTY, STRICTNESS_AS_TOLERANCE) with the input that caused it.
