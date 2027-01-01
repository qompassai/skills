---
name: ai-mcp-mcp-skill-over-mcp-async-operate-seahawk
description: >-
  Operate seahawk, the estate's authenticated MCP broker:
  Unreal Engine's built-in MCP behind token auth and
  class curation (read/write/execute, execute default-deny),
  the S4 computer-use provider, the Blender provider packs, and
  the TargetAdapter packs (Unity, Godot, generic-GUI floor) —
  all under an append-only op log. The deployed primo config
  serves the full 42-tool profile by default; the core profile
  is 4 tools. Use when brokering editor or GUI actions through
  seahawk, enabling an execute-class tool, or auditing what was
  applied. Trigger keywords: seahawk, broker, agent_token,
  operator_token, execute default-deny, op log, tool_profile,
  code.feedback, target.list, seahawk_fetch.
compatibility: Requires seahawk on primo (install of record /opt/seahawk/bin/seahawk) with its deployed token-auth config and the target provider pack the task names.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  domain: game-development
  content_label: privileged-ops
---

# Seahawk — authenticated broker (UE MCP + computer use)

Sources of record: primo `~/.GH/Qompass/seahawk`; install of
record primo `/opt/seahawk/bin/seahawk` (live stdio probes
2026-12-19: `server/discover` era 2026-07-28, tools/list at
both profiles). Census SERVERS.md §seahawk (longest entry in
the manifest — read it before acting). Full census:
`references/live-census-20261219.md`.

**Version care — there is no single version of record, and
the surfaces must be named, not averaged.** The primo
checkout sits on branch `pax/crates-mcp-names-20261117` @
`6e05a09` (2026-12-10; `server.json` and the agent card dirty
in the working tree) — not main. On that checkout:
`server.json` top-level reads **0.3.1** (the same register
origin/main now carries in both its `server.json` and its
`Cargo.toml`), `server.json`'s package entry reads **1.2.0**
(the legacy release line; git tags run to v1.3.1 on other
commits), and the checkout `Cargo.toml` reads **1.0.2**. The
/opt specs (gunsmith 0.7.0, 2026-12-15, from `6e05a09`)
repeat the same split. The modern-era `server/discover`
response carries no `serverInfo` version, so no probe can
settle the stamp: quote a version only with its surface
named, and treat a one-act restamp of the tree's surfaces as
owed work, not as a fact to paper over.

## Why it exists

Epic's editor MCP server is powerful and completely
unauthenticated — any local process reaching its loopback
port gets the full surface including in-editor Python.
Agents never touch that raw server; seahawk is the only route.

## Controls (the contract)

- **Agent auth:** every `tools/call` carries the agent token
  in `_meta["seahawk/agent_token"]` (SHA-256 digests,
  constant-time compare, stripped from the frame, refusals
  logged). Missing/wrong: typed `-32001`. Legacy `initialize`
  refused `-32022` (era guard + sequencer: one settle at a
  time, in order).
- **Class curation:** every downstream tool is classified
  read / write / execute from the verified S0 census.
  Unclassified tools are withheld from `tools/list` and
  refused on call.
- **Execute default-deny:** execute-class tools are refused
  unless the operator enables the specific tool in policy
  **and** the call carries a distinct operator token in
  `_meta["seahawk/operator_token"]`. Enabling a class is not
  a thing; enabling is per-tool, in the TOML config. (The
  deployed primo config's `execute_enabled` list names ten
  tools, incl. `unity.run_method` and `godot.run_script`.)
- **Op log:** every brokered call and refusal appends one JSON
  line (tool, class, SHA-256 of canonical arguments, outcome,
  downstream latency). Raw argument values are never logged.
  This is the non-idempotency record — audit from it, not
  from memory.
- **Profiles:** resolution is `--profile` over
  `$SEAHAWK_TOOL_PROFILE` over the config file's
  `tool_profile` over the code default `core`. **Core = 4
  tools** (`seahawk_status`, `seahawk_surface`,
  `seahawk_oplog`, `target.list`; live-probed 2026-12-19).
  **Full = 42 tools** (live-probed 2026-12-19). The deployed
  primo config (`~/.config/seahawk/seahawk.toml`) sets
  `tool_profile = "full"` and the agent card wires
  `--profile full`, so **the deployment of record serves the
  full profile by default** — never present core/bare as the
  deployed default, and never quote the old 1.2.0 token
  counts (4 tools / 473 tok, 38 tools / 8,519 tok) as the
  current surface.
- **Static vs downstream-dynamic surface:** the 42 full-profile
  tools are the static pack surface — housekeeping
  (`seahawk_*`, `target.list`), `gui.*` (3), `code.feedback`,
  `blender.*` (26), `unity.*` (4), `godot.*` (3). **No Unreal
  tool is in the static list:** UE tools are brokered
  dynamically from Epic's in-editor MCP (deployed config
  `[downstream] url = "http://127.0.0.1:8123/mcp"`) once a UE
  editor connects, and are classified as they appear.
