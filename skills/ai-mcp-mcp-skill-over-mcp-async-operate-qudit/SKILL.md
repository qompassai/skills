---
name: ai-mcp-mcp-skill-over-mcp-async-operate-qudit
description: >-
  Qudit — Qompass AI's PC/laptop builder for SMB on-prem
  workstations, microservers and AI rigs: 6 tools
  (build_quote, build_validate, catalog_get_part,
  catalog_list_laptops, catalog_list_parts, qudit_status)
  at version 0.1.0, registry identity ai.qompass/qudit,
  over qudit-core — a parts catalog with per-record
  source citations, laptop repairability facts,
  build-script validation against the compatibility
  engine, and build-sheet generation. The same binary
  serves an A2A face (a2a-serve, loopback HTTP) and a
  paths doctor verb. Invocation is fail-closed: the
  --catalog requirement and XDG config defaults are
  part of operating it. Use when qudit is named, when a
  build sheet, compatibility validation, catalog or
  repairability question must be answered, or when its
  pricing-provider state matters. Trigger keywords:
  qudit, qudit-mcp, build_quote, build_validate,
  catalog_list_parts, catalog_list_laptops, qudit_status,
  ai.qompass/qudit.
---

# Qudit — the PC/laptop builder, catalog-first

## What qudit is (live evidence, 2026-12-19)

- Purpose (the workstation `/opt/qudit/specs/agent-card.json` +
  mirror README, read 2026-12-19): "Qompass AI's
  PC/laptop builder for SMB on-prem workstations,
  microservers, and AI rigs" — an MCP server over
  `qudit-core`: the parts catalog with per-record source
  citations, the laptop selector's repairability facts,
  build-script validation against the compatibility
  engine (socket, memory generation, PCIe pass budget,
  PSU headroom, and the rest of the rule family), and
  build-sheet (quote) generation.
- Version: **0.1.0** on every surface read (agent card,
  `server.json`, binary usage). Registry identity:
  **`ai.qompass/qudit`**.
- Faces on the one binary `qudit-mcp`: MCP over stdio
  (rmcp, modern era only 2026-07-28), an **A2A face**
  (`a2a-serve`, JSONRPC over loopback HTTP) that runs
  build-sheet generation as A2A tasks, and the `paths`
  doctor verb (XDG resolution read-out). Usage:
  `qudit-mcp [serve | a2a-serve | paths] [--catalog <dir>]
  [--a2a-port <n>]`.
- Workspace (mirror README): `qudit-core`, `qudit-mcp`,
  `qudit-tui`, `qudit-gui`, `qudit-parity`. Only
  `qudit-mcp` is installed at `/opt/qudit/bin` — the
  TUI/GUI/parity build-and-install state is unrecorded
  (residual #3).

## Surface — 6 tools

| Tool | What it does (per the agent card) |
|---|---|
| `catalog_list_parts` | List catalog parts (the 13-file TOML catalog: cases, coolers, cpus, gpus, laptops, memory, modules, motherboards, network, peripherals, psus, rules, storage) |
| `catalog_get_part` | Fetch one part record, with its source citations |
| `catalog_list_laptops` | List laptops with the selector's repairability facts |
| `build_validate` | Validate a build script against the compatibility engine's rule family |
| `build_quote` | Generate the build sheet (quote) for a build script |
| `qudit_status` | Server/catalog status — the first call when provider or catalog state is in question |

## Invocation — the fail-closed catalog requirement

- **The server needs its catalog.** The launch carries
  `--catalog <dir>`; the catalog  is the
  13-file TOML set in the mirror (`catalog/`) and the
  installed config at the workstation `/opt/qudit/config/`. A
  launch without a resolvable catalog is a fail-closed
  startup problem, not a degraded mode — do not invent
  an empty catalog to get the server up.
- **XDG config defaults** (mirror commits `439de5a`,
  `dd457df`): config resolves per the collection XDG
  standard. The `paths` verb is the doctor: a bare
  `qudit-mcp` run on the workstation (2026-12-19) printed the
  resolution — install_mode user, config
  `~/.config/qudit/qudit.toml` (source: xdg config
  home), data catalog `~/.local/share/qudit/catalog`
  (source: the config file's `catalog_dir`). Read
  `paths` output before arguing about where a given
  install reads its catalog from.
- Install : the workstation `/opt/qudit/bin/qudit-mcp`
  (predecessors `records/*`, `records/`,
  `records/` beside it). Specs pair:
  the workstation `/opt/qudit/specs/{server.json,agent-card.json}`.
  Mirror : the workstation `~/qudit`, main
  HEAD `dd457df` (2026-12-16, "add paths doctor verb").

## Pricing-provider honesty

A `build_quote` answer's prices are only as live as
their provider, and **nothing on the surface says which
provider priced a quote** (mirror RECORD.md vendor
census, read in the grill pass):

- **Best Buy**: adapter built, keyed by an
  user-supplied `QUDIT_BESTBUY_API_KEY`; absent key →
  typed `MissingCredential`, not a silent zero.
- **eBay**: credentialed path is a stub.
- **Amazon PA-API**: retired 2026-05-15; the stub
  returns Unavailable.
- **Newegg**: no public API; stub.

Operating rule: never present a quote's price as a live
market price without naming its provider state. If the
price provenance matters to the decision, say which of
the four states above it rests on — or that it could
not be established — in the same breath as the number.

## Known residuals — do not paper over

1. **Card stamp lag**: `/opt/qudit/specs/agent-card.json`
   was generated 2026-12-15 from sourceCommit `330edff`;
   mirror main is two surface-changing commits ahead
   (`439de5a` XDG defaults, `dd457df` paths verb) and
   the mirror working tree carries uncommitted
   `server.json` / `.well-known/agent-card.json`
   modifications. The card does not list the `paths`
   verb its own binary exposes. Regeneration from the
   installed binary is the cure; until then the binary's
   usage line outranks the card on verbs.
2. **Provider state invisible on the surface**: the
   EVALUATE item  proposes surfacing provider
   state (live/stub/unavailable, price age, STALE flag)
   in `qudit_status`. Until it lands, the Pricing
   section above is the operator's only map.
3. **TUI/GUI/parity install state uncensused**: the
   workspace presents five crates; /opt carries only
   `qudit-mcp`. Do not claim the TUI or GUI is installed
   anywhere.
4. **No live MCP tools/list probe in this authoring**:
   the surface rests on the /opt specs pair, the binary
   usage + `paths` output, and the mirror README/RECORD.

## 

Content label: SFW. Qudit is a qompassai system; its
catalog and quote data are the caller's own working data.
