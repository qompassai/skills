---
name: ai-mcp-mcp-skill-over-mcp-async-operate-broadside
description: >-
  Broadside — the deterministic build, verify and deploy
  MCP for qompass.ai: 5 tools (broadside_status,
  broadside_live_check, broadside_build, broadside_verify,
  broadside_deploy) and 3 resources at version 0.2.0,
  registry identity ai.qompass/broadside. Every operation
  appends to the append-only broadside.receipt v1 log;
  broadside_deploy ships exactly one dist hash only
  behind a passing verify receipt for that identical
  hash, confirm:true on the call (per-call user
  confirmation, flowguard_broadside_deploy), and a live
  read-back. Use when broadside is named, when the
  qompass.ai site pipeline runs, or when a deploy,
  receipt, JWKS or canary question must be answered.
  Trigger keywords: broadside, broadside_deploy,
  broadside_verify, broadside_build, broadside_status,
  broadside_live_check, ai.qompass/broadside, dist hash,
  receipt log.
compatibility: Requires the broadside MCP server (version 0.2.0, registry identity ai.qompass/broadside) and the qompass.ai dist tree it builds; deploys additionally require the per-call user confirmation of record.
metadata:
  origin_lane: qompass
  domain: infrastructure
  content_label: cryptography, privileged-ops
---

# Broadside — build, verify, deploy qompass.ai, on receipts

## What broadside is (live evidence, 2026-12-19)

- Purpose (primo `/opt/broadside/specs/agent-card.json`
  + mirror README, read 2026-12-19): "Deterministic
  build, verify, and deploy MCP for qompass.ai: signed
  JWKS, receipts, honeypot." It builds the site,
  publishes the project's Agent Card JWKS at
  `/.well-known/jwks.json` from a signed key record, and
  carries a honeypot layer (signed canary manifests,
  injection quarantine in the fetch pipeline,
  hash-chained evidence packets — and no hack-back,
  ever).
- Version: **0.2.0** (agent card + `server.json`).
  Registry identity: **`ai.qompass/broadside`**. Note
  the server.json package identifier points at a
  `v1.0.0` mcpb release artefact — that is the package
  version, not the server version; quote each with its
  surface named.
- Protocol: MCP modern era only (2026-07-28), rmcp over
  stdio; the handler pins `supported_protocol_versions`
  to 2026-07-28 and the era guard owns the front door.
  Domain failures return as `isError` content carrying
  `{"error": msg}`. No A2A endpoint.
- **The binary ignores `--version` and `--help`** (probe
  2026-12-19: prints "ignoring unknown arg" and stays up
  as a stdio server). Take the version from the specs
  pair, never from a flag probe — and never leave a
  probe process running.

## Surface — 5 tools, 3 resources

| Tool | What it does (per `src/server.rs`, read 2026-12-19) |
|---|---|
| `broadside_status` | Read-only status: site tree git state, current dist hash, receipt-chain summary, latest build/verify/deploy/live_check receipts, key-record and honeypot-manifest state. Reads receipts; never guesses. |
| `broadside_live_check` | Read-only check of the live site against the deployed manifest: key routes, the JWKS document vs the signed key record, H1 canary-log read-back from the host access log. Appends a live_check receipt; drift and canary hits are findings, never silently absorbed. |
| `broadside_build` | Deterministic build: `cargo leptos build --release`, prerender, JWKS placement from the signed key record, canary injection (manifest signature verified before injection), dist manifest. Appends a build receipt; missing signed records fail the build's gates closed. |
| `broadside_verify` | The verify battery over the current dist: site tests, generated-data freshness, citation verification by route with the H3 injection quarantine, internal links/figures, dist manifest identity, JWKS vs the signed key record, canary integrity. Optional `dist_hash`: verify fails if the recomputed hash differs. Only an all-pass receipt makes a dist hash deployable. |
| `broadside_deploy` | Deploy exactly one dist hash (see the deploy gate). Required args: `dist_hash`, `confirm`. Optional `dry_run`: rsync `--dry-run`, no read-back attempted. |

Resources: `broadside://receipts` (receipt log,
broadside.receipt v1), `broadside://status` (same
payload as `broadside_status`), and the MCP Apps
receipt-log surface rendered from the same log
(`broadside_status` carries the UI link meta).

## The deploy gate — the consequential call

`broadside_deploy` is the fleet's most consequential
per-call surface. All four conditions, in code
(`src/server.rs`), not convention:

1. **`dist_hash` is required and non-empty** — an empty
   hash is refused before anything else.
2. **A passing verify receipt for that identical hash**
   must exist in the receipt log. A verify of any other
   hash, or a failed verify, does not make this hash
   deployable.
