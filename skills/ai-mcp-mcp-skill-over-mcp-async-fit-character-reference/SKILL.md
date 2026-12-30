---
name: ai-mcp-mcp-skill-over-mcp-async-fit-character-reference
description: >-
  Fit a character built by lumen's parametric factory to a reference mesh or drawing set with the lumen-fit reference-gap instrument: forward and reverse nearest-sample gap statistics (mean, RMS, p95, max, in millimetres), the density caveat carried in the result type, section readings, and held-out views the fitting was not tuned against. Use before claiming a factory character matches its reference, when a fit verdict needs numbers instead of an impression, or when a gap report must be reconciled against known census readings. Trigger keywords: lumen-fit refgap, reference fit, GapReport, density caveat, forward reverse gap, held-out view, fit measurement, angle weights, priority normalised, strictness instruction.
compatibility: Requires lumen-fit (crates/lumen-fit, the refgap instrument) in the lumen tree, and candidate and reference sample models as JSON.
metadata:
  content_label: sfw
  covers_tools:
    - lumen-fit refgap
    - crates/lumen-fit refgap
  generated_from: character-production adaptation landings, 2026-12-25
---

# Fit a character to its reference (lumen-fit)

Registered skill **SK-0721**. The instrument of record is `crates/lumen-fit`
in lumen's own tree: `src/refgap.rs` measures, the CLI reads
`lumen-fit refgap <candidate.json> <reference.json>`. A fit claim without a
gap report is an impression, not a measurement — never ship one.

## The measurement

`refgap_models` samples both models the same way (vertices plus triangle
centroids — the `agree` sample set), then `refgap` reports, for EACH
direction (candidate→reference and reference→candidate):

- samples, mean, RMS, p95, max — all in millimetres;
- `density_caveat` (`Adequate` | `Sparse`) and `density_note`, as fields of
  the `GapReport` itself, not as documentation.

Read both directions. Forward-only hides reference surface the candidate
never covers; reverse-only hides candidate surface that invented itself.
The caveat is part of the verdict: unsigned distances cannot prove
correspondence or likeness, and sparse sampling understates the gap. A
`Sparse` report is a direction to densify the sample set, not a pass.

## Per-angle weights

When the reference evidence spans several angles and the angles
disagree, the conflict is resolved on a **declared weighting**, never
by the fitter's taste. Each angle in the view set carries two
independent numbers, declared before fitting starts:

- **Priority** (0–100 per angle; 0 = do not reference this angle).
  Priorities are **normalised across the view set**: the priorities in
  force sum to 100, and the record carries the raw values, the
  normalised values, and the normalisation factor. A priority-0 angle
  contributes no evidence and is named as excluded in the report.
- **Strictness** (0–100 per angle): an **instruction to the fitter** —
  how hard to push toward that angle's evidence. Strictness is
  **explicitly not an error metric**: not a match rate, not a
  tolerance, not a threshold, in either direction. It is not normalised,
  not summed, and no arithmetic on it yields a measured quantity.

Priority and strictness are independent: a leading angle may be loosely
held, a minor angle firmly held. The weighting governs how evidence is
weighted before and while the instrument judges; it never changes
what the instrument measures, and no verdict may rest on it — verdicts
rest on the gap statistics against the tolerance set in advance.

Refusals, by name: a priority or strictness outside 0–100
(`ANGLE_WEIGHT_RANGE`); raw priorities summing to zero
(`ANGLE_WEIGHT_EMPTY` — the weighting would reference nothing); an
angle in the view set with no declaration (`ANGLE_WEIGHT_UNDECLARED`).
In-contract weights are normalised-with-record under the rule above;
there is no silent rescaling.

## Procedure

1. **Freeze the pair.** Candidate and reference as JSON sample models,
   hash both. Any later edit to either side voids the report.
