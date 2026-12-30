# Live census — lupin × phaedrus (2026-12-19, GQ-05 refresh)

All facts below were read live on primo in this act via
read-only `primo-ssh` commands (cat / ls / rg / git log) plus
one bounded stdio probe per installed binary (initialize
attempt + `tools/list` + `resources/list`, stdin closed,
`timeout 8`). No service was started; no binary flag probes
were used (both binaries ignore unknown args and serve stdio).

## Installed layout (primo /opt)

- `/opt/lupin/{bin,config,specs,tools}` — `bin/lupin`
  (2026-12-15 build) plus `bin/lupin.bak-20261215-xdg`
  (2026-12-10); `specs/agent-card.json` (+ `.bak-20261212-a2a`)
  and `specs/server.json`; config/ and tools/ empty.
- `/opt/phaedrus/{bin,config,specs,tools}` — same shape;
  `bin/phaedrus` and `bin/phaedrus.bak-20261215-xdg`, both
  stamped 2026-12-15.

## Cards and server.json (both generated 2026-12-10, gunsmith 0.2.0)

- Lupin card: version 0.1.1, registry `ai.qompass/lupin`,
  invocation `/opt/lupin/bin/lupin` (stdio, rmcp, protocol
  era 2026-07-28), sourceCommit `0176c73`, tools:
  capability_list, capability_match, opportunity_get,
  opportunity_list, opportunity_submit, pipeline_summary.
  server.json agrees: version 0.1.1, cargo package
  `lupin-mcp` 0.1.1.
- Phaedrus card: version 0.4.0, registry
  `ai.qompass/phaedrus`, invocation
  `/opt/phaedrus/bin/phaedrus`, sourceCommit `3fb4088`,
  tools (8): capability_context, feed_summary, finding_get,
  finding_list, query_status, research_submit,
  revenue_candidate_draft, watchlist_list.
- Phaedrus server.json inconsistency (live): top-level
  version 0.4.0, but `packages[0].identifier` is the
  `v1.0.0` release download URL for
  `phaedrus-mcp-1.0.0-linux-x64.mcpb` (with fileSha256).

## Live probe results (2026-12-19)

- Both binaries reject protocol versions other than
  `2026-07-28` (-32022, supported: ["2026-07-28"]).
- Lupin `tools/list` = exactly the card's 6 tools, with the
  descriptions the skill quotes. `pipeline_summary` carries
  no `_meta.ui` link in the live response.
- Lupin `resources/list` = 3 resources only:
  `revenue://ledger`, `revenue://capabilities`,
  `revenue://design` (text/markdown). No `ui://` resource.
- Phaedrus `tools/list` = exactly the card's 8 tools,
  including `query_status` ("Correlate a filed research
  query with its curated answer… pending, or answered").
  `research_submit` kinds: finding / roadmap / test / query.
- Phaedrus `resources/list` = `research://findings`,
  `research://watchlist`, `research://design`.

## Apps-board discrepancy (lupin)

- Branch `pax/lupin-apps-20261209` commit `0176c73`
  ("feat(apps): MCP Apps pipeline board —
  ui://lupin/pipeline-board (SEP-1865)") adds `src/app.rs`
  and `tests/apps.rs`; its `server.rs` pushes
  `app::board_resource()` into the resource catalog and
  links it from `pipeline_summary`.
- The agent card's `generatedFrom.sourceCommit` is
  `0176c73`, i.e. the card was generated against that
  branch's tree.
- The installed binary disagrees with that provenance:
  `rg -a "pipeline-board" /opt/lupin/bin/lupin` finds
  nothing, while the same search on
  `lupin.bak-20261215-xdg` (the 2026-12-10 binary) finds 4
  hits. Conclusion: the 2026-12-15 XDG rebuild replaced the
  Apps build with a non-Apps build (main has no `app.rs`).
  The board is branch-only until merged + reinstalled.

## Mirror trees (primo ~/.GH/Qompass)

- lupin: checked out `pax/lupin-apps-20261209` @ `38c611b`
  (clean); main @ `41dbb82`. `Cargo.toml` on both: name
  `lupin-mcp`, version 0.1.1, edition 2024. In-tree
  server.json = 0.1.1, identical provenance block to /opt.
  Tags: v0.1.0, v1.0.0, v1.1.1.
- phaedrus: checked out
  `pax/phaedrus-capability-doc-20261211` @ `961c0ad`
  (clean); main @ `8a4da17`. `Cargo.toml`: version 0.4.0.
  Tags: v0.1.0, v1.0.0. `docs/capabilities.md` states
  "phaedrus 0.4.0" and documents `query_status` and the
  server instructions string.

## Version history (in-tree records)

- Lupin CHANGELOG: 1.0.0 crates.io publication 2026-11-15;
  1.1.0 first MCP Registry publication 2026-11-27; 1.1.1
  crates.io README fix 2026-11-27.
- Lupin git log: `e56e4ec` publish as lupin-mcp 1.0.0;
  `8f39ff3` "chore(version): dev-register correction —
  lupin-mcp 1.1.1 -> 0.1.1 (fleet batch stamp, not an
  earned 1.x) (version-legitimacy audit 2026-12-01)" — an
  ancestor of main.
- Phaedrus CHANGELOG: single entry, 1.0.0 — 2026-10-31
  (rmcp migration + the 0.3.0 P-1 research-query path).
- Phaedrus git log: `15dd588` "chore(version):
  dev-register correction — phaedrus 1.0.0 -> 0.4.0,
  continuing above its own published 0.3.0
  (version-legitimacy audit 2026-12-01)" — on main;
  `99d0b1f` added `query_status` to the card ("live surface
  8 tools, card claimed 7").
- Reconciliation: the 1.0.0/1.1.x publications happened and
  were then deliberately de-registered as unearned batch
  stamps. Current version of record = the corrected
  dev-register values (lupin 0.1.1, phaedrus 0.4.0), agreed
  by every live surface. This is a resolved history, not a
  live contradiction — hence no premise stop; the residual
  is the phaedrus server.json package identifier above.
