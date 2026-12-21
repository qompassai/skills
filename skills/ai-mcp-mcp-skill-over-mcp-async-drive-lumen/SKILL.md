---
name: ai-mcp-mcp-skill-over-mcp-async-drive-lumen
description: >-
  Drive lumen, the project's SFW game engine,
  from its /opt install: the lumen MCP face, lumen-factory,
  the GeoFunc geometry host (geofunc_probe, registry at
  /opt/lumen/specs/geofunc), and the host-state caveat that blocks
  serve smoke on the workstation. Use when a task needs lumen's installed
  surface, its version , or the GeoFunc durable home.
  Trigger keywords: lumen, lumen-factory, geofunc_probe,
  lumen-policy, /opt/lumen.
---

# Lumen — SFW engine (installed)

## Install  (/opt) — 2026-12-08

- Binary: `/opt/lumen/bin/lumen` (sha256 `94f55fe1…`).
  Version : **0.3.0** per the installed pair
  (`/opt/lumen/specs/server.json`: Lumen / ai.qompass/lumen;
  card joins it). The repo card and the collection MANIFEST
  say 0.2.0 — a documented disagreement; the installed
  pair governs.
- Refreshed 2026-12-16 (supersedes the version and pin
  above): live probe (bare `lumen`, modern-era
  `server/discover` + `tools/list`) reports server
  version **0.4.0** and **32 tools**; binary sha256 is
  now `80613b68…`. The installed pair now disagrees
  internally: server.json's top-level version is 0.4.0
  while its package entry still says 0.3.0, and the
  agent card (0.4.0) was generated 2026-12-11 — cite
  the live probe for the surface. The `geofunc_probe`
  pin below was cured 2026-12-20 (M-3): it had named
  the pre-T4 backup's hash (`2d25b6c8…`); it now pins
  lumen's own live build (`ae73b5d1…`), verified
  firsthand on the workstation the same day.
- Also in /opt: `/opt/lumen/bin/lumen-factory`,
  `/opt/lumen/bin/geofunc_probe` (sha256 `ae73b5d1…`),
  `/opt/lumen/tools/lumen-gl-oracle`.
- Config : `/opt/lumen/config/lumen-policy.toml`
  and `/opt/lumen/config/geofunc.env`.
- GeoFunc durable home (L9 cure, 2026-12-08): registry +
  corpus at `/opt/lumen/specs/geofunc/` (registry sha256
  `87cf2698…`, == the compiled pin), venv at
  `/opt/lumen/tools/geofunc-venv/`, pinned Blender 5.0.1
  at `/opt/lumen/tools/blender-5.0.1-linux-x64/`.
  Acceptance ran with the task seats hidden: G-REG,
  doctor, G-VAL 291/291 + 25/25 examples, gear GLB
  byte-identical.
  Ownership (M-3 determination, 2026-12-20, engine
  separation doctrine): lumen owns this copy in its own
  tree; the engine owns a separate copy in its tree —
  neither consumes the other's artefact or pin. Parity
  is identical verb sets + the same gate discipline in
  each tree, not hash equality.

## Known host-state caveat — SUPERSEDED 2026-12-16

The /opt lumen serve surface could not be smoke-verified on
the workstation at the 2026-12-08 census: the binary failed on the missing
atelier profile root (`~/.local/share/atelier/qompass/src`
did not exist), and the pre-existing `~/.cargo/bin/lumen`
(since retired in the /opt harvest, MANIFEST §8.2)
failed identically at census time — host state, not a
build defect. The
agent card therefore rested on the repo card's skill
structure plus the installed server.json pair and was
flagged not-smoke-verified in the 2026-12-08
documentation pass record. That caveat no longer stands:
on 2026-12-16 the /opt binary answered a modern-era
`tools/list` probe with 32 tools and server version
0.4.0 — the serve surface is smoke-verified.

## Adjacent skills

`ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sfw-pipes` (the SFW pipeline procedures) and
`ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sprite-to-3d` (the parametric factory route)
run on top of this surface; this skill is the install
record they share. Lumen and the engine are independent:
shared mechanisms live in self-contained shared-core
crates each engine bundles; neither is a runtime
dependency of the other.
