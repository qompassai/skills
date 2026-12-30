# Verification discipline — melts, cures, and shipped artefacts

The discipline that kept the proof piece honest across four
versions (hatch `~/workspace/solenne-maji-hypno-gif-20261222/`,
RECORD.md + RECORD-UPDATE.md / -2 / -3). It applies to any
work under this skill.

## Frame-stepping a suspected melt

Extract frames **0, 2, 4, 8** (and a late frame) from the
suspect segment before diagnosing anything. The melt has a
schedule — clean at 0/2, smeared at 4, dissolved at 8 — and
the schedule distinguishes melt (this skill's law) from
ordinary generation wobble, bad seeds, and prompt misses.
Preserve the stepped frames with the segment; the preserved
seg3/seg3b melts are what falsified the short-burst route
without a new run.

## Version preservation

Every superseded deliverable is preserved beside its
successor under a **hash-named copy** (`<name>.v<N>-<sha8>.<ext>`)
before the new version takes the plain name — never
overwritten silently. Pre-cure keyframes are preserved the
same way (`work/precure/`), so any cure can be re-applied
clean from its true source. A version whose hash does not
match its record is not that version.

## Shipped-artefact verification

Checks run on the **final delivered file**, not on
intermediates:

- Peak frames extracted from the shipped GIF and sheeted
  against the previous version's same frames
  (before/after sheets in `work/v<N>check/`).
- Eye close-ups from the shipped frames for any eye cure.
- Non-peak probe frames compared bit-exact against the
  previous version's join when only the peak changed
  (PSNR inf or it didn't happen).
- Numeric supports: face-MAD per segment, iris centroids per
  eye. Numbers support the read; they never carry the visual
  verdict — frame class stays construction/candidate until
  the user's eye rules.

## Delivery

- Render to `.tmp` names, hash-check byte-stable, then
  atomically rename into place; present only against final
  hashes.
- The record for each version states: what changed, the
  evidence (frame sheets, measurements), the hashes, and a
  residual line naming what was NOT fixed or proven.
- No process left running on primo after brokered generation
  work (broker holders = 0, no runner processes) — verified,
  not assumed.
