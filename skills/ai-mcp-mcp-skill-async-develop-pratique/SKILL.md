---
name: ai-mcp-mcp-skill-async-develop-pratique
description: >-
  Pratique — the project's enforcement gate for rule packs:
  a pure decide() core evaluates text and asset subjects
  against one loaded pack, every decision written to the
  pack's append-only audit log. Installed on the workstation at
  /opt/pratique, version 0.3.0, registry identity
  ai.qompass/pratique, 3 tools (pratique_check_text,
  pratique_check_asset, pratique_gate_status) plus an MCP
  Apps gate-status surface. Use when pratique is named,
  when a task needs a pack check, or when its surface,
  packs, or branch state must be established. Trigger
  keywords: pratique, pratique_check_text,
  pratique_check_asset, pratique_gate_status, rule pack,
  decide() gate, ai.qompass/pratique.
---

# Pratique — enforcement gate for rule packs

## What pratique is (live evidence, 2026-12-19)

- Purpose (the workstation `/opt/pratique/specs/server.json` and
  `agent-card.json`, read 2026-12-19): "an enforcement gate
  for rule packs. One process loads exactly one rule pack;
  a pure decide() core evaluates text and asset subjects
  against the pack's checks; every decision is written to
  the pack's own append-only audit log."
- Registry identity: **`ai.qompass/pratique`** — re-identified
  from `io.github.qompassai/pratique` by the user ruling of
  2026-12-14, landed on pratique main `0b56255`
  (the authoring machine `records/`).
  Publication to the external MCP Registry is user-gated
  and has NOT happened (server.json versionNote).
- Version: **0.3.0** (development register; no 1.0 claim).
  0.3.0 adds the MCP Apps gate-status surface
  (`ui://pratique/gate-status`, SEP-1865), additive only —
  tool text results are byte-identical with/without the
  extension. The installed build's specs pair was generated
  from source commit `3780c33` (gunsmith 0.6.0 card,
  2026-12-11).
- The 2026-10-28 census this skill once carried (landed
  `ffca6c9`, version 0.2.0, purpose/tools "not established",
  "no the workstation mirror exists") is **superseded in full** — the
  census gap was closed 2026-12-14. Do not quote it as
  current state; it survives only as history in the
  re-identification record.

## Surface — 3 tools

| Tool | What it does (per the installed agent card) |
|---|---|
| `pratique_check_text` | Run the loaded pack's text checks over one subject; return per-check verdicts |
| `pratique_check_asset` | Run the loaded pack's asset checks over one asset's structured metadata; return per-check verdicts |
| `pratique_gate_status` | Report the loaded pack: identity, pass, check wiring and modes, rule provenance with per-file SHA-256 hashes |

CLI subcommands on the same binary (probed 2026-12-19):
`serve`, `check-text`, `check-asset`, `check-upload`,
`status`. There is **no `--version` flag** — the binary
rejects it; take the version from the specs pair, never
from a guessed flag.

## Install and launch (the workstation)

- Install : the workstation `/opt/pratique/bin/pratique`
  (predecessors kept beside it: `records/`,
  `records/`). Specs pair: the workstation
  `/opt/pratique/specs/{server.json,agent-card.json}`;
  pack data ships under `/opt/pratique/specs/packs/`.
- Invocation (from the agent card): command
  `/opt/pratique/bin/pratique`, args
  `--pack /opt/pratique/specs/packs/qompass serve`,
  transport stdio, implementation rmcp, protocol era
  2026-07-28.
- Config: `$XDG_CONFIG_HOME/pratique/pratique.toml`
  (resolution: `--config` flag > `PRATIQUE_CONFIG` env >
  XDG file; pack: `--pack` > `PRATIQUE_PACK` > config
  `pack_dir`). The seeded config points at the qompass pack.
- Pratique is idle-off by project doctrine: it is a stdio
  server launched per client session, not a daemon. Do not
  start a standing service; a read-only state check is the
  CLI `status` subcommand against a pack, which needs no
  server.

## Rule packs and consumers

Two packs are installed under `/opt/pratique/specs/packs/`
(read 2026-12-19) — these are pratique's actual consumers:

