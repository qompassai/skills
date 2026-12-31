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
  content_label: sfw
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


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/lupin-revenue-run-pipeline/SKILL.md (~1853 est. tokens)
