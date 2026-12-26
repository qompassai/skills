---
name: ai-mcp-mcp-skill-over-mcp-async-groom-strand-hair
description: >-
  Author strand hair for lumen factory characters as frozen groom spec data: per-lock guide polylines, strand counts, curl turns and helix radius, and tint as a style id, expanded deterministically by build_groom and identified by groom_digest, anchored on the factory head and checked against the construction envelope. Use when hair must be specified and reproduced exactly, derived from a factory head, or refused as out of envelope. Trigger keywords: lumen-factory groom, GroomSpec, LockSpec, build_groom, groom_digest, envelope_check.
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
