---
name: ai-mcp-mcp-skill-over-mcp-async-operate-ontrack
description: >-
  OnTrack — Qompass AI's route-optimisation MCP server:
  6 tools (app_status, parse_stop_file, geocode_stops,
  distance_matrix, optimize_route, export_route_csv) at
  version 0.2.0, registry identity ai.qompass/ontrack,
  over ontrack-core — parse → geocode → distance matrix →
  TSP solve (nearest-neighbour + 2-opt) → export, bounded
  at 64 stops, with haversine (offline, deterministic),
  osrm and google matrix backends, open/closed routes and
  a depot index, plus a loopback Streamable HTTP mode
  with bearer auth for the mobile bridge and an MCP Apps
  status board. Use when ontrack is named or a stop list
  must become an optimised route. Not the release skill:
  ontrack-release-publish (SK-0513) governs publishing
  the app and never mentions this server. Trigger
  keywords: ontrack, ontrack-mcp, optimize_route,
  parse_stop_file, geocode_stops, distance_matrix,
  export_route_csv, app_status, ai.qompass/ontrack.
compatibility: Requires the ontrack MCP server 0.2.0 (registry identity ai.qompass/ontrack) over ontrack-core, modern era only.
metadata:
  origin_lane: qompass
  domain: business-ops
---

# OnTrack — stops in, an optimised route out

## What ontrack-mcp is (live evidence, 2026-12-19)

- Purpose (primo `/opt/ontrack/specs/agent-card.json` +
  mirror source, read 2026-12-19): "Qompass AI's
  route-optimization server: it turns a list of stops
  into an optimized route over ontrack-core — parse
  stop files, geocode stops, build distance matrices,
  solve the route, and export it as CSV."
- Version: **0.2.0** — the binary answers `--version`
  with `0.2.0` (probe 2026-12-19), matching
  `server.json`. Registry identity:
  **`ai.qompass/ontrack`**.
- Faces: MCP over stdio (modern era only, 2026-07-28);
  a **loopback Streamable HTTP mode with bearer auth**
  serving the mobile bridge; and the **MCP Apps status
  board** (`ui://ontrack-mcp/status-board`), rendered
  from the same snapshot `app_status` reports. No A2A
  endpoint.
- This skill operates the MCP server. The app's release
  process (F-Droid, signed AAB, Play) belongs to
  `ontrack-release-publish` (SK-0513), which never
  mentions ontrack-mcp — the two skills are
  complementary, not overlapping.

## Surface — 6 tools, one pipeline

The tools expose the same pipeline the app's controller
drives: **parse → geocode → distance matrix → TSP solve
→ export**.

| Tool | What it does (per the card + `crates/ontrack-mcp/src/lib.rs`) |
|---|---|
| `app_status` | App/server state: versions, protocol versions offered; carries the Apps status board snapshot |
| `parse_stop_file` | Parse a stop file (a file path — the only file-input route) into stops |
| `geocode_stops` | Geocode stop addresses (Nominatim-class backends; Google when `use_google` is set and a key is configured) |
| `distance_matrix` | Build the distance matrix over stops under the chosen backend |
| `optimize_route` | End-to-end: matrix → TSP solve (nearest-neighbour + 2-opt) → navigation links for the ordered stops |
| `export_route_csv` | Export an ordered route as CSV |

## Operating facts

- **Bound: `MAX_STOPS = 64`.** Every list-shaped input
  (stops, addresses, ordered addresses) refuses above
  64 — a typed refusal naming the bound, not a silent
  truncation. Split larger runs; do not trim silently.
- **Backends** (matrix): `haversine` (default — offline,
  great-circle, deterministic: the same input gives the
  same route), `osrm` (routed distances from the
  configured OSRM base URL), `google` (only when a key
  is configured). Units follow the backend ("meters"
  for haversine). A route is only comparable to another
  route computed under the same backend — name the
  backend whenever a route or a distance is cited.
- **Route shape**: open route (do not return to depot)
  is a per-call choice; `depot_index` names the start
  stop (default 0) and an out-of-range index refuses.
- **Validation**: inputs are validated in the tools —
  latitude/longitude ranges checked, NaN/inf refused.
- **Settings**: the server's settings (OSRM base URL,
  Google key configured-or-not) come from ontrack-core's
  `Settings`; `app_status` reports
  `google_maps_api_key_configured` as a boolean — the
  key itself is never a tool output. No tool reads or
  writes Settings, and no tool accepts voice input:
  `voice.rs`/`config.rs` in ontrack-core are app-side
  surfaces the MCP does not expose (recorded as
  app-only unless a lane's use proves otherwise).

## Install (primo)

- Install of record: primo `/opt/ontrack/bin/ontrack-mcp`
  (predecessors `.bak-20261212-*`, `.bak-20261215-xdg`).
  Specs pair: primo `/opt/ontrack/specs/`.
- Mirror of record: primo `~/.GH/Qompass/ontrack`;
  the MCP crate is `crates/ontrack-mcp`, its `TOOL_NAMES`
  pinning the six tools in `src/lib.rs`.

## Known residuals — do not paper over

1. **Release-skill staleness is a different skill's
   cure**: `ontrack-release-publish` (SK-0513) states a
   one-screenshot gap and an unrun F-Droid proof that
   the repo's TODO.md records as done (two screenshots
   2026-09-29; dry-run twice 2026-09-30, 5/5 PASS). That
   fix belongs to SK-0513 under its own rule
   ("the checklists win — then fix this skill"); this
   skill records the pointer, not the cure.
2. **Core capabilities the MCP does not expose**
   (voice, Settings read/write) are recorded as
   app-only by current evidence; if field work reaches
   for app-configured state per-call, a settings/status
   tool is the named gap — evaluate then, not now.
3. **No live MCP session in this authoring**: the
   surface rests on the /opt specs pair, the `--version`
   probe, and `crates/ontrack-mcp/src/lib.rs` (TOOL_NAMES
   + handler validation). No route was optimised against
   a live geocoder/OSRM backend.

## Bloch

Content label: SFW. OnTrack is a qompassai system; its
routes and stop data are the caller's own working data,
never NTRanch-lane material.

## Guardrails

- Preconditions: the stop list in hand is the one the task names and within the server's bound (MAX_STOPS = 64) — larger runs are split, never silently trimmed.
- Forbidden: citing a route or distance without naming its matrix backend (routes are comparable only under the same backend); presenting the app's release process as this server's act (publishing belongs to ontrack-release-publish, SK-0513, which never mentions this server); reading or writing the server's Settings through a tool — no tool exposes them, and the Google key is never a tool output.
- Stop conditions: an input exceeds 64 stops, a depot_index is out of range, or coordinates fail validation (ranges, NaN/inf) — the typed refusal names the bound; stop and split or correct the input rather than trimming silently.
- Owner-escalation acts: configuring a Google API key or an OSRM base URL, and any release/publishing act, stay with their own owners and skills.

## Outputs

- Artefacts: the route artefacts — the parsed stops, geocoding results, the distance matrix under its named backend, the optimised route (nearest-neighbour plus 2-opt, open or closed, with navigation links), and the exported route CSV.
- Homes: the calling lane's record home; the CSV lands at the path the export call names.
- Formats: the ontrack tools' own result shapes, with the backend named beside every route or distance figure.
- Verification: the route reconciles against the matrix it was solved from, under the same backend; app_status carries the versions and protocol state the run rests on.
- Failure output: the typed refusal verbatim, naming the bound or input it failed on.
