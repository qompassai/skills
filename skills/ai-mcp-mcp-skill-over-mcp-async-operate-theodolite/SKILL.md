---
name: ai-mcp-mcp-skill-over-mcp-async-operate-theodolite
description: >-
  Use theodolite, the project's headless LSP bridge MCP — 15 read tools over
  pinned LSP sessions (session_status, diagnostics, hover, definition,
  declaration, type_definition, implementation, references, document_symbols,
  workspace_symbols, completion, formatting, code_actions listing-only,
  rename_preview, session_restart), plus two apply tools under the mutation
  gate (deployed bridge.toml: mutation = "off" — read-only by config, not by
  construction). The deployed config is the estate config (byte-identical to
  the repo fixture `tests/fixtures/deployed-bridge.toml`): 75 servers / 23
  checkers at the 2026-11-30 merge, extended 2026-12-22 with the diver-spec
  Python set (basedpyright, ty, pyrefly, ruff, jedi, ruff-check) and 20
  languages (Nix and Markdown first). Use when a task needs LSP diagnostics or
  semantics without an editor, when choosing theodolite vs periscope, or when
  a zero-diagnostics result must be verified. Trigger keywords: theodolite,
  bridge.toml, mutation gate.
---

# Theodolite — headless LSP bridge

Source : the workstation `~/theodolite` (checkout
on branch `main` @
`d8262e8`, 2026-12-13; `server.json` and the agent card dirty
in the working tree). Install : the workstation
`/opt/theodolite/bin/theodolite`, version **0.4.0** —
`/opt/theodolite/specs/server.json` and a live `initialize`
probe (serverInfo, 2026-12-19) agree. The tree `Cargo.toml`
still reads 0.3.0: the crate manifest was not restamped when
0.4.0 landed, so cite 0.4.0 from the specs/probe, never from
the manifest. Census:
`records/` §theodolite.
Charter in tree: `docs/CHARTER.md` (routing vs periscope / SCIP /
phlow checks). Where this skill and the tree disagree, the tree wins.
Full census: `records/`.

## Posture — read-only by deployed config, not by construction

- **15 read tools** (live probe of the deployed config,
  2026-12-19): `session_status`, `diagnostics`, `hover`,
  `definition`, `declaration`, `type_definition`,
  `implementation`, `references`, `document_symbols`,
  `workspace_symbols`, `completion`, `formatting`,
  `code_actions`, `rename_preview`, `session_restart`.
  There is **no** generic LSP-method tool, no `edit_file`,
  no `workspace/executeCommand` passthrough. `code_actions`
  lists only — payloads are never returned and never
  executed. `rename_preview` previews; it never applies.
  `formatting` returns edits; it does not write files.
- **Two apply tools exist in the tree** — `code_action_apply`
  and `rename_apply` (CHARTER.md, README.md) — registered
  only under the mutation gate: `mutation = "off"` (the
  default) registers none; `mutation = "gated"` with a
  non-empty `mutation_allowlist` registers them for named
  clients only. The deployed the workstation bridge.toml carries
  `mutation = "off"`, so the surface tasks actually get is
  read-only **by that config line** — check it as part of
  any gate; a config change, not a code change, is what
  would open the apply surface.
- An MCP Apps surface rides along at 0.4.0:
  `ui://theodolite/session-board` (SEP-1865) renders the
  pinned sessions and per-file diagnostics for hosts that
  support it; all tool text results are unchanged by it.
