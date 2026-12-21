# Documented basis

The primary sources the procedure in `SKILL.md` rests on, drawn only
from the SKILL.md's own text.

## Provenance (upstream source)

- zanwei/design-dna — `github.com/zanwei/design-dna` (the URL as
  printed in the SKILL.md; no `https://` URL is printed there), MIT,
  (c) 2026 the design-dna authors. Adapted clean-room; the seat
  LICENSE was verified 2026-12-16 in the linkwalk2 tranche-4 build.
- Non-transfers, as recorded in the SKILL.md: the upstream skill's
  pattern of visiting agents running its bundled scripts on reference
  images unasked is not transferred and never adopted — project
  measurement runs only through project tooling the operator names.
  The upstream Node scripts are not copied, run, or depended on; no
  upstream reference designs, screenshots, or example profiles are
  carried. The measurement and verify mechanisms are specified in the
  SKILL.md so they can be re-implemented natively in project tooling.

## Named measure 

- The CIEDE2000 delta E family — the project's measure  for
  the verify gate (SKILL.md §4): per-colour delta E, coverage-weighted
  mean delta E, maximum delta E over significant colours (coverage at
  or above 0.5%), and total coverage drift, against the verdict
  thresholds mean ≤ 5, maximum ≤ 20, drift ≤ 0.35.

## Internal basis and cross-references

- The measurement contract (SKILL.md §2): deterministic decode in a
  fixed colour space with fixed constants, pixel clustering into k
  clusters (k recorded in the profile, clamped to 2..16, default 8),
  hex plus coverage fraction per cluster, with the measurement
  configuration persisted inside the profile so verification can
  repeat the measurement identically.
- `design-lock-write` — direction and token lock before code; this
  skill is its measurable companion and its fidelity gate (the lock is
  the decision , the profile is the measurable form of that
  decision).
- `~/app` — the game/app maker
  whose surfaces consume profiles as theme data.
