---
name: ai-mcp-mcp-skill-over-mcp-async-diagnose-surface-defects
description: >-
  Diagnose surface defects on lumen characters by cause before any corrective work: read the fit instrument's both-direction statistics, its density caveat, and section readings, classify the defect shape (outlier, systematic offset, sparse-sampling artefact, section miss), and only then correct at the cause. Use when a character surface looks wrong, a fit report disagrees with an impression, or a fix is about to be applied to an unmeasured defect. Trigger keywords: diagnose surface defect, lumen-fit refgap, GapReport, density caveat, cause before brush, section measurement.
compatibility: Requires the lumen-fit instrument (refgap / GapReport, in the lumen tree) for the fit measurements this skill reads.
metadata:
  content_label: sfw
  covers_tools:
    - lumen-fit refgap
    - GapReport
  generated_from: character-production adaptation landings, 2026-12-25
---

# Diagnose surface defects by cause (lumen instruments)

Registered skill **SK-0724**. Rule of the skill: **no correction before
a measurement, and no measurement trusted before its fixtures.** The
instruments are lumen-fit's `refgap` (both-direction gap statistics with
the density caveat in the result type) and the section readings the fit
workflow produces. Brushing at a symptom redistributes the defect; it
never removes it.

## Defect shapes the statistics separate

- **Outlier** — max moves, p95 and RMS stay low. One region (or one
  sample) is wrong. The single-outlier fixture is the reference shape:
  forward max 10 mm, RMS 0.624 mm, p95 0, reverse all 0.
- **Systematic offset** — mean and RMS move together in both directions.
  The whole surface sits off its reference (the offset-plane fixture:
  2.000 mm everywhere). The cause is placement or proportion, not detail.
- **Sparse-sampling artefact** — the report carries `density_caveat:
  Sparse`. The gap is understated by construction; the defect may be in
  the measurement, not the character. Densify and re-measure before any
  conclusion.
- **Coverage miss** — one direction is clean, the other is not. Forward
  clean + reverse dirty means reference surface the candidate never
  covers; the reverse means invented candidate surface.

## Procedure

1. **Reproduce with the instrument.** Run `lumen-fit refgap` on the
   frozen candidate/reference pair. Check the fixtures still read at
   their analytic values in the same session.
2. **Classify the shape** from the full statistic set — never from max
   alone, never from a render.
3. **Localise.** Section readings and per-region re-measurement narrow
   the defect to the region whose statistics move. Sections are read
   with the fit workflow's helpers, against any banked census profile
   for that region.
4. **Name the cause in writing** — placement, proportion, coverage,
   sampling, or a single-region defect — with the readings that support
   it. An unnamed cause means step 2 is not finished.
5. **Correct at the cause**, then re-measure the whole pair (not only
   the treated region) and confirm the shape is gone and no new shape
   appeared elsewhere.
6. **Held-out check.** Re-measure from a view the correction was not
   tuned against before closing the diagnosis.

## Refusals of method

- A visual impression is not a diagnosis and never outranks a reading.
- A `Sparse` report cannot clear a surface, however small its numbers.
- If the fixtures fail, the diagnosis stops: repair the instrument or
  its inputs first.

## Guardrails

- Preconditions: the character pair is frozen and the fit fixtures are verified in the same session before any refgap number is trusted — no measurement before its fixtures, no correction before a measurement.
- Forbidden: correcting at a symptom instead of the classified cause; clearing a surface on a Sparse-caveat report (sparse sampling understates the gap by construction — the report is inconclusive); re-sculpting a whole surface for a single-outlier statistic shape.
- Stop conditions: the statistics do not separate into one of the named defect shapes, or the sample is Sparse-caveated — stop: densify and re-measure; the diagnosis is not issued on an inconclusive report.
- Owner-escalation acts: none in the read path; the corrective work itself belongs to its own skill and authorization, and any visual verdict remains the Owner's eye.

## Outputs

- Artefacts: the written diagnosis: the defect's classified shape (outlier, systematic offset, sparse-sampling artefact, section miss), its localisation by section, and the named cause — before any correction.
- Homes: the calling lane's record home; this skill writes nothing of its own.
- Formats: the GapReport statistics (both-direction figures with the density caveat) quoted exactly as returned, plus the classification in prose.
- Verification: fixtures are verified in the same session as the measurement; the classification is re-derived from the full statistics (max, p95, RMS, section readings), never from a single figure.
- Failure output: an inconclusive report named as such (Sparse caveat / unseparated shape), with the densify-and-re-measure route stated; no cause is named on inconclusive evidence.
