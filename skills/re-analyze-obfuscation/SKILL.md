---
name: re-analyze-obfuscation
description: >-
  Classify an obfuscation scheme from evidence, route to the
  matching existing route, and verify the result: name the scheme
  class (control-flow flattening, string encryption, name scrambling,
  VM virtualisation, per-record transforms), state confidence with
  its evidence lines, route known formats to their format skills,
  and specify the smallest deobfuscation attempt with its
  verification test for unknown classes. Use when triage or detector
  findings raise an obfuscation shape that no format skill owns.
  Trigger keywords: obfuscation, control-flow flattening, string
  encryption, VM virtualisation, deobfuscation routing, scrambled
  names.
compatibility: Requires triage output (re-triage-native-binary) and/or fathom detector findings as input; no new tooling — classification, routing and verification only.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Analyze obfuscation — classify, route, verify (only)

## Scope fence — the fence is the skill

- This skill **classifies, routes, and verifies**. It does not duplicate any format skill's transforms.
- VM virtualisation: name it and stop. No VM-reversal attempt is specified here.
- A routed-around component is never presented as penetrated (the packed-metadata skill's honesty rule, generalised).
- Dynamic/emulation routes are named as separate commissions, never performed inside this skill.

## Workflow

1. **Take evidence, not impressions.** Inputs: RE-1 triage output plus any detector findings. No classification from a bare binary.
2. **Name the scheme class from evidence.** Per class, the evidence that earns the name:
   - *Control-flow flattening* — dispatcher block shape, state variable, flattened CFG in the decompile sample.
   - *String encryption* — encrypted-string census (high-entropy blobs + a decryptor-shaped routine), absent plaintext strings where the format expects them.
   - *Name scrambling* — identifier census: scrambled-name ratio in metadata/symbols.
   - *VM virtualisation* — handler-table shape, bytecode stream, dispatch loop; evidence earns the name and the stop.
   - *Per-record transforms* — record-level entropy/structure divergence against a known stock layout.
3. **State confidence + evidence lines.** Class, confidence, and the exact evidence (counts, offsets, shapes) behind it. Low confidence is a legal output.
4. **Route.** Known format class → its existing format skill (protected-Unity, packed-metadata, PGMMV routes on their own surfaces). Unknown class → specify the smallest deobfuscation attempt: static transform inversion first, with its verification test stated *before* the attempt runs.
5. **Verify.** The attempt's output must pass its stated test — parses, decompiles, or reconciles against counts. An output that fails its test is a failed attempt, recorded as such; it is never narrated as a partial success.

## Failure modes

- A bag of transforms applied speculatively "to see what sticks" — classification first, always.
- Reporting a component the route went *around* as if it had been penetrated.

