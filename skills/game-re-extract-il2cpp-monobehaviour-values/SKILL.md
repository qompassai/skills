---
name: game-re-extract-il2cpp-monobehaviour-values
description: >-
  Extract serialized MonoBehaviour field values from a Unity IL2CPP
  build, where the standard expand rung refuses because an IL2CPP build
  ships no Managed metadata to take layouts from. Route: take field
  order and types from the IL2CPP metadata slice (or Cpp2IL /
  Il2CppDumper DummyDll + script.json generated from that slice), map
  managed types to the Unity serialized layout (primitives little-endian,
  strings length-prefixed and 4-aligned, vectors as float runs, enums as
  Int32, arrays length-prefixed, nested serializable classes inline),
  and walk each instance's raw payload, emitting JSONL with every
  unmapped field explicitly marked __unmapped__ -- never dropped.
  Use when a census counts MonoBehaviour instances but every tuning
  value is an UNMEASURED placeholder. Proven instrument: yusha-prototype
  lane 2026-12-20, walker self-test PASS on a synthetic nested payload.
compatibility: Requires the title's own IL2CPP metadata slice and Cpp2IL or Il2CppDumper (DummyDll + script.json) generated from that same slice; layouts taken from any other build do not apply.
metadata:
---

# Extracting IL2CPP MonoBehaviour field values

1. **Name the refusal.** Record the rung's exact refusal ("class not
   found in Managed metadata") — it identifies the missing layout
   source, it is not a verdict that the values are unrecoverable.
2. **Layout from the slice.** The IL2CPP metadata slice already holds
   every type's fields in declaration order. Generate the TypeTree /
   DummyDll from the same slice (Cpp2IL or Il2CppDumper) so field order,
   offsets' order, and managed type names agree with the build.
3. **Walk payloads.** `il2cpp_mb_values.py` (fathom home candidate)
   walks each instance payload with the type map: primitives, strings
   (Int32 length, UTF-8, padded to 4), Vector2/3/4, Color, Quaternion,
   arrays, nested classes. Pointer/object-reference fields are recorded
   as their serialized path-id form, not dereferenced blindly.
4. **No silent drops.** A field whose type cannot be mapped is emitted
   as `{"__unmapped__": "<type>"}` and counted in the run summary; a
   class is reconciled only when its unmapped count is zero or each
   remainder is named in the closure census.
5. **Feed the build.** Recovered values replace UNMEASURED placeholders
   in the clean-room build one class at a time, each replacement citing
   the instance set it was measured from (median/range, not one scene's
   outlier).

## Guardrails

- Preconditions: the layout source is the same build's IL2CPP metadata slice (or a DummyDll + script.json generated from that slice); field order from any other build is not evidence.
- Forbidden: silently dropping a field the walker cannot map; dereferencing pointer/object-reference fields blindly; replacing an UNMEASURED placeholder from one scene's outlier instead of the measured instance set.
- Stop conditions: a class still carries unmapped fields that are neither zero nor named in the closure census — the class is reported unreconciled, not passed.
- user-escalation: none in the walk itself; values enter the clean-room build one class at a time under that build's own gates.

## Outputs

- JSONL, one record per MonoBehaviour instance, with recovered field values in the serialized-layout type map and every unmapped field emitted as {"__unmapped__": "<type>"}.
- The run summary: per-class unmapped counts, each remainder named for the closure census.
- Verification: the walker self-test on a synthetic nested payload (of record: PASS, yusha-prototype pass 2026-12-20); a class reconciles only at zero unmapped or with each remainder named. Failure output: the __unmapped__ markers and counts themselves — never an absent field.
