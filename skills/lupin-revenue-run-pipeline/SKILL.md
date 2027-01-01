---
name: lupin-revenue-run-pipeline
description: >-
  Run the project revenue pipeline pair: phaedrus (research feed —
  finding_list, finding_get, research_submit, query_status,
  watchlist_list, capability_context, revenue_candidate_draft,
  feed_summary) drafts revenue-shaped findings one-way into lupin
  (revenue ledger — opportunity_list, opportunity_get,
  opportunity_submit, capability_list, capability_match,
  pipeline_summary), both lane-scoped and write-narrow by design.
  Use when filing a research finding, filing or checking a
  research query, drafting a revenue candidate, checking the
  opportunity pipeline, or matching text against the capability
  registry. Trigger keywords: lupin, phaedrus, opportunity_submit,
  revenue_candidate_draft, query_status, pipeline_summary,
  capability_match, lane scope, research feed.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  domain: business-ops
compatibility: Requires primo with the installs of record — lupin 0.1.1 at /opt/lupin/bin/lupin and phaedrus 0.4.0 at /opt/phaedrus/bin/phaedrus, both MCP over stdio accepting protocol era 2026-07-28 only; the launch data root (REVENUE_ROOT / RESEARCH_ROOT) and lane scope are verified before any result is trusted.
---

# Lupin × Phaedrus — the revenue pipeline

Phaedrus here is the research-feed **server**, not the fleet's
lead agent — same name, different thing.

Sources of record (live-verified 2026-12-19, GQ-05 refresh;
full census in `references/live-census-20261219.md`): the
installed specs at primo `/opt/lupin/specs/{agent-card.json,
server.json}` and `/opt/phaedrus/specs/{agent-card.json,
server.json}` (both generated 2026-12-10, gunsmith 0.2.0), a
live stdio probe of both installed binaries on 2026-12-19
(`tools/list` + `resources/list` agreed with the cards), and
the primo mirrors `~/.GH/Qompass/lupin` (checked out on
`pax/lupin-apps-20261209`, HEAD `38c611b`; main `41dbb82`) and
`~/.GH/Qompass/phaedrus` (checked out on
`pax/phaedrus-capability-doc-20261211`, HEAD `961c0ad`; main
`8a4da17`).

## Install of record

- Lupin: primo `/opt/lupin/bin/lupin`; phaedrus: primo
  `/opt/phaedrus/bin/phaedrus`. Both are single Rust binaries
  (rmcp), MCP over stdio, plain files under a data root — no
  database, no network listener.
- Registry names: `ai.qompass/lupin`, `ai.qompass/phaedrus`.
- Protocol era 2026-07-28 is the only version the installed
  binaries accept (probe-verified 2026-12-19).
- Do NOT probe either binary with `--version`: both ignore
  unknown args and serve stdio (the probe hangs). Version
  authority is the specs pair plus the tree's `Cargo.toml`.

## Versions — reconciled 2026-12-19

- **Lupin is 0.1.1** on every live surface: `Cargo.toml` (main
  and the apps branch), `/opt/lupin/specs/server.json`, and
  the agent card all read 0.1.1.
- **Phaedrus is 0.4.0** on every live surface: `Cargo.toml`,
  `/opt/phaedrus/specs/server.json`, the agent card, and the
  in-tree capability doc (`docs/capabilities.md`) all read
  0.4.0.
