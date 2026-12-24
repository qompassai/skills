# Seahawk — live census of record, 2026-12-19 (GQ-05 refresh)

Every load-bearing fact in SKILL.md traces to one of these
artefacts, read live on the workstation via read-only commands
in the refresh act. Nothing here
comes from the pre-refresh skill or from memory. The deployed
config's token values were seen in passing during the census
and are deliberately not reproduced anywhere in this bundle.

## Artefacts read

1. **workstation `/opt/seahawk/` layout** — `bin/seahawk` plus
   predecessors `seahawk.bak-20261214-pre-orphan-cure`,
   `seahawk.bak-20261215-xdg`; `specs/{agent-card.json,
   server.json}`; `config/seahawk.toml`.

2. **workstation `/opt/seahawk/specs/server.json`** — name
   `ai.qompass/seahawk`; **top-level version 0.3.1, package
   version 1.2.0** (the split is in the artefact itself);
   generatedFrom gunsmith 0.7.0, 2026-12-15, sourceCommit
   `6e05a09`.

3. **workstation `/opt/seahawk/specs/agent-card.json`** — invocation
   `/opt/seahawk/bin/seahawk --profile full
   ~/.config/seahawk/seahawk.toml`, stdio, rmcp,
   protocolEra 2026-07-28; 42 tools listed — the same 42 the
   live full-profile probe returned.

4. **Live stdio probes of `/opt/seahawk/bin/seahawk`**
   (2026-12-19, short-lived, exited after each probe):
   classic `initialize` refused `-32022` at both legacy and
   2026-07-28 protocol versions (era guard + sequencer);
   modern-era `server/discover` (with the required `_meta`
   protocol fields) → `supportedVersions: ["2026-07-28"]`,
   MCP Apps extension declared, **no serverInfo version
   carried** — a probe can settle the surface, never the
   version stamp.
   - With the deployed config (which sets
     `tool_profile = "full"`): `tools/list` → **42 tools**:
     seahawk_status, seahawk_surface, seahawk_oplog,
     target.list, seahawk_acquire, gui.observe, gui.ground,
     gui.act_verified, code.feedback, blender.session_status,
     blender.scene_census, blender.gp_capture,
     blender.artifact_validate, blender.gp_replay,
     blender.paint_apply, blender.stroke_to_shell,
     blender.shells_along_flow, blender.image_export_png,
     blender.proof_render, blender.blend_save,
     blender.scene_open, blender.pose_capture,
     blender.pose_apply, blender.rig_apply,
     blender.curve_capture, blender.curve_apply,
     blender.take_capture, blender.take_apply,
     blender.take_validate, blender.gp_capture_range,
     blender.gp_replay_range, blender.take_render,
     blender.contact_sheet, blender.sim_bake,
     blender.take_export, unity.status, unity.projects,
     unity.inspect, unity.run_method, godot.status,
     godot.inspect, godot.run_script. (blender.* = 26,
     unity.* = 4, godot.* = 3, gui.* = 3, housekeeping = 5,
     code.feedback = 1.) No Unreal/downstream tool appears:
     the UE surface is downstream-dynamic.
   - With `--profile core` against the same config:
     `tools/list` → **4 tools**: seahawk_status,
     seahawk_surface, seahawk_oplog, target.list.
   - `--profile bare` is not a valid selector (the parser
     accepts core/broker/full); a bare-spec probe exits
     without serving.

5. **workstation mirror of `qompassai/seahawk`** — checkout on
   branch `crates-mcp-names-20261117` @ `6e05a09`
   (2026-12-10), `server.json` + agent card dirty, untracked
   `.bacon-locations`/`bacon.toml`; tree `Cargo.toml` version
   **1.0.2**, tree `server.json` 0.3.1 / package 1.2.0.
   origin/main @ `6590a5c`: its `server.json` reads
   0.3.1 / 0.3.1 and its `Cargo.toml` 0.3.1 — main carries
   the 0.3.1 register; the 1.x line survives in the branch's
   package entry and in git tags (v1.3.0, v1.3.1 point at
   commits that are not the checkout HEAD). `src/main.rs`:
   profile resolution `--profile` > `$SEAHAWK_TOOL_PROFILE`
   > config `tool_profile` > code default `core`, fail-closed
   on a malformed selector. `SURFACE.md` line 241:
   `code.feedback` = "theodolite/periscope diagnostics, lint,
   format; bounded episodes; no write path"; `README.md`:
   seahawk "consumes the catalog live through periscope,
   never a second hardcoded" one. A branch
   `seahawk-card-full-profile-20261214` exists — the
   card's full-profile wiring was a deliberate act, and the
   deployed config agrees with it.

6. **Deployed config** workstation `~/.config/seahawk/seahawk.toml`
   — `tool_profile = "full"`; `[downstream] url =
   "http://127.0.0.1:8123/mcp"`; `[policy] execute_enabled`
   names ten tools (blender.blend_save, blender.scene_open,
   blender.image_export_png, blender.proof_render,
   blender.take_render, blender.contact_sheet,
   blender.sim_bake, blender.take_export, unity.run_method,
   godot.run_script); op log at
   `~/.local/share/seahawk/oplog.jsonl`. (Token digests and
   the blender provider secret are in this file; not
   reproduced.)

## Before → after (skill claims)

- Version: "branch @ `4c776b6c`, server.json 1.3.1, main
  1.2.0" → surfaces table: checkout @ `6e05a09`, server.json
  0.3.1 (top) / 1.2.0 (package), Cargo.toml 1.0.2, main
  register 0.3.1; no single version of record; restamp owed.
- Posture: "bare launch is the in-budget default (4 tools);
  never present full as default" → core is the *code*
  default only; the deployed config + card wire **full
  (42)** as the deployment of record. Profile names are
  core/broker/full — "bare" is not a selector.
- Tool counts: 38 tools / 8,519 tok @ 1.2.0 (stale) → 42
  full / 4 core, live-probed 2026-12-19.
- Missing before, added: static vs downstream-dynamic UE
  surface; the `code.feedback` theodolite/periscope
  dependency; the periscope host boundary.
- Retained as SOUND (L11): agent/operator token contract,
  class curation, execute default-deny, op log.
