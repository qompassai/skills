# Tackle — live census of record, 2026-12-31 (census refresh)

Source of truth: the coordinator's firsthand read-only primo
verification in the skills-audit-20261230 seat,
`data/tackle-live-verified-20261231.md`. This refresh transcribes
that verified evidence; it does not claim another live probe.
Supersedes `references/live-census-20261219.md` (GQ-05 refresh).
That historical record survives in the primo served copy; it
was absent from the fresh skills main clone. Its structure is
retained here; historical-only observations are named below.

## Artefacts read

1. **primo `/opt/tackle/` install** — binary of record
   `/opt/tackle/bin/tackle`, dated 2026-12-23; predecessor
   `tackle.bak-20261223-pre-0.5.1` beside it. Binary SHA256:
   `6441e0c3bc26d72a76cd7589fed3ac089ab7a42978d792e32d56bb9e5296ad0d`.

2. **primo `/opt/tackle/specs/server.json`** — top-level
   version **0.5.1**; generatedFrom gunsmith **0.16.0**,
   **2026-12-24**, sourceCommit **`961e9b4`**. Version scatter,
   reported rather than hidden: packages[0], `tackle-mcp`
   (cargo), still has version **0.5.0**.

3. **primo `/opt/tackle/specs/agent-card.json`** — version
   **0.5.1**, same generatedFrom (gunsmith 0.16.0,
   2026-12-24, sourceCommit `961e9b4`), **18 tools**,
   identical name-for-name with the live probe and SKILL.md's
   U1 (6 read) + U2 (12 write) list.

4. **Live stdio probe of `/opt/tackle/bin/tackle`**
   (coordinator, 2026-12-31): `server/discover` with modern-era
   `_meta` and `clientCapabilities` returns serverInfo version
   **0.5.1**, `supportedVersions: ["2026-07-28"]`, and declares
   MCP Apps extension `io.modelcontextprotocol/ui`;
   `tools/list` → **18 tools**, unchanged:
   tackle_batch_execute, tackle_component_add,
   tackle_component_remove, tackle_console,
   tackle_editor_state, tackle_gameobject_create,
   tackle_gameobject_delete, tackle_gameobject_modify,
   tackle_gameobject_properties, tackle_prefab_instantiate,
   tackle_project_info, tackle_redo, tackle_scene_hierarchy,
   tackle_scene_save, tackle_script_create,
   tackle_script_patch, tackle_selection, tackle_undo.
   The skill's U1/U2 contracts and procedures are unchanged.
   The superseded census's classic-initialize refusal and
   detailed discover-instructions observations were not
   reverified in the supplied 2026-12-31 evidence.

5. **primo mirror `~/.GH/Qompass/tackle`** — checkout on
   branch `pax/unitylive-dualpath-20261220` at `3e3a5c6`;
   dirty `server.json`, `.well-known/agent-card.json`, and
   Unity `TackleBridge.cs`. Tree `Cargo.toml` tackle-mcp
   version remains **0.5.0**. The old branch name
   `pax/tackle-capability-doc-20261211` is stale; the checkout
   commit stands. This checkout is not main and its commit
   is not the /opt specs' sourceCommit `961e9b4`.
   Origin/main ancestry and port-cure details in the
   superseded census were not reverified by this refresh.

6. **Live capability file** — the superseded 2026-12-19
   census observed an ephemeral port, 17227, in primo
   `~/.local/state/tackle/capability/editor.json`. The supplied
   2026-12-31 verification does not re-probe this file; that
   port is historical evidence, not a current address.
   The capability-file contract in SKILL.md is unchanged.
   No per-run token is reproduced here.

## Before → after (skill claims)

- Installed version: **0.5.0** → **0.5.1**, from live
  serverInfo and /opt top-level spec/card versions; the
  server.json package field and mirror Cargo.toml remain
  0.5.0 and are explicitly distinguished.
- Specs: generated 2026-12-15 by gunsmith 0.7.0 from
  `3e3a5c6` → regenerated **2026-12-24** by gunsmith
  **0.16.0** from **`961e9b4`**.
- Mirror checkout branch: `pax/tackle-capability-doc-20261211`
  → **`pax/unitylive-dualpath-20261220`**, still at `3e3a5c6`.
- Tools: **18 → 18**, identical names; U1/U2 tool names,
  contracts, boundaries, and procedures unchanged.
- Era posture: live probe 2026-12-19 → **2026-12-31**;
  supportedVersions `["2026-07-28"]` and MCP Apps extension
  remain declared.
- Bridge: capability-file contract unchanged; no current
  port is inferred from the superseded census.