2. **Declare the weights.** One priority + strictness per angle in the
   view set, under the weighting rules above. The declaration is part
   of the frozen record; changing it after measuring starts voids the
   report like any other edit.
3. **Run the instrument.** `lumen-fit refgap candidate.json reference.json`.
   Bounded work: the pair cap (25M pairs) and empty sample sets refuse by
   name — a refusal is a finding about your inputs, not a tool failure.
4. **Read against known fixtures first.** The fixture set of record
   (perfect fit = 0 everywhere; offset plane = 2.000 mm both directions;
   single outlier = forward max 10 mm, RMS 0.624 mm, p95 0, reverse all 0)
   proves the instrument before it judges a character. If the fixtures do
   not read at their analytic values, stop — the instrument or its inputs
   are wrong, and no character verdict follows.
5. **Judge the character.** Compare p95 and max per direction against the
   tolerance the production set in advance. A single outlier moves max
   alone (see the fixture); a systematic miss moves mean and RMS. Name
   which shape you see before proposing any correction. Where angles
   disagree, correct in the declared priority order, holding each
   angle's evidence at its declared strictness.
6. **Held-out views.** Re-measure from a view or section the fitting work
   was not tuned against. A fit that only holds on the views it was tuned
   on is overfitting with extra steps.
7. **Record.** Report both directions' full statistics, the caveat, the
   input hashes, the tolerance, and the weighting (raw and normalised
   priorities, strictness per angle, any excluded angle named).
   Residuals are named in the same breath as the verdict.

## Refusals and failure modes

- Empty sample set or pair-cap overflow: refused by name; fix the inputs.
- Treating p95 as "the gap": p95 is a percentile of unsigned distances,
  not a correspondence proof — the caveat field exists because of this.
- **`STRICTNESS_AS_TOLERANCE`**: reading a strictness value as an error
  metric — a match percentage, a millimetre tolerance, a p95 ceiling,
  or a verdict threshold — or re-deriving a tolerance from the
  weighting after the fact to rescue a failing measurement. Strictness
  instructs the fitter; it measures nothing. A report that does this
  has no verdict.
- Any visual likeness verdict is the user's eye, never this instrument's.
  The instrument reports distances; it does not see faces.

## Guardrails

- Preconditions: the fixture set of record reads at its analytic values before any character is judged (perfect fit 0 everywhere; offset plane 2.000 mm both directions; single outlier forward max 10 mm, RMS 0.624, p95 0, reverse all 0), and the pair is frozen and hashed before measuring.
- Forbidden: a fit claim without a gap report — an impression is not a measurement; reading strictness as a tolerance, match rate, or threshold (STRICTNESS_AS_TOLERANCE); approving on one direction only, or on a Sparse-caveat report; silently rescaling angle priorities (normalisation is recorded with raw values, normalised values, and the factor).
- Stop conditions: the fixtures do not read at their analytic values — stop, the instrument or its inputs are wrong and no character verdict follows; or either side of the pair is edited after freezing — the report is void and the pair is re-frozen and re-measured.
- Owner-escalation acts: any visual likeness verdict is the Owner's eye, never this instrument's; the instrument reports distances, it does not see faces.

## Outputs

- Artefacts: the GapReport — forward and reverse statistics (samples, mean, RMS, p95, max, in millimetres), the density caveat and note, the input hashes, the tolerance set in advance, and the weighting record (raw and normalised priorities, strictness per angle, excluded angles named).
- Homes: the calling lane's record home; residuals are named in the same breath as the verdict.
- Formats: the GapReport result type as returned by lumen-fit refgap, quoted exactly.
- Verification: the fixture set of record reads at its analytic values in the same session, and a held-out view the fitting was not tuned against is re-measured before any approval.
- Failure output: the refusal by name (ANGLE_WEIGHT_RANGE, ANGLE_WEIGHT_EMPTY, ANGLE_WEIGHT_UNDECLARED, empty sample set, pair-cap overflow) with the input that caused it.
