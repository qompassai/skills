---
name: ai-mcp-mcp-skill-over-mcp-async-operate-itchpack
description: >-
  Operate itchpack, the project's itch.io packaging tool (CLI first +
  MCP face): validate a pack spec (itchpack-pack/1), run the D-1364
  §4 policy gate over declared classes, stage a deterministic
  exact-set pack with hash manifests, verify it against its manifest,
  and prepare page-payload.json — then STOP. The upload is never
  itchpack's: the staged, verified pack hands off to the user-act
  butler push documented in the custom.ntranch connector doc. Use
  when planning, packaging, or verifying an itch pack, when a policy
  gate refusal needs reading, or when preparing a release up to —
  never past — the push. Trigger keywords: itchpack, itchpack_plan,
  itchpack_package, itchpack_verify_pack, pack spec, itchpack-pack/1,
  D-1364 policy gate, pack-manifest.json, page-payload.json,
  receipt.json, exact-set staging, butler handoff.
compatibility: Requires itchpack (CLI plus itchpack-mcp) installed at /opt/itchpack/bin on primo, and a pack spec in itchpack-pack/1 form.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  domain: publishing
---

# itchpack — package to the seam, never past it

Sources of record: primo mirror `~/.GH/NTRanch/itchpack` (README
and `crates/itchpack-mcp/server.json`, read 2026-12-20 — census in
`references/census-20261220.md`); the upload route of record is
hatch `~/workspace/custom-connectors/custom.ntranch/CONNECTOR.md`.
Design of record: D-1364 (`itchpack-pack/1` spec, §4 policy gate);
build 2026-12-04 under the need-evidence sweep's Flip 4.

## The producer chain and the seam

The itch producer chain is: **pack spec → itchpack (plan → package
→ verify-pack) → staged, verified pack + prepared
`page-payload.json` → user-act `butler push` → itch page/channel
state.**

This skill covers the chain **up to the seam only**. It stops
exactly where itchpack stops: a staged, verified pack plus a
prepared `page-payload.json`. The push itself is an user act
under D-790 session discipline, documented in the
`custom.ntranch` connector doc — hand off there and stop. Do not
re-derive the push per release; the seam is documented once, here.

## What itchpack never does

Packaging only. No butler invocation, no network, no uploads, no
dashboard acts. The design's `publish` / `teardown` commands are
user-act surfaces (D-790) and are deliberately absent from this
build. `page-payload.json` is the dashboard payload **prepared for
the human act — never applied** by itchpack or by this skill.

## The three tools (MCP face mirrors the CLI one-for-one)

Installed on primo at `/opt/itchpack/bin/itchpack-mcp`. The MCP
face (`itchpack-mcp`, rmcp, modern era only, behind an era guard)
mirrors the three CLI commands one-for-one; refusals are `isError`
results carrying the CLI's exact stderr text.