- Theodolite owns its own pinned server sessions and never
  touches an editor. Periscope is the opposite (answers through
  the human's live Neovim). Need the human's actual editor
  state → periscope. Need editor-free, reproducible gates →
  theodolite.
- Launch: `theodolite --config <bridge.toml>`; servers are
  config data, not code. **The deployment  is
  narrower than the server's capability:** the workstation
  `~/.local/share/theodolite/bridge.toml` (header: "Minimal
  Rust-only deployment… for the salvo-templates pass
  (2026-12-12)") configures exactly **one** server —
  bacon-ls 0.32.0, Rust only, `diagnostics_owner = true`,
  `readiness = "immediate"`, `ready_timeout_ms = 300000`.
  rust-analyzer / lua-language-server / serve-d are
  configurable in principle but **unconfigured in the
  deployed bridge** — a task reaching for Lua or D
  diagnostics through the deployed bridge gets nothing.

## The zero-diagnostics trap (project-proven, do not relearn)

- Theodolite speaks MCP on stdio, not LSP — a raw LSP client
  gets silence (its `initialize` never answers). FC-5,
  2026-12-18, was this trap. Drive diagnostics gates via MCP
  `tools/call diagnostics` against
  `/opt/theodolite/bin/theodolite` with config
  `~/.local/share/theodolite/bridge.toml` (the
  `theodolite_check.py` pattern), always with a same-session
  planted-E0308 positive control **and** a known-clean control
  file, so a zero is a verified zero.
- A zero count is VERIFIED only with a same-session-shape
  positive control: plant a known error (e.g. E0308), see it
  reported, restore byte-identical, see zero again. A clean
  result without its control is UNVERIFIED, not PASS
  (verifier clause).
- Rust route: ~~the locations file must exist and be current
  **when the session starts** — mid-session creation is not
  picked up. Producer first (`bacon --headless -j bacon-ls` or
  editor bacon), then theodolite.~~ **Superseded 2026-12-18:**
  the current stack (theodolite 0.4.0 + bacon-ls 0.32.0) needs
  no `.bacon-locations` producer pre-step — the Nov-era
  producer-first rule is obsolete (diagnosis 2026-12-18: the
  passing MCP sessions ran with no locations file present).
  **Scope correction 2026-12-19 (GQ-16 evaluation, Rule 13):**
  that supersession overgeneralized. It holds only where a
  bacon producer run has already completed for the workspace
  (producer history: a settled `.bacon-locations` at session
  start, or a warm backend from an earlier session — the
  passing sessions the diagnosis rested on all had one). For
  a workspace with **no producer history — every fresh
  worktree** — ~~producer-first is **reinstated**: run
  `bacon --headless -j bacon-ls` to build-finished in the
  worktree BEFORE the first theodolite session there.~~ A first
  session's own background bacon recreating the file
  mid-session does not make that session's reads live
  (Battery E behaviour, `REVIEW.md` in
  `records/`), and
  the bridge config's `readiness = "immediate"` means the
  bridge never waits for the backend. Evidence: the four
  HELD-UNTESTED zeros of 2026-12-19 (avatar-transfer lumen +
  sprite-motion lumen fold sprite panel) are
  all no-producer-history workspaces — and all four are also
  large full-workspace branch worktrees, while the same day's
  passing gates (Dayzuke standalone crate, Dayzuke
  lumen-main, fathom sealed-archive seat) were small crates
  or mirror checkouts; workspace shape and producer history
  are the two variables the evidence separates on, and the
  owed reproduction pass varies scale directly. Full
  evaluation: the authoring machine
  `records/` §GQ-16.
  **Struck as a cure 2026-12-20 (M-10 reproduction, Rule 13):**
  the producer-first reinstatement above does not survive the
  settling reproduction. Producer history — of the root
  workspace, of the subject's own workspace, settled before
  the session, or landed mid-session — never made a session
  report a diagnostic the producer demonstrably produced
  (arms i-c/i-t: a settled, grep-verified control-containing
  export on disk; a fresh session still read 0 in ~0.5 s; in
  the no-producer arms the in-session backend never started a
  cargo job at all). The loss sits in the bridge/session leg,
  not in producer history, export timing, target warmth, or
  the wrapper pin. Full record: the M-10 addendum in the authoring machine
  `records/`.
- **Interim law (2026-12-20, until the bridge defect is
  isolated and cured):** a theodolite zero is **UNTESTED**,
  not evidence of zero diagnostics. No pass may cite a
  theodolite zero as a gate pass unless the same session first
  registered a planted control (control reported → restored
  byte-identical → zero). Until the bridge/session defect is
  isolated and cured, the verification  for Rust
  work is the cargo gate set (build / test / clippy, as the
  commission specifies); theodolite output is advisory only.
  bacon-ls ≥0.23 engages its
  Bacon backend only via `initialization_options
  { useBaconBackend = true }`; single-line `line_format` only.
  Full record: `records/`.
- `session_status` printing `not_started` is not a failure signal.
- Treesitter/LSP caches lag buffer edits: after a rewrite,
  verify extracted ranges against fresh parses before trusting
  positions (AGENTS.md treesitter staleness note).

## Gates

- Before citing diagnostics in a gate: the same session must
  first have registered a planted control (interim law,
  above) — a zero from a session that never registered its
  control is HELD-UNTESTED, never a pass — plus
  `session_status` recorded, config path
  named, and the deployed config's `mutation = "off"` line
  confirmed when the gate's claim depends on the read-only
  posture. Record gates TRIPPED / HELD-UNTESTED / NOT RUN.
- Suite counts are version-stamped, never floated: the
  0.3.0-era figures (152/0 in a programme brief at the old
  main pin; SERVERS.md's 0.2.1 cut was 91/0) do not describe
  the 0.4.0 binary — re-measure before quoting any count
  against it.

## 

SFW mechanism only; this server and skill are qompassai-side.
