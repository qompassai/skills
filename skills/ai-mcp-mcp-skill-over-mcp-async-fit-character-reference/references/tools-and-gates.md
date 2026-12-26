# Tools and gates of record

- Crate: `crates/lumen-fit` (lumen), module `src/refgap.rs`.
- Entry points: `refgap_models` (sampling), `refgap` (measurement),
  CLI `lumen-fit refgap <candidate.json> <reference.json>`.
- Result type: `GapReport` with per-direction samples / mean / RMS / p95 /
  max in mm, plus `density_caveat` and `density_note` fields.
- Bounds: 25M sample-pair cap; empty sets refused by name.
- Fixtures of record: perfect-fit (0 everywhere), offset-plane-2mm
  (2.000 mm both directions), single-outlier-10mm (forward max 10, RMS
  0.624, p95 0; reverse 0). Expected values computed independently by
  analytic nearest-neighbour arithmetic.
- Landing gate: full lumen-fit suite green under the project heavy broker
  (14 pre-existing + 4 fixture tests); CLI smoke on the offset fixture
  read p95/max 2.000 mm in both directions.