| MCP tool | CLI | Inputs (server.json) | Posture |
|---|---|---|---|
| `itchpack_plan` | `itchpack plan --spec <spec.json>` | `spec_json` (required), `base_dir` (optional; relative artefact paths resolve against it, default the server's working directory) | read-only (`readOnlyHint: true`) |
| `itchpack_package` | `itchpack package --spec <spec.json> --out <dir>` | `spec_json` + `out_dir` (both required), `base_dir` (optional) | writes; `out_dir` **must not already exist** |
| `itchpack_verify_pack` | `itchpack verify-pack --pack <dir>` | `pack_dir` (required) | read-only (`readOnlyHint: true`) |

## Workflow

1. **Plan first.** Run `itchpack_plan` on the pack spec
   (`itchpack-pack/1`, the design's §5 field contract). Plan is
   read-only: structural validation, the §4 policy gate over the
   declared classes, and hashing — it reports what *would* be
   staged. Do not package a spec that has not planned clean.
2. **Read a refusal by name.** A gate refusal is the gate working,
   not an obstacle to route around. Refusals arrive as `isError`
   results carrying the CLI's exact stderr text — quote that text,
   name the refused class, and stop that branch.
3. **Package.** Run `itchpack_package` into a fresh `out_dir`
   (it must not already exist). Staging is deterministic and
   exact-set: per-channel directories, `_page-assets/` for gated
   page derivatives, plus `pack-manifest.json` (per-file sha256 +
   size + pack digest), `page-payload.json`, and `receipt.json`.
4. **Verify the artefact on disk.** Run
   `itchpack_verify_pack` against the staged directory: it
   re-proves the pack against its manifest, exact set in **both
   directions** (nothing missing, nothing extra). A pack that has
   not passed verify-pack is not a handoff candidate.
5. **Hand off at the seam.** Deliver: the staged pack path, the
   verify-pack result, the pack digest from
   `pack-manifest.json`, and the prepared `page-payload.json`.
   Then name the next act exactly: the user runs `butler login`
   (session-only, D-790) and `butler push <dir>
   ntranch/<project>:<channel>` from primo, per the
   `custom.ntranch` connector doc, and deletes `butler_creds` at
   session end. This skill never runs butler, never logs in, and
   never applies the page payload.

## The D-1364 §4 policy gate

- The gate runs over the spec's **declared classes** at plan and
  package time, inside `itchpack-core`'s `decide()`: the §4.2
  table, overrides, the D-1377 lift, and the §4.4 page sub-gate.
- **Attestation override (narrow).** A named packager's
  `presentation_attestation`, bound to the item's artefact hashes
  at resolution, lifts **only** the
  `minor_nudity_presentation_unjudged` refusal — nothing else —
  and is recorded in the manifest and the receipt. An attestation
  that does not bind to the artefact hashes, or that is offered
  against any other refusal, does not lift anything.
- Never edit a spec's declared classes, strip a class, or invent
  an attestation to get a pack through the gate. Surface the
  refusal and let the user rule.

## Determinism and manifests

Staging is deterministic exact-set: the same spec and artefacts
stage the same pack, and `pack-manifest.json` carries per-file
sha256 + size plus the pack digest. `gates/` in the mirror holds
the independent check of record — `run_gates.sh`,
`expected_manifest.py` (a hand-computed expected manifest,
independent of the engine), and `probe_mcp.py`. When a manifest
question arises, re-derive from the staged files on disk, never
from an in-memory result.

## Org of record — RULED (user ruling, 2026-12-20)

**NTRanch is itchpack's org of record** (user ruling, Matt,
2026-12-20 05:56 PT — M-12 item 2 / GQ-18b, Option 1). The
mirror of record is primo `~/.GH/NTRanch/itchpack` (moved from
`~/.GH/Qompass/itchpack` under the ruling; HEAD `6a7f97c`
verified unchanged, tree clean). The draft registry record
`crates/itchpack-mcp/server.json` names the server
`io.github.NTRanch/itchpack` (repository
`github.com/NTRanch/itchpack`) — consistent with the ruling,
it stands as-is; no registry submission has been made. The
fleet census re-files the system under NTRanch with the
mirror.

## Not this skill

- Downloading free uploads from public itch.io project pages is
  the `custom.itch-io` connector (anonymous trawl) — not
  itchpack.
- Studio profile/page edits and all butler work are
  `custom.ntranch` territory, user-gated as that doc states.
- Building a publish surface into itchpack is excluded by ruling
  (D-790 / D-1364), not a capability gap to fill.

## Guardrails

- Preconditions: the pack spec (itchpack-pack/1) has planned clean — structural validation, the D-1364 §4 policy gate over the declared classes, and hashing — before any packaging runs.
- Forbidden: invoking butler, any network act, any upload, or any dashboard act from this skill — packaging only, up to the seam; applying page-payload.json (it is prepared for the human act, never applied); packaging into an out_dir that already exists; routing around a policy-gate refusal — a refusal is the gate working, quoted verbatim and stopped on.
- Stop conditions: plan does not come back clean, or the §4 policy gate refuses a declared class — stop that branch and name the refused class.
- user-escalation acts: the butler push itself (user act under D-790 session discipline, per the custom.ntranch connector doc), and the design's publish/teardown surfaces, are user acts, never this skill's.

## Outputs

- Artefacts: the staged, verified pack — per-channel directories with pack-manifest.json (per-file sha256, sizes, pack digest), the prepared page-payload.json, and receipt.json — plus the verify-pack result and the handoff record naming the user's butler act.
- Homes: the fresh out_dir named by the package call; the handoff record lands in the calling lane's record home.
- Formats: itchpack-pack/1 artefacts in the tool's own shapes; the pack identified by its manifest digest.
- Verification: itchpack_verify_pack re-proves the pack against its manifest, exact set in both directions (nothing missing, nothing extra); a pack that has not passed verify-pack is not a handoff candidate.
- Failure output: the refusal as an isError result carrying the CLI's exact stderr text, quoted verbatim with the refused class named.