3. **`confirm: true` on this call** — per-call user
   confirmation by design, named in code as
   `flowguard_broadside_deploy`. A confirmation given
   for an earlier call, a different hash, or a standing
   instruction does not satisfy it: the user confirms
   this exact hash on this call.
4. **Live read-back after transfer** — deploy transfers
   by rsync, then reads back what is served and writes
   it into the deploy receipt; a failed read-back is a
   failed deploy.

Operating order is therefore always: `broadside_status`
→ `broadside_build` → `broadside_verify` (with the
expected hash) → read the verify receipt → only then,
with the user's per-call confirmation,
`broadside_deploy` → `broadside_live_check`.

## Receipts

Every build, verify, deploy and live check appends to
the append-only receipt log (`broadside.receipt` v1),
readable as the `broadside://receipts` resource.
Status answers come from receipts, never from guesses:
when a claim about the pipeline matters, cite the
receipt (kind, hash, result) it rests on. The README
states vongola consumes that log so the site pipeline
is an observed system — see residual #2 for the landed
state of that consumption.

## Config

Defaults overlaid by `BROADSIDE_*` environment variables
and CLI flags (`src/config.rs`, `src/main.rs`):
`BROADSIDE_SITE_ROOT`, `BROADSIDE_STATE_DIR`,
`BROADSIDE_BASE_URL`, `BROADSIDE_DEPLOY_TARGET`,
`BROADSIDE_SSH_KEY`, `BROADSIDE_CANARY_SIGNER_PUBKEY`.
Install of record: primo `/opt/broadside/bin/broadside-mcp`
(predecessor `.bak-20261215-xdg` beside it); specs pair
at primo `/opt/broadside/specs/`. Mirror of record:
primo `~/.GH/Qompass/broadside` (HEAD `35195322`,
2026-12-15, at census).

## Known residuals — do not paper over

1. **README tracker is stale**: the README/CHECKLIST
   tracker reads "68% — 19 of 28 gates closed — updated
   2026-11-10" while CHANGELOG records a 2026-12-11
   fleet-shape cure and the mirror HEAD is 2026-12-15.
   Do not cite the 68% figure anywhere until the
   tracker is regenerated from CHECKLIST. The mirror
   also carries an untracked
   `server.json.bak-20261117-registry`.
2. **Vongola receipt consumption is delivered-ungated**:
   CHECKLIST P3 marks the seam "delivered 2026-11-10"
   but `[~]` — the vongola-side pickup has not landed,
   so the README's "vongola consumes that log" overstates
   the landed state. Say "seam delivered, consumption
   unlanded" until the vongola side lands and is gated.
3. **`--version`/`--help` hang**: the binary ignores
   unknown args and serves stdio (residual against the
   sibling servers, which answer and exit). Version
   probes use the specs pair.
4. **No live tool call in this authoring**: the surface
   rests on the /opt specs pair, the mirror README and
   `src/server.rs` (whose in-file test
   `catalog_has_the_five_programme_tools` pins the
   five-tool catalog). No deploy, build, or verify was
   run.

## Bloch

Content label: SFW. Broadside's receipts and site
pipeline are qompassai project data; nothing here
carries NTRanch-lane material.

## Guardrails

- Preconditions: the operation appends to the append-only broadside.receipt v1 log, and a deploy's dist hash has a passing broadside_verify receipt for that identical hash before broadside_deploy is called.
- Forbidden: deploying a dist hash with no passing verify receipt for that identical hash, or a different hash than the one verified; calling broadside_deploy without confirm:true (the per-call user confirmation, flowguard_broadside_deploy); treating a build or verify result as a deploy.
- Stop conditions: verify fails or the live check disagrees with the receipt log — stop; the deploy does not proceed on a stale or mismatched receipt.
- user-escalation acts: every broadside_deploy is a per-call user-confirmation act; it is never batched, pre-approved, or carried over from a previous deploy.

## Outputs

- Artefacts: the broadside receipts — status, live-check, build, and verify receipts appended to the broadside.receipt v1 log, and, behind its gate, the deploy of exactly one verified dist hash with its live read-back.
- Homes: the append-only receipt log of record; the deployed dist is the qompass.ai site tree broadside serves.
- Formats: broadside.receipt v1 entries, quoted exactly; the dist identified by its hash.
- Verification: a deploy stands only on a passing verify receipt for the identical hash plus a live read-back after the deploy; the receipt log is the audit trail.
- Failure output: the failing receipt verbatim, naming the dist hash it failed on; no deploy is reported from a failed or mismatched verify.
