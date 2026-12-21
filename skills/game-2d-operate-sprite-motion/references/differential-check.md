# Differential check — sprite-motion

The proof step of SKILL.md §7: a landed implementation is
sampled through its real CLI and compared value-by-value
against an independent implementation of only the verified
formulas. This is the project's independent-reference
differential-check pattern applied to sprite-motion; the
pattern's home is the game-pipeline skill's verification
discipline (`ai-mcp-mcp-skill-over-mcp-async-run-fathom-game-pipeline`,
its verification-and-reconciliation procedure). This file
applies the pattern here; it does not fork the pipeline
skill's procedure. (Gap register  covers the pattern's
own disposition.)

## Procedure

1. Choose real motion data, not only synthetic fixtures:
   an upstream-authored preset clip and a real recorded
   guide are the inputs .
2. Dump the clip to a clips file through the landed
   surface (`dump-preset <name>`).
3. Sample it fractionally through the landed CLI
   (`sample`) at several progress points × every frame.
4. Evaluate any guide through `guide-eval` at a dense
   point set per channel.
5. Run the independent reference: an implementation of
   **only** the RE-2 §§1–2 formulas (for the guide, §4),
   written independently of the crate code.
6. Compare every value; report agreement as **max |diff|
   over N values**, with the build identity (binary
   version + SHA-256), machine, date, and input artefacts
   named in the record.

## Numbers  (2026-12-19, the workstation, Leg 4)

- Build: release binary `sprite-motion 0.1.0`, SHA-256
  prefix `3f6ab37e8e283dd6`, built from the workstation HEAD
  `9cbc483` (final HEAD `4486eab4…` adds only tests/fmt).
- Run preset clip (14 frames, 23 channels, 24 fps —
  upstream-authored real motion data): sampled at 7
  progress points × every frame — **2,254 channel values,
  max |diff| = 0.0** (exact).
- `Ruby.guide.json` (19 channels): evaluated at 41 points
  per channel — **779 points, max |diff| = 5.7e-14**
  (JSON decimal printing precision; the underlying values
  agree).
- The same clip was frozen to `sprite-motion/1` (spec
  hash `1b541b525d2619dd925cc5fe934802e1193b6306d68c3320eb7240f5e8318bda`),
  thawed back, sampled at the loop seam (frame 13,
  progress 0.5 — the wrap path), and registered through
  `register` into a meister-shape manifest.
- Evidence artefacts of that run: the workstation
  `~/app` (`run.json`,
  `run.frozen.json`, `ruby.guide.json`, `ref_check.py`)
  plus the command transcript in the Leg 4 record (the authoring machine
  `records/`
  §4). The reference script of that run lives in that
  seat; a new fold writes its own reference beside its
  own evidence, it does not reuse the seat script as a
  landed tool.
- Cross-checks through other surfaces, same inputs:
  lumen's own folded copy — MATCH (Run 2,254 values max
  |diff| 0.0; Ruby guide 779 points max |diff| 5.684e-14);
  the live the engine panel — MATCH (same figures).

## Reporting shape

A differential-check report names: date, machine, build
identity (version + binary hash + source HEAD), input
data (what it is and where it came from), the sampling
grid, N values compared, max |diff|, and the evidence
artefact paths. A check that sampled only synthetic
fixtures, or that compared the implementation against
itself, does not discharge this step (SKILL.md FC-5).
