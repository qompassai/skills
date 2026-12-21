# Basis — the typed motion grammar and its records 

This file records exactly what `SKILL.md` states about the documented
basis this procedure rests on. It adds no procedure of its own.

## Provenance

- Filed by ASTRA 6.3 audit proposal AN2 and built on the landed
  secondary-motion stack (motion-scene-core R0–R3).
- The mechanism lives in the shared core crate's `grammar` module:
  `crates/motion-scene-core/src/grammar.rs` in the engine and
  `vendor/motion-scene-core/src/grammar.rs` in lumen — byte-identical
  copies; lumen's vendor copy is the source of truth. The module
  documentation is the reference; the skill is the operating contract.
- Format : `motion-grammar/1`. New grammar classes or
  tolerance changes are a format revision (`motion-grammar/2`), never
  a silent edit.

## Corpus evidence the grammar rests on

- ASTRA corpus evidence WS1–WS4, corpus-RE record sealed
  `6fe7d4c1…`: WS4's held fractions run 0.758–0.995 by region (hair
  0.995, brow 0.929, face 0.883, mouth 0.813, chest 0.807, eye 0.802,
  torso 0.774); WS1's Live2D face parameters are held; WS2's
  whole-model swaps are events, not curves; WS3's runtime springs are
  authored parameter sets, not clip data.
- WS3's spring record: 6/6 single-particle fits beside 0/6 chain
  admissions over 74 DynamicBone configurations in 6 parameter sets.

## The comparison reading's basis

- The user's 2026-12-16 ruling, established by the lag-reading study
  (PRESENT `bc471295…`): lag is read on the per-node absolute series
  with the position-form Q-SECO, `grammar::seco_position`, the core's
  single canonical copy of the landed gate definition; witnesses
  W1–W4 are implemented in `grammar::measure_response`.

## Validity controls 

- Battery `tests/grammar_battery.rs`: pure delay returns exactly
  +4.00 fr (tones) and +5.00 fr (broadband) at corr 1.0000; the RK4
  scalar follower's sine-fit matches the analytic physical lag within
  ±1.0 fr across regimes including gravity, the corr reading within
  ±1.5 fr where it is not period-aliased.
- Census-gate validity controls: R2 conversion ranges; the study's
  absolute corr 0.9924 / lag +0.0000 over the R3 slice.
