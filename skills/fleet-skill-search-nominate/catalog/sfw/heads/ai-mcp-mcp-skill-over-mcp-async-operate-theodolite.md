---
name: ai-mcp-mcp-skill-over-mcp-async-operate-theodolite
description: >-
  Use theodolite, the project's headless LSP bridge MCP — 15 read tools over
  pinned LSP sessions (session_status, diagnostics, hover, definition,
  declaration, type_definition, implementation, references, document_symbols,
  workspace_symbols, completion, formatting, code_actions listing-only,
  rename_preview, session_restart), plus two apply tools under the mutation
  gate (deployed bridge.toml: mutation = "off" — read-only by config, not by
  construction). The deployed config is the project config (byte-identical to
  the repo fixture `tests/fixtures/deployed-bridge.toml`): 75 servers / 23
  checkers at the 2026-11-30 merge, extended 2026-12-22 with the diver-spec
  Python set (basedpyright, ty, pyrefly, ruff, jedi, ruff-check) and 20
  languages (Nix and Markdown first by user ruling). Use when a lane needs
  LSP diagnostics or semantics without an editor, when choosing theodolite vs
  periscope, or when a zero-diagnostics result must be verified. Trigger
  keywords: theodolite, bridge.toml, mutation gate.
compatibility: Requires theodolite installed on primo (/opt/theodolite/bin/theodolite) with the deployed project bridge.toml and the pinned LSP servers for the languages in the task.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  content_label: sfw
---


# Theodolite — headless LSP bridge

Source of record: primo `~/.GH/Qompass/theodolite` (checkout
on branch `pax/theodolite-godot-resource-20261204` @
`d8262e8`, 2026-12-13; `server.json` and the agent card dirty
in the working tree). Install of record: primo
`/opt/theodolite/bin/theodolite`, version **0.4.0** —
`/opt/theodolite/specs/server.json` and a live `initialize`
probe (serverInfo, 2026-12-19) agree. The tree `Cargo.toml`
still reads 0.3.0: the crate manifest was not restamped when
0.4.0 landed, so cite 0.4.0 from the specs/probe, never from
the manifest. Census:
`~/workspace/mcp-conformance-20261019/SERVERS.md` §theodolite.
Charter in tree: `docs/CHARTER.md` (routing vs periscope / SCIP /
phlow checks). Where this skill and the tree disagree, the tree wins.
Full census: `references/live-census-20261219.md`.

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
  clients only. The deployed primo bridge.toml carries
  `mutation = "off"`, so the surface lanes actually get is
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
  config data, not code. **Deployment history (Rule 13):** the
  full project config was displaced on primo
  `~/.local/share/theodolite/bridge.toml` by a salvo-templates
  lane's minimal Rust-only file (one bacon-ls stanza,
  2026-12-12; preserved 2026-12-22 as
  `bridge.toml.bak-20261222-minimal-rustonly`) and **restored
  2026-12-22** from the repo fixture under the user's
  Python-tooling commission, then extended in the same
  commission. The deployed config now equals the repo fixture
  (`tests/fixtures/deployed-bridge.toml` in primo
  `~/.GH/Qompass/theodolite`) — keep fixture == live; edit
  live, gate, then sync. **Displacement damage:** 54 of the 99
  binaries the restored config references were lost with the
  displaced install tree and do not exist on primo; the
  config is restored to record but those routes stay dead
  until their binaries are reinstalled (census + per-server
  control results: hatch
  `~/workspace/theodolite-python-tooling-20261222/RECORD.md`).
  **Damage cured the same evening (2026-12-22):** all 54
  binaries reinstalled at their stanza pins and re-proven
  route by route (planted-error gates through the bridge;
  three routes blocked on bridge evidence semantics with
  named unblocks, five servers own no diagnostics by
  upstream design). Live config == fixture at sha256
  `582f2489…`, repo commit `9d24294`; census:
  `references/live-census-restore-20261222.md`, record:
  hatch `~/workspace/theodolite-binary-restore-20261222/RECORD.md`.
- **Python coverage (diver spec, 2026-12-22):** diver's
  enabled Python LSPs are the requirement — `basedpyright`
  (owner; 1.40.2 via `uv tool install basedpyright`), `ty`
  (`ty server`, 0.0.7), `pyrefly` (`pyrefly lsp`, 0.45.2 —
  its stanza must carry `settings = { pyrefly =
  { displayTypeErrors = "force-on" } }` or it publishes no
  type errors), `ruff` (`ruff server --preview`), the
  `ruff-check` checker, and `jedi-language-server` kept as
  the non-owner fallback route (diver no longer enables
  jedi; disposition + reasoning in the record §1.6). All six
  routes passed M-10 planted controls 2026-12-22, as did the
  bacon-ls Rust route after the restore.
- **20 new languages (2026-12-22, user-ranked):** Nix (nil,
  nixd, statix-check, deadnix-check) and Markdown (marksman,
  markdownlint-cli2-check, ltex-ls-plus) first by ruling,
  then Haskell, Erlang, Perl, Clojure, Gleam, Crystal,
  Fortran, Solidity, SystemVerilog, OCaml, F#, Janet,
  MATLAB, Puppet, Jinja, Fennel, Elm, Nickel — each gated
  by a same-session planted control through the bridge;
  blocked slots and alternates are accounted in the record
  Part 2, not silently dropped.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-theodolite/SKILL.md (~3426 est. tokens)
