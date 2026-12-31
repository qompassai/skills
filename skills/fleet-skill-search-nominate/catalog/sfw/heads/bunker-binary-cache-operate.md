---
name: bunker-binary-cache-operate
description: >-
  Work with bunker, the project's Nix binary cache with
  post-quantum hybrid signing, from its current state: five
  binaries at primo /opt/bunker/bin (bunker, bunker-mcp,
  bunker-proxy, bunkeradm, bunkerd), the 8-tool MCP face
  (artifact_prune included, landed 2026-12-15) with MCP
  Tasks wiring on artifact_push + path_push, the
  triple-sign law (Ed25519 compatibility arm, advertised
  hybrid Ed25519+ML-DSA identity, SPHINCS+ third arm),
  the classical_public_key rule for stock-Nix consumers,
  file-based key custody, the bunker-proxy TLS front, and
  the production service at bunker.qompass.ai:4430 live
  since 2026-12-12. Use when a lane touches bunker
  caches, signing, custody, the bunker MCP face, the
  proxy, or the /opt install. Trigger keywords: bunker,
  bunkerd, bunkeradm, bunker-proxy, triple-sign,
  classical_public_key, narinfo, hybrid signing, SPHINCS.
compatibility: Requires primo access to the bunker install at /opt/bunker/bin with its file-based key custody, and the bunker-mcp server for the MCP face; stock-Nix consumers need the classical_public_key rule applied.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Bunker — PQ-signed Nix cache (GQ-05 refresh, 2026-12-19)

Every load-bearing fact below traces to a live artefact
read in the refresh act — primo `/opt/bunker/specs/
agent-card.json`, the primo mirror `~/.GH/Qompass/bunker`
(main @ `5710fbf`), the installed binaries' hashes, and
the mirror source for each CLI surface. Census of record:
`references/live-census-20261219.md`.

## Install status (/opt) — INSTALLED, re-verified 2026-12-19

Five binaries at primo `/opt/bunker/bin/`: `bunker`,
`bunker-mcp`, `bunker-proxy`, `bunkeradm`, `bunkerd`
(workspace version 0.1.0 — every crate in the mirror's
workspace carries `version = "0.1.0"`, and the agent card
reads version `0.1.0`). Provenance is split by build, and
the split is the current state, not a pending refresh:

- `bunkerd` + `bunkeradm`: replaced 2026-12-18 with builds
  of main `5710fbf` (the artefact-header cure, commit
  `674f286` merged by `5710fbf`). Live sha256 verified in
  this act against the deploy record: bunkerd
  `ee419267…`, bunkeradm `6fbc10ae…`. Previous binaries
  backed up at primo `/opt/bunker/bin.bak-20261218-header-cure/`.
- `bunker`, `bunker-proxy`, `bunker-mcp`: 2026-12-15 builds
  (file dates 2026-12-15; the server-crate-only header cure
  did not touch them). Backups of the pre-Dec-15 set sit at
  primo `/opt/bunker/bin.bak-20261215-112641/`, plus
  `bunker-mcp.bak-20261215-pre-name-convention` beside the
  live binary.

~~Struck (the pre-refresh claim): the four binaries from
branch `pax/bunker-candidate-signing-20261208` @ `b21a678`
plus bunker-mcp from `bb83388`, "7 tools of record", and
an 8th tool `artifact_prune` "built and gated on its
branch with its /opt refresh following" — all superseded
by the Dec-15 and Dec-18 builds above.~~

Build law, unchanged: the tree needs cargo 1.99.0
(edition 2024); a plain host toolchain (1.80.1) cannot
build it — the landing manifest records two failed plain
attempts with cause, and the Dec-18 box build likewise
ran fenix cargo 1.99.0. Build inside the tree's
`nix develop`; do not retry the plain route or downgrade
the edition.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/bunker-binary-cache-operate/SKILL.md (~2584 est. tokens)
