# Broadside — live census of record, 2026-12-19 (GQ-15 first skill)

## Artefacts read

1. **primo `/opt/broadside/specs/agent-card.json`** —
   name Broadside, version 0.2.0; description
   "Deterministic build, verify, and deploy MCP for
   qompass.ai: signed JWKS, receipts, honeypot… deploy
   ships exactly one dist hash and only behind a passing
   verify receipt for that identical hash, a per-call
   confirmation, and a live read-back"; interface url
   `/opt/broadside/bin/broadside-mcp`; no A2A endpoint;
   card skill entries group build/verify/deploy and
   status/live_check.
2. **primo `/opt/broadside/specs/server.json`** — name
   `ai.qompass/broadside`, version 0.2.0; package
   identifier is the v1.0.0 mcpb release URL (package
   version ≠ server version — SKILL.md names both).
3. **primo `/opt/broadside/bin/`** — `broadside-mcp`
   installed (+ `.bak-20261215-xdg`).
4. **primo mirror `~/.GH/Qompass/broadside/README.md`** —
   purpose, receipt log (`broadside.receipt` v1),
   vongola-consumes claim, honeypot layer, the stale
   68% tracker line (2026-11-10), Apache-2.0.
5. **primo mirror `src/server.rs`** — the five tool
   definitions verbatim (descriptions quoted in
   SKILL.md's table), the deploy handler (empty
   dist_hash refused; confirm read from the call;
   `flowguard_broadside_deploy` named in the deploy
   description), the 3 resources (`broadside://receipts`,
   `broadside://status`, the Apps receipt-log surface),
   era pinning to 2026-07-28, `isError {"error": msg}`
   domain-failure shape, and the
   `catalog_has_the_five_programme_tools` test.
6. **primo mirror `src/config.rs` + `src/main.rs`** —
   the `BROADSIDE_*` env surface (SITE_ROOT, STATE_DIR,
   BASE_URL, DEPLOY_TARGET, SSH_KEY,
   CANARY_SIGNER_PUBKEY) with CLI equivalents.
7. **primo mirror git** — HEAD `351953221beda3…`
   2026-12-15 ("scip: add standard SCIP recipe");
   untracked `server.json.bak-20261117-registry`.
8. **Lane record** hatch
   `~/workspace/fleet-grill-evaluation-20261219/L15-broadside-buccaneer-itchpack-ontrack.md`
   — the ADD-CANDIDATE evidence, the `--version` hang
   probe (rc 124 at 5 s, 2026-12-19), and the CHECKLIST
   P3 delivered-ungated seam finding.

## Not done in this census

- No broadside tool was called; no build, verify, deploy
  or live check was run.
- CHECKLIST.md was cited through the lane record, not
  re-read in full in this act.
- No primo file was written; no service was started.
