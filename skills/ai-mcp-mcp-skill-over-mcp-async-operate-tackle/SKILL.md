---
name: ai-mcp-mcp-skill-over-mcp-async-operate-tackle
description: >-
  Operate tackle, the live game-editor broker MCP: a running
  Unity editor connects to tackle's local bridge — the port is
  configurable (9770 is only the first-try default) and the
  address  is the capability file the server
  publishes — and tackle exposes its scene and objects over
  stdio: 18 tools, U1 read core, U2 undo-grouped write core.
  Use when an agent needs to inspect or modify a live Unity
  scene through the broker instead of batchmode, or when
  checking tackle's standardization state. Trigger keywords:
  tackle, live editor broker, U1 read core, U2 write core,
  editor bridge, capability file, TACKLE_PORT.
---

# Tackle — live game-editor broker (Unity first)

Source : the workstation `~/tackle`; install of
record the workstation `/opt/tackle/bin/tackle`, version **0.5.0**
(`/opt/tackle/specs/server.json` and the tree `Cargo.toml`
agree; live stdio probe 2026-12-19, `server/discover` era
2026-07-28 → 18 tools). The /opt specs were generated
2026-12-15 (gunsmith 0.7.0) from `3e3a5c6` — the mirror's
checkout sits on branch `main`
at that commit, while origin/main is ahead of it (port
configuration, the port cure, the XDG config file). Name the
branch or surface for every tree claim; the checkout is not
main. Census: SERVERS.md §tackle was stale at last check
(pre-standardization, seed-only) — trust the tree and the
/opt specs, and flag the census entry for correction, never
edit the census mid-run (contract-testing discipline).
Full census: `records/`.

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
  seahawk's `unity.*` TargetAdapter pack — and no project
  determination yet names a default between them; a task
  that must choose records its choice and reason.
- Standardization state: era posture verified live
  2026-12-19 — the installed binary's `server/discover`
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