- The 1.0.0 story, resolved: lupin really was published as
  `lupin-mcp` 1.0.0 on crates.io (2026-11-15) and 1.1.0/1.1.1
  to the MCP Registry (2026-11-27; tags `v1.0.0`/`v1.1.1` and
  the CHANGELOG record it), and phaedrus likewise carried a
  1.0.0 register. Both were then deliberately reversed by the
  2026-12-01 version-legitimacy audit — lupin commit
  `8f39ff3` ("dev-register correction — lupin-mcp 1.1.1 ->
  0.1.1 (fleet batch stamp, not an earned 1.x)") and phaedrus
  commit `15dd588` ("phaedrus 1.0.0 -> 0.4.0, continuing above
  its own published 0.3.0"). The old SERVERS.md "1.0.0 release
  landing" line is that superseded publication, not the
  current version. **Never quote 1.0.0 (or 1.1.1) as the
  current version of either server**; quote 0.1.1 / 0.4.0
  with the surface named.
- One live inconsistency remains, on phaedrus's side:
  `/opt/phaedrus/specs/server.json` declares version 0.4.0
  but its `packages[]` identifier still downloads
  `phaedrus-mcp-1.0.0-linux-x64.mcpb` from the `v1.0.0`
  release tag. A registry consumer cannot tell from that
  file alone which release it installs — name both facts
  when citing phaedrus's registry record.

## The seam — one-way, draft-only, by design

- Phaedrus **never writes lupin's files.** `revenue_candidate_draft`
  returns a draft `opportunity_submit` payload; filing it in
  lupin is a separate, visible act.
- Both servers are write-narrow: `research_submit` and
  `opportunity_submit` file candidates into a **scan inbox** —
  neither touches the curated store / validated ledger.
  Promotion from inbox to ledger is a human/curation act
  outside these tools.
- `capability_match` is advisory keyword matching only. It
  never auto-aligns an opportunity.
- The query path is the same shape: `research_submit` with
  `kind: "query"` files a query and returns its candidate id
  (`QRY-<SYSTEM>-<NNN>`); `query_status` correlates that id
  (or the caller `ref` filed with it) with a curator-written
  answer. `pending` is the normal state until a human
  curates an answer — it is not a failure to retry against.

## Lane scope (Bloch mechanism, SFW statement)

- Lupin entries live in one of two lanes — Qompass (`sfw`) or
  NTRanch (`nsfw`); a caller scoped `--lane-scope sfw` can
  never see the other lane's entries. Default scope is
  `operator` (both lanes) — name the scope you launched with
  in every report; a missing entry under the wrong scope is
  a scope result, not data loss.
- Resources (live-verified 2026-12-19): lupin serves
  `revenue://ledger`, `revenue://capabilities`,
  `revenue://design`; phaedrus serves
  `research://findings`, `research://watchlist`,
  `research://design` (all text/markdown).

## Caveat — the lupin Apps board is branch-only, not live

- Branch `pax/lupin-apps-20261209` (commit `0176c73`) adds an
  MCP Apps surface to lupin: the `ui://lupin/pipeline-board`
  resource, linked from `pipeline_summary` via
  `_meta.ui.resourceUri` (source: `src/app.rs`,
  `tests/apps.rs` on that branch).
- It is **not installed**: the live binary at
  `/opt/lupin/bin/lupin` (rebuilt 2026-12-15) serves only the
  three `revenue://` resources and carries no board — the
  2026-12-10 backup binary (`lupin.bak-20261215-xdg`) is the
  one that had it. The agent card's `sourceCommit 0176c73`
  names the Apps commit, so do not cite the card as proof
  the board is live. Until the branch merges and the binary
  is reinstalled, `pipeline_summary`'s text result is the
  only pipeline view.

## Workflow

1. Survey: phaedrus `feed_summary` (expect `systems_watched`)
   and lupin `pipeline_summary` (expect `by_status`) — the two
   smoke tools of record.
2. Research side: `finding_list`/`finding_get` for curated
   findings; `watchlist_list` for venues/terms;
   `capability_context` for lupin's vocabulary (read-only).
3. Query: file a question with `research_submit`
   (`kind: "query"`), keep the returned id, and check it
   later with `query_status` — expect `pending` until a
   human curates the answer.
4. Draft: `revenue_candidate_draft` on a revenue-shaped
   finding; read the draft before filing anything.
5. File: lupin `opportunity_submit` (inbox only), then confirm
   with `opportunity_list` under the **same lane scope**.

## Data roots

- Lupin: `--root` or `REVENUE_ROOT` (default
  `~/workspace/revenue-alignment-20261019`).
- Phaedrus: `--root` or `RESEARCH_ROOT` (default
  `~/workspace/research-feed-20261019`); `--lupin-root` or
  `LUPIN_ROOT` for the read-only lupin side (default: the
  lupin root above).
- Wrong-root launches answer cleanly against the wrong store —
  verify the root before trusting an empty result.

## Guardrails

- Preconditions: both servers are the installs of record (lupin 0.1.1, phaedrus 0.4.0), the launch data root and lane scope are named, and the two smoke tools (feed_summary, pipeline_summary) answer before any filing.
- Forbidden: quoting 1.0.0 or 1.1.1 as either server's current version; treating a phaedrus draft as filed — opportunity_submit in lupin is a separate, visible act; probing either binary with --version (it serves stdio and hangs); reading a missing entry as data loss before checking lane scope and root.
- Stop conditions: a query stays pending — that is the normal state until a human curates an answer, not a failure to retry against; the agent card is cited as proof the branch-only Apps board is live — it is not installed.
- user-escalation: promotion from either scan inbox to the curated store or validated ledger is a human curation act, never a tool act in this skill.

## Outputs

- Artefacts: the survey read (feed_summary and pipeline_summary shapes), filed findings and queries with their returned candidate ids, the revenue_candidate_draft payload read before any filing, and the opportunity as filed — confirmed by opportunity_list under the same lane scope.
- Homes: the servers' own stores under the named data roots; drafts live in the conversation until the separate opportunity_submit act files them into lupin's scan inbox.
- Formats: the tools' own structured results; every report names the lane scope and data root it was read under, and versions are quoted as 0.1.1 / 0.4.0 with the surface named.
- Verification: a filing is confirmed by listing under the same scope it was filed under; an empty result is checked against root and scope before it is reported as absence.
- Failure output: the named scope, root, or version inconsistency (including phaedrus's server.json package identifier still naming the 1.0.0 download) — never a pipeline state reported from the wrong store.
