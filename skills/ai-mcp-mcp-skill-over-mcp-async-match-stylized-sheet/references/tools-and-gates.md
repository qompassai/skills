# Tools and gates of record

- Crate: `crates/lumen-fit` (lumen), module `src/sheet.rs`, on the
  refgap instrument (`src/refgap.rs`).
- Types: `DrawingMarks` (head ratio, eye-line fraction, jaw taper,
  named lock shapes), `RegisterDecisions` (head / proportions / fill,
  each naming one register; agreement required).
- Functions: `fit_from_drawing`, `verify_fit` (front + profile
  projections, refgap p95 ceiling 1.0 mm).
- Registers admitted: `cel`, `stylised-real`; others refused by name, as
  is register disagreement and lock-shape drift.
- Landing gate: full lumen-fit suite green under the project heavy
  broker, synthetic set green under both admitted registers, four
  adversarial legs failing/refusing by name.
