---
name: ai-mcp-mcp-skill-over-mcp-async-operate-tackle
description: >-
  Operate tackle, the live game-editor broker MCP: a running
  Unity editor connects to tackle's local bridge — the port is
  configurable (9770 is only the first-try default) and the
  address of record is the capability file the server
  publishes — and tackle exposes its scene and objects over
  stdio: 18 tools, U1 read core, U2 undo-grouped write core.
  Use when an agent needs to inspect or modify a live Unity
  scene through the broker instead of batchmode, or when
  checking tackle's standardization state. Trigger keywords:
  tackle, live editor broker, U1 read core, U2 write core,
  editor bridge, capability file, TACKLE_PORT.
compatibility: Requires tackle installed on primo (/opt/tackle/bin/tackle) and a running Unity editor connected to its bridge, located via the capability file the server publishes.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  domain: game-development
  content_label: privileged-ops
---

# Tackle — live game-editor broker (Unity first)

Source of record: primo `~/.GH/Qompass/tackle`; install of
record primo `/opt/tackle/bin/tackle`, version **0.5.1**
(live stdio probe 2026-12-31, `server/discover` serverInfo;
era 2026-07-28; `tools/list` → 18 tools, unchanged and
identical name-for-name with the agent card and U1/U2 list).
The /opt specs were regenerated 2026-12-24 by gunsmith
0.16.0 from sourceCommit `961e9b4`; `server.json` top-level
version and agent-card version are 0.5.1. Version scatter:
`server.json` packages[0] (`tackle-mcp`) still reads 0.5.0,
as does the mirror's tree `Cargo.toml`. The mirror's checkout
sits on branch `pax/unitylive-dualpath-20261220` at `3e3a5c6`;
origin/main was ahead at the superseded 2026-12-19 census
(port configuration, the port cure, the XDG config file).
Name the branch or surface for every tree claim; the checkout
is not main. Census: SERVERS.md §tackle was stale at last check
(pre-standardization, seed-only) — trust the tree and the
/opt specs, and flag the census entry for correction, never
edit the census mid-run (contract-testing discipline).
Full census: `references/live-census-20261231.md`.

## Shape

- The editor-side package connects **to** tackle's local
  bridge; tackle serves MCP over stdio to agents. If no
  editor is connected, scene tools have nothing to broker —
  check bridge state before diagnosing a tool failure.
- **The bridge address is the capability file, not a fixed
  port.** Port resolution: `--port` over `$TACKLE_PORT` over
  the `port` key of `$XDG_CONFIG_HOME/tackle/tackle.toml`
  over **9770, the first-try default only**. On `AddrInUse`
  the bind falls back to an ephemeral port and logs the
  substitution loudly. The server publishes
  `<state dir>/capability/editor.json` (state dir:
  `$TACKLE_STATE_DIR`, else `$XDG_STATE_HOME/tackle`, else
  `~/.local/state/tackle`) only after a successful bind,
  naming the port actually bound plus a per-run token; the
  Unity package re-reads that file on every reconnect and
  never dials a hardcoded port. Never write 9770 into a
  client config or a diagnosis — read the capability file.
- 18 tools (live probe + agent card agree). U1 read core
  (6): `tackle_console`, `tackle_editor_state`,
  `tackle_gameobject_properties`, `tackle_project_info`,
  `tackle_scene_hierarchy`, `tackle_selection` — plus five
  read-only resources proxying the editor session. U2 write
  core (12): `tackle_batch_execute`,
  `tackle_component_add`, `tackle_component_remove`,
  `tackle_gameobject_create`, `tackle_gameobject_delete`,
  `tackle_gameobject_modify`, `tackle_prefab_instantiate`,
  `tackle_scene_save`, `tackle_script_create`,
  `tackle_script_patch`, `tackle_undo`, `tackle_redo`.
  Every write is undo-grouped — every write undoable is the
  U2 property. The write core's risk ceiling is
  `tackle_script_create` / `tackle_script_patch` (arbitrary
  script authoring/patching in a live editor, bounded to the
  project's `Assets/`) and `tackle_batch_execute` (atomic
  batch) — name them when scoping a write session. Every
  write tool requires an `idempotency_key`; a retry with the
  same key and arguments replays the original result without
  re-applying.
- Write-class calls mutate a **live editor session** — the
  scene the human may also be looking at. Name the target
  scene before any write, and treat unsaved editor state as
  the user's work (git-wip-guard posture applies to the
  project tree).
- Binary name: `tackle`. Registry identity:
  `ai.qompass/tackle`, crate `tackle-mcp`.

## Boundaries

- Tackle is the live-editor route; Unity batchmode/CLI work
  (builds, tests, deterministic converters) belongs to the
  Unity Tiger Style route (`dev-csharp-unity-apply-tiger-style`) and
  the custom.unity connector. Do not substitute a live
  broker session for a batchmode gate.
- Seahawk is not the Unity broker (its Unity pack is an
  adapter surface with its own policy); tackle is. Two
  brokered routes into a Unity editor exist — tackle's
  dedicated editor package over the bridge websocket, and
  seahawk's `unity.*` TargetAdapter pack — and no estate
  determination yet names a default between them; a lane
  that must choose records its choice and reason.
- Standardization state: era posture verified live
  2026-12-31 — the installed binary's `server/discover`
  answers `supportedVersions: ["2026-07-28"]` and declares
  the MCP Apps extension (`io.modelcontextprotocol/ui`).
  The 1.0 programme sequence (G-K1…G-K5) is history, not
  the evidence; the probe is.

## Gates

- Before a write session: editor connected (capability file
  present and current), scene named, project tree state
  known (dirty paths attributed).
- After: read the scene state back through the read core;
  the broker's answer, not the write call's success, is the
  evidence.

## Guardrails

- Preconditions: a live editor is connected and the bridge address is read from the capability file the server publishes — the port is configurable and 9770 is only the first-try default, never assumed; the scene in the editor is the scene the task names before any write-class call.
- Forbidden: addressing the bridge at a guessed port or address instead of the capability file; applying U2 write-core changes without the undo grouping the class carries; presenting batchmode results as live-editor results, or the reverse — the routes are distinct and named.
- Stop conditions: no editor is connected, the capability file does not resolve, or the editor's scene is not the named scene — stop and name it; do not fall back to batchmode silently.
- Owner-escalation acts: changing tackle's standardization state or the deployed bridge configuration is an Owner act; this skill operates the surface as deployed.

## Outputs

- Artefacts: the tackle readings and acts of record — U1 read-core scene and object readings, and U2 undo-grouped write results against the live editor, each naming the scene they acted on.
- Homes: the calling lane's record home for readings; scene state lives in the connected editor.
- Formats: the tackle tools' own result shapes, quoted exactly as returned.
- Verification: a write is verified by a read-back of the scene object it changed, under the same bridge session; undo grouping is named in the report.
- Failure output: the bridge's refusal verbatim, naming the tool and the connection or scene state it failed on.