- **qompass** (pack version 1.0.0, pass `qompass`) — the pack
  client configs launch with. Two checks, both `audit`
  mode: `name_rule` (owner-name tokens, project-docs kind)
  and `terminology` (term list). Provenance: the project-wide
  name-scrub rule (user, 2026-10-20) and the terminology
  ban (2026-10-12). A live `status` probe against this pack
  succeeded 2026-12-19 and returned both checks with their
  per-file SHA-256 hashes.

Pratique is one of four pure-`decide()` gates in the collection
(beside phlowgard, bacchetta's `gate::decide`, and its
gate). It is the general rule-pack vehicle; no record
makes it the gate for the other three, and this skill
does not claim that.

## Contracts

From the repo README (the workstation mirror, read 2026-12-19):

- `decide(pack, subject) -> GateDecision` is pure: no I/O,
  no clock, no hidden state; asset subjects have their own
  entry points (`decide_asset`, `decide_upload`) over the
  same verdict types.
- Subjects over 1,048,576 bytes are an explicit error,
  never a silent truncation. Empty text subjects are valid
  and pass every check.
- A pack that is missing, malformed, or carries an empty
  rule file fails at startup — nothing runs on a silent
  empty ruleset.
- Per-check modes: `audit` (findings report
  `would_deny: true`, overall stays allow) and `enforce`
  (findings deny). Modes are pack data plus config
  overrides — the flip mechanism is configuration only.
- The audit log records the subject's SHA-256; raw subject
  text is never written to the log.
- The engine contains no pass- or content-specific logic;
  everything rule-like is pack data. One process loads one
  pack and never merges two.

## Repo and branch state

- The workstation mirror EXISTS: the workstation `~/pratique`
  (the old skill's "no the workstation mirror" claim is false).
- Mirror checkout (read 2026-12-19): HEAD `3780c331`
  ("pratique 0.3.0 — MCP Apps gate-status surface") on
  branch `main`. This is the source
  commit the installed 0.3.0 specs pair was generated
  from — and it is **not an ancestor of main**. The apps
  branch's landing status is unlanded/parked, not landed.
- Local `main` reads `96ecdd48` (re-identification merge
  `0b56255` plus the scip recipe); `origin/main` reads
  `1a0133cd`. Local main and origin/main have diverged —
  reconcile before citing either as "main "
  beyond the identity landing.
- Main's own `Cargo.toml` still declares 0.2.0: the 0.3.0
  version lives in the apps-branch tree and the installed
  specs pair, not in a main-line version bump.

## Gate discipline

- Check modes are user-ruled pack data. The precedent:
  a pack's audit→enforce flip on all checks was
  a user ruling (2026-10-25). Never flip a mode, add a
  rule file, or edit pack data on a task's own authority.
- The deployed binary is replaced only by a named act —
  a repo landing does not silently update
  `/opt/pratique/bin/pratique`; predecessors are kept as
  `.bak-*` beside it.
- Verify pratique claims against the live artefacts —
  the /opt specs pair, the binary's CLI, the mirror tree —
  never against this skill's older text or a census note.

## Known residuals — do not paper over

1. **Untracked stale-identity pair in the mirror checkout**:
   the checkout's untracked `server.json` and
   `.well-known/agent-card.json` still declare
   `io.github.qompassai/pratique` (the apps pass's generated
   pair, never reconciled with re-identified main —
   re-identification record remainder #2, still open).
   A pass reading the checkout's working tree gets the
   superseded identity; the /opt specs pair and main carry
   the current one.
2. **Apps branch unlanded**: the installed 0.3.0 build's
   source commit `3780c33` is not on main (see Repo and
   branch state). Landing or superseding it is a named act.
3. **Local main ≠ origin/main** (`96ecdd48` vs `1a0133cd`,
   read 2026-12-19) — divergence unreconciled.
4. **No live MCP probe in this refresh**: the surface
   above rests on the installed card/server.json, the
   binary's CLI usage + `status` probe, and the mirror
   tree. A tools/list probe of the installed binary under
   the contract-testing discipline
   (`ai-mcp-mcp-skill-async-validate-server-contract`)
   remains the route to upgrade this basis.

## 

Content label: SFW. The qompass pack's rules are project
mechanism data and may be cited across qompassai tasks.
Other packs' rule data (cast lists, blocklist terms,
character models, licence records) stays in its home
collection: this skill names its checks and modes only,
never its rule contents.
