---
name: ai-mcp-mcp-skill-over-mcp-async-operate-wannier
description: >-
  Work with wannier, the Qompass sibling of boudoir: a
  deterministic CLI scaffolder over the Qompass template catalogue
  AND an rmcp MCP server (the boudoir-pattern five tools over
  wannier's own catalogue; the CLI stays whole as the hand
  surface). Installed at /opt/wannier (0.4.0, verified
  2026-12-19). Use when scaffolding from the Qompass catalogue,
  checking wannier's surface state, or citing the Bloch split
  (Qompass scaffolds and catalogue here; the other lane's
  templates live in boudoir). Trigger keywords: wannier, Qompass scaffolder,
  catalogue, template, boudoir sibling, flake.
compatibility: Requires wannier 0.4.0 installed at /opt/wannier on primo with its Qompass template catalogue resolvable.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Wannier — Qompass scaffolder + MCP (installed, verified 2026-12-19)

## Install status (/opt) — INSTALLED, verified 2026-12-19

~~Superseded state struck 2026-12-19 by the GQ-05 refresh:
"0.2.0, verified 2026-12-08", branch
`pax/wannier-mcp-20261208` @ `3432001`, catalogue "83
entries, 3,191 files" at `/opt/wannier/specs/catalogue`.
None of that is current.~~ The live state, read firsthand
from primo in the refresh act (see
references/live-census-20261219.md):

- Binary: `/opt/wannier/bin/wannier`, `--version` =
  `wannier 0.4.0`, sha256
  `675b78c01d4e54fae2571a5c2459bfbcfed5da72b34ace676177e7a68cedc056`.
  0.4.0 is the development register (server.json: "two-register
  versioning: no 1.0 claim"); it adds the MCP Apps catalogue
  browser (see Surface).
- Specs pair: `/opt/wannier/specs/agent-card.json` and
  `/opt/wannier/specs/server.json`, both generated
  2026-12-15 by gunsmith 0.7.0 from sourceCommit `619c7be`,
  registry name `io.github.qompassai/wannier`, version 0.4.0.
  The card's sourceCommit matches the primo mirror HEAD
  `619c7be36e20507174981718ecb995e8ab8bde90` (see Repo state).
- Catalogue: **127 entries**, live count from
  `wannier catalogue list`. The catalogue of record NO
  LONGER lives under /opt: it moved 2026-12-16 (XDG tranche
  T2) to primo `~/.local/share/wannier/catalogue`
  (`catalogue.yml` + `cells/`, 4,705 files). The old path
  `/opt/wannier/specs/catalogue` is now a tombstone FILE —
  a stale `--root` / `$WANNIER_ROOT` pointing there fails
  loudly on purpose; do not cite it as the catalogue home.
- Resolution: `wannier serve` and the `wannier catalogue`
  hand surface read the server config at
  primo `~/.config/wannier/wannier.toml`, which pins
  `catalogue_root` to the XDG data home above; `--root` /
  `$WANNIER_ROOT` override it. Without a config pin,
  resolution falls through to the nearest ancestor of the
  working directory carrying `catalogue.yml`.
- History that explains the jump: the 2026-12-15 refresh
  (hatch `~/workspace/wannier-refresh-20261215/RECORD.md`)
  took the installed catalogue 90 → 116 entries at 0.4.0
  and freeze-verified the `gpui/dual-app` cell; the
  2026-12-16 XDG move and later enrolments took it to the
  live 127.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-wannier/SKILL.md (~2105 est. tokens)
