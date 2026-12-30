---
name: ai-mcp-mcp-skill-over-mcp-async-groom-strand-hair
description: >-
  Author strand hair for lumen factory characters as frozen groom spec data: per-lock guide polylines, strand counts, curl turns and helix radius, and tint as a style id, expanded deterministically by build_groom and identified by groom_digest, anchored on the factory head and checked against the construction envelope. Use when hair must be specified and reproduced exactly, derived from a factory head, or refused as out of envelope. Trigger keywords: lumen-factory groom, GroomSpec, LockSpec, build_groom, groom_digest, envelope_check.
compatibility: Requires lumen-factory (crates/lumen-factory, the groom module — build_groom, groom_digest, envelope_check, anchor_on_head) in the lumen tree.
metadata:
  content_label: sfw
  covers_tools:
    - lumen-factory groom
    - build_groom
    - groom_digest
  generated_from: character-production adaptation landings, 2026-12-25
---

# Groom strand hair as frozen spec (lumen-factory)

Registered skill **SK-0723**. The system of record is
`crates/lumen-factory/src/groom.rs`. Hair is data first: a `GroomSpec` of
`LockSpec` records that the factory expands deterministically. If a groom
cannot be rebuilt byte-identically from its spec, it is not authored —
it is accumulated.

## The spec

Per lock: a guide polyline (metres), a strand count, curl turns plus
helix radius (mm), and a tint **style id** — no raw colours live in the
groom; colour belongs to the style layer. `build_groom` expands locks
with golden-angle disc offsets rotated by the curl along the guide.
`groom_digest` is the SHA-256 identity of a build. `anchor_on_head`
anchors head-local guides on a factory character's Head joint.

Bounds fail closed: locks, strands per lock, guide points, and curl
ranges are all capped, and out-of-range values refuse by name.

## Procedure

1. **Author or derive the spec.** Write `LockSpec` records deliberately,
   or anchor guides on the factory head with `anchor_on_head`.
2. **Build twice.** `build_groom` on the spec, then again — the digests
   must match. Freeze/thaw the spec through JSON and build a third time;
   the digest must still match. A groom that changes across a roundtrip
   was never frozen.
3. **Check the envelope.** `envelope_check` reads the built groom against
   the Class A construction envelope (hair mass band of record: 5,951–
   14,975 hair triangles, read through the segment-count proxy stated in
   the module). Out-of-envelope grooms refuse by name — the gate groom of
   record (12 locks × 100 strands × 8 segments = 9,600 segments, >100 m
   total strand length) reads inside the band; a sparse groom
   (2 strands/lock) is refused.
4. **Record** the spec, its digest, the envelope reading, and the strand
   totals. The digest is the groom's name in every later conversation.

## Limits, stated plainly

The envelope's segment count is a triangle-count proxy for hair mass —
the mapping is stated in the module, not hidden. Groom strands are not
yet emitted into the factory GLB; the landed surface is the spec, the
deterministic build, and the digest.

## Guardrails

- Preconditions: the spec is authored as data first — a GroomSpec of LockSpec records (guide polyline, strand count, curl turns and helix radius, tint as a style id) — before any build is claimed.
- Forbidden: a raw colour in a LockSpec — tint is a style id, colour belongs to the style layer; claiming a groom whose digest changes across a build or a JSON freeze/thaw roundtrip (it was never frozen); presenting an out-of-envelope groom as acceptable — envelope_check refuses by name and the refusal stands.
- Stop conditions: the two builds' digests disagree, or the freeze/thaw third build's digest moves — stop and find the field that did not survive before the groom is used; or a bound (locks, strands per lock, guide points, curl range) refuses by name — the spec is out of bounds, not the gate.
- Owner-escalation acts: changing the Class A envelope band of record, and any visual verdict on a built character's hair, are the Owner's acts.

## Outputs

- Artefacts: the groom as frozen spec data — the GroomSpec, its groom_digest (the SHA-256 identity of the build), the envelope_check reading, and the strand totals.
- Homes: the calling lane's record home and the factory spec homes in the lumen tree; the digest is the groom's name in every later conversation.
- Formats: the GroomSpec as JSON-frozen data; the digest as its SHA-256 hex.
- Verification: build twice and once more after a JSON freeze/thaw — all three digests must match; the envelope reading is recorded against the Class A band (5,951–14,975 hair triangles through the segment-count proxy stated in the module).
- Failure output: the refusal by name (bound or envelope) with the offending value; no groom is issued on a failed digest or envelope check.