- **`code.feedback` is a broker-of-brokers dependency:**
  seahawk's diagnostics/lint/format answers are served
  through **theodolite** (headless diagnostics) and
  **periscope** (diver-config pipelines; editor-hosted
  language servers such as GDScript), consumed live through
  periscope's catalog, never a second hardcoded one. Read
  class, bounded episodes, no write path. A seahawk
  diagnostics answer is only as live as those two brokers.

## Computer use + adapters

- S4 provider drives GUI apps on its own X11 display; class
  lattice `read < write < actuate < execute`, classification
  follows reach, not mechanism. Registration is policy data
  only (`[[gui.apps]]` window-match) — there is no
  agent-callable registration.
- 1.1.0 landed the Blender provider (the `blender.*` pack:
  pose/curve/take capture-apply-validate-render-export +
  `sim_bake`); 1.2.0 generalized the TargetAdapter core
  (Unity pack proven live, Godot `run_script`, generic-GUI
  floor). The floor/Godot packs were deliberately
  **unconfigured in deployment** at landing — floor actuation
  drives the live desktop and is a separate decision.
- **Charter with periscope (Owner ruling, M-11 Pair 4
  Option A, 2026-12-20; host line first drawn in the
  sprite-surface determination, 2026-12-19):** the host
  is the dividing line — the user's live editor and
  terminal are periscope's host; seahawk's own display
  and its downstream MCP servers are seahawk's.
  Presentation follows the host: a surface that must
  appear in the user's editor goes through periscope;
  actuation on seahawk's display goes through seahawk.
  Seahawk → periscope consumption — the `code.feedback`
  catalog and diagnostics routes — is a **designed
  dependency**, named as such in both skills, not a fold
  candidate in either direction.
- D-1397 note: the broker proves a hand-authoring route;
  shipped animation still freezes to deterministic
  spec/curve data.

## Gates

- Suite counts are version-stamped: 174/0 @ 1.0.3, 221/0 @
  1.1.0, 259/0 @ 1.2.0. The modern-era discover carries no
  serverInfo version, so re-probing settles the **surface**
  (tools/list per profile), never the stamp (D-1543, as
  amended by the 2026-12-19 probe).
- No registry publish under the lab-only charter (D-171)
  without a new ruling.

## Intake addendum 2026-12-24 — Playthrough field guide

Checklist technique adapted clean-room from ndragun92/gamedev-craft (MIT; its 20 skills are not imported — doctrine duplicates estate law), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Playthrough field guide: a Seahawk end-to-end playthrough works a standing question list, not free exploration. Per area, ask and record answers: Can the player tell what to do next without being told? Trace any "feels off" movement report from the input event to the frame the character responds — where does the delay or jitter enter? For every attack or hazard: can it be seen and heard in time to react? Does anything hitch the first time it is used (first cast, first entry, first spawn)? Do tiers/rewards read as distinct by silhouette, sound and light, or only by colour? Does any state survive a retry that should not? Findings are reported blockers-first, each with the test that would prove its fix, and the run ends by naming the single next task. Questions are added to the list only from a real playthrough failure.

## Guardrails

- Preconditions: the caller holds the token class the operation needs (agent_token for read/write, operator_token for execute-class), the target provider is the one the task names, and the current tool_profile is known before any call — the deployed primo config serves the full 42-tool profile by default and the core profile is 4 tools; name which profile a count rests on.
- Forbidden: enabling or calling an execute-class tool without operator authority — execute is default-deny by design; treating a write-class apply as reversible without reading the op log entry it produced; inventing a tool, argument, or schema — call shapes come from the server's live registry.
- Stop conditions: authentication fails, the profile in force is not the profile the task assumed, or a provider pack refuses — stop and name the refusal; the broker's deny is the contract, not an obstacle.
- Owner-escalation acts: enabling execute-class tools, issuing operator tokens, and changing the deployed profile or class curation are Owner/operator acts, never lane acts.

## Outputs

- Artefacts: the seahawk acts of record — brokered editor and GUI actions through the named provider pack, each landed in the append-only op log with its class (read/write/execute), plus the audit readings of what was applied.
- Homes: the calling lane's record home for readings; applied state lives in the target the provider acted on.
- Formats: the seahawk tools' own result shapes, with op log entries quoted exactly as returned.
- Verification: every applied action reconciles against its op log entry; a claim of what was applied is read back from the log, never from the call's intent.
- Failure output: the broker's refusal verbatim, naming the tool and the class or token state it failed on.
