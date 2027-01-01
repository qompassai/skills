---
name: ai-mcp-mcp-skill-async-develop-twilight
description: >-
  Twilight — the Qompass fleet's local-engines front desk: a Rust
  MCP server that detects and drives local model engines, and
  aligns fine-tuning and abliteration tracks for the
  lumen-side pipelines under intake, provenance, and
  measurement gates. Installed on primo at /opt/twilight,
  version 0.3.0, registry identity ai.qompass/twilight, 12
  tools (twilight_info, engine_detect, engine_health,
  model_census, track_plan, dataset_manifest_create,
  finetune_run, abliteration_run, job_status, job_list,
  artefact_list, artefact_verify) plus an MCP Apps census
  board. Use when editing twilight, planning its next stage
  gate, or establishing its installed surface. Trigger
  keywords: twilight, local engines, engine_detect,
  model_census, finetune_run, abliteration_run, Slice C,
  stage gate, CHECKLIST.md, ai.qompass/twilight.
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires twilight installed on primo at /opt/twilight (estate MCP server, ai.qompass/twilight) and the Rust toolchain for source work.
metadata:
  origin_lane: qompassai
  domain: infrastructure
  language: rust
---

# Twilight — local-engines front desk

## What twilight is (live evidence, 2026-12-19)

- Purpose (primo `/opt/twilight/specs/server.json` and
  `agent-card.json`, read 2026-12-19): "A local-engines
  front desk for the SFW fleet: detects and drives local
  model engines, and aligns fine-tuning and abliteration
  tracks for the lumen-side pipelines under intake,
  provenance, and measurement gates."
- One Rust binary, three faces (repo `src/lib.rs` on
  main): an rmcp MCP server (modern era only), a terminal
  UI over the same state, and a detached job runner.
  Rose is the default engine.
- Registry identity: **`ai.qompass/twilight`**.
- Version: **0.3.0** — the installed binary
  (`/opt/twilight/bin/twilight --version`), the /opt specs
  pair, `Cargo.toml` on main, and `CITATION.cff` on main
  all agree. Development register; no 1.0 claim.
- The pre-refresh skill contradicted itself: its top half
  described a public repo with **no source and no
  `server.json`**, a version surface capped at the
  CITATION.cff 0.1.0 stamp, and a read-only A1 posture,
  while its own install section described the 0.2.0 tracks
  build at /opt. **The install half was the true half in
  direction, and both halves are now superseded**: the
  source is on GitHub main (see Repo), the installed build
  is 0.3.0, and the run tools execute as gated jobs. The
  old text survives only as history in the landing records
  — do not quote it as current state.

## Surface — 12 tools

Per the installed agent card (primo
`/opt/twilight/specs/agent-card.json`, read 2026-12-19):

| Tool | What it does (per the installed agent card) |
|---|---|
| `twilight_info` | Server identity, version, configuration posture (intake gate, gates, adapters, GPU policy), and the tool groups |
| `engine_detect` | Probe every configured local engine and classify it by response shape (never by open port alone): detected, answering-unrecognised, or unreachable, with the models each reports |
| `engine_health` | Health detail for one configured engine by name: detection state, response-shape evidence, reported models, version where the dialect exposes it |
| `model_census` | Census model artefacts in a directory (or the configured model_dirs): kind, size, intake state per entry — hard-excluded names flagged, GGUF marked unscanned, nothing hashed or loaded |
| `track_plan` | The step-by-step plan for a track (finetune or abliteration): steps, gates, GPU discipline, provenance fields, against the live configuration |
| `dataset_manifest_create` | Freeze a dataset directory into a hashed twilight-dataset-manifest/1 record: every file hashed, counts computed by code |
| `finetune_run` | Queue a gated fine-tune job: manifest re-verified live, base artefact passes intake, detached runner waits for the GPU idle gate, runs the named adapter and declared gates, scans the produced artefact, registers it behind the adapter gate stack with computed serving eligibility |
| `abliteration_run` | Refusal-direction surgery on a single-file safetensors artefact: intake first, then a new artefact with the direction component removed from every touching matrix — or only from matrices named by `surgery_targets` |
| `job_status` | One job's full run record: state, gate verdicts, artefact id, error, trainer log tail |
| `job_list` | Paged job summaries with the total count computed by code |
| `artefact_list` | Paged artefact registry summaries (kind, path, gate verdicts) with the total count computed by code |
| `artefact_verify` | Re-verify a registered artefact's provenance chain end to end: output hash, base hash, dataset manifest freeze, link by link |

Plus one MCP Apps surface (SEP-1865,
`io.modelcontextprotocol/ui`, per `src/app.rs` on main):
a single read-only App — the engine/model census + gate
verdicts board — declared as a `ui://` resource and linked
from `engine_detect` via `_meta.ui.resourceUri`. Every
backing tool keeps returning its complete text result
whether or not the client declares the extension.

There is **no engine start/stop/load tool** in the 12.
Driving an engine directly remains a mutation surface
that does not exist yet (see Gate discipline).

## Install and launch (primo)

- Install of record: primo `/opt/twilight/bin/twilight`,
  SHA-256
  `471ed199be2ab0bbd8f073d76072e1de5562b91098d61f262ad8090a75f7718f`
  (read 2026-12-19). Predecessors kept beside it:
  `twilight.bak-20261211-pre-apps`,
  `twilight.bak-20261215-xdg`,
  `twilight.bak-20261216-pre-xdg-t3`.
- Specs pair: primo `/opt/twilight/specs/server.json` +
  `/opt/twilight/specs/agent-card.json` (Twilight / 0.3.0
  / `ai.qompass/twilight`), generated 2026-12-11 by
  gunsmith 0.6.0 from source commit `b73f6ac`. That is the
  specs pair's provenance, not a claim about which commit
  the current binary was built from — the binary's own
  `--version` is the version authority.
- Invocation (from the agent card): command
  `/opt/twilight/bin/twilight`, no args, transport stdio,
  implementation rmcp, protocol era 2026-07-28.
- Sessions open with `server/discover`: a pre-discover
  call (legacy `initialize` included) is answered with the
  typed error "session must open with server/discover
  (protocol 2026-07-28)" (`src/server.rs` and
  `src/guard.rs` on main; the server's own instructions
  string opens with the same rule).
- `/opt/twilight/config/` stands empty. On main, server
  config resolves from the XDG config home and the state
  dir defaults to the XDG state home (commits `d8f6296`,
  `778c6ec`); the binary's usage line is
  `twilight [--config <path>] [--tui] [--version] [paths] [job-runner --job <id>]`.
- Twilight is idle-off by estate doctrine: a stdio server
  launched per client session, not a daemon. Do not start
  a standing service.

## Gate stack and posture

The installed posture is **not** the A1 read-only posture.
The read tools (`twilight_info`, `engine_detect`,
`engine_health`, `model_census`, `track_plan`,
`artefact_list`, `artefact_verify`, `job_status`,
`job_list`) observe and verify; the run tools execute —
as gated jobs, never as ungated direct calls:

- Both tracks sit behind the estate intake gate: GGUF
  artefacts are scanned (gguf-radar / model-gate) before
  first use and the hard-excluded 2026-11 poisoned set is
  refused by name (`src/lib.rs` on main).
- Registration sits behind the three-leg adapter gate
  stack (server.json 0.3.0 versionNote; the server's
  instructions string): leg 1 output scan, leg 2 declared
  base pin compared at registration, leg 3 serving
  eligibility computed from the run's gate verdicts. A
  zero-gate job registers **UNGATED, never eligible**.
- Abliteration emits a new artefact with mandatory
  before/after measurement and never mutates the
  original.

## Twilight vs rose — the boundary

Twilight does not serve models; rose is the estate's
serving runtime and twilight's default engine. Twilight
is the catalog + job-tracking control plane across
engines: it detects and censuses engines, freezes dataset
manifests, runs the two tracks as gated jobs, and keeps
the artefact registry.

**Charter (Owner ruling, M-11 Pair 1 Option A,
2026-12-20):** rose is the source of truth for its own
health and loaded models. Twilight's census of rose —
the models rose reports through its engine API — is
read-through by design. Twilight's independent
detect/health probes (`engine_detect` classifies by
response shape, never by open port alone) are a
liveness check only: where a probe and rose's
self-report disagree, **rose's report governs**, and
the disagreement is surfaced as a twilight finding,
never silently resolved in twilight's favour. Job
execution — `finetune_run` and `abliteration_run` — is
twilight's own gated surface, outside the rose boundary
entirely.

## Repo and mirror state

- Public repo: **`qompassai/twilight`** — it carries the
  full source on main today (`src/`, `Cargo.toml` at
  0.3.0, `server.json`, `.well-known/agent-card.json`,
  `CHECKLIST.md`, README, licence). The "progress record
  only, no source" description is struck: it stopped
  being true with the 2026-12-08 tracks push and the
  2026-12-12 main landing (merge `1893fcc`, apps line,
  Owner ruling).
- Mirror refs (primo `~/.GH/Qompass/twilight`, read
  2026-12-19): `origin/main` at `33ea211`; local `main`
  at `778c6ec`. Cite main from the refs, not from the
  checkout.
- The mirror **checkout** is stale and dirty — it is not
  the surface of record: checked out on branch
  `pax/twilight-tracks-20261203` at `20eba5d` (its
  `Cargo.toml` still declares 0.2.0), with a modified
  `server.json` / `.well-known/agent-card.json` pair in
  the working tree, carried since the 2026-12-12 landing.
  Disposition of that pair (land, bank, or discard) is a
  named Owner act, still open (residual #1).

## Gate discipline

- Progress is the checklist: 27 stage gates in
  `CHECKLIST.md`. Re-measured against `origin/main`'s
  CHECKLIST.md in this refresh (2026-12-19): **6 of 27
  items closed ([x]), 21 open — 22%** — the same figure
  the file has carried since its header date 2026-10-21,
  because the file was not updated by the tracks, apps,
  or main landings, and its items do not cover the tracks
  surface. Quote the figure only with that caveat; the
  tracker bar moves **only on gated evidence**, and
  re-measuring the checklist against the landed tree is
  an open programme act (residual #2), not something a
  lane does silently while citing it.
- The next open item the checklist itself sequences is
  **A2 preparation** (12 non-rose engine signatures
  verified against engine documentation). Check
  `CHECKLIST.md` in the repo of record before proposing
  stage work — the next gate is the one the checklist
  names, not the one that looks interesting.
- A gate closes with evidence (tests, runs, records),
  never with a summary claim. A clean result without its
  positive control in the same session is UNVERIFIED.
- New mutation surfaces keep the discipline the run tools
  established: anything that drives an engine (start,
  stop, load) needs its own gate design before it is
  built, and executes as a gated job, not a direct call.
- The deployed binary is replaced only by a named act —
  a repo landing does not silently update
  `/opt/twilight/bin/twilight`; predecessors are kept as
  `.bak-*` beside it.

## Known residuals — do not paper over

1. **Dirty pair in the mirror checkout**: `server.json`
   and `.well-known/agent-card.json` modified in the
   working tree since the 2026-12-12 landing, disposition
   still the Owner's / the tracks line's. A lane reading
   the checkout's working tree gets that pair and a 0.2.0
   `Cargo.toml`; the /opt specs pair and main carry the
   current state.
2. **CHECKLIST.md never re-measured after three
   landings**: the 2026-12-03 tracks landing, the
   2026-12-09 apps landing, and the 2026-12-12 main
   landing delivered the 12-tool surface the A1-era
   checklist was staging toward, but no item in the file
   covers that surface and the count still reads 6/27.
   Whether Slice A's later items are closed, superseded,
   or still owed is unrecorded.
3. **Twilight-vs-rose disagreement — ruled, not open**:
   the charter in the boundary section (M-11 Pair 1
   Option A, 2026-12-20) settles it — rose's self-report
   governs its health and loaded models; a probe
   disagreement is surfaced as a twilight finding, never
   silently resolved in twilight's favour.
4. **No live MCP probe in this refresh**: the surface
   above rests on the installed card + server.json, the
   binary's `--version` and usage line, and the mirror
   tree (main's source). A discover + tools/list probe of
   the installed binary under the contract-testing
   discipline
   (`ai-mcp-mcp-skill-async-validate-server-contract`)
   remains the route to upgrade this basis.
5. **Binary build provenance unrecorded**: the /opt
   binary (2026-12-16, SHA-256 above) names no source
   commit in any artefact read in this refresh; the specs
   pair's `b73f6ac` is the specs' provenance only.

## Bloch

Twilight is a qompassai system; its
facts cite cleanly across Qompass lanes. Nothing in this
skill carries NTRanch-lane data.

## Guardrails

- Preconditions: the installed surface is established live (server.json / agent-card on primo, or a tools/list probe) before any claim about twilight's tools or version rests on it.
- Forbidden: driving a fine-tune or abliteration run outside twilight's intake, provenance, and measurement gates; treating rose's surface or rules as twilight's (the twilight/rose boundary in this skill is binding).
- Stop conditions: the installed binary, server.json, and agent card disagree on name, version, or tool list — stop and name the disagreement instead of picking one.
- Owner-escalation acts: stage-gate passage, registry republication, and any run that spends compute on a real model stay Owner acts or need a named authorization.

## Outputs

- Artefacts: twilight code, spec, and card changes in the twilight tree, with server.json and agent-card surfaces synced in the same change.
- Homes: the twilight repo (primo mirror of record); the installed build lives at primo /opt/twilight.
- Formats: Rust (rmcp, modern era only); server.json / agent-card JSON in the fleet shapes.
- Verification: the repo's test suite plus a live probe of the installed binary (version + tools/list) diffed against the declared surface.
- Failure output: the failing test or probe verbatim, naming the surface (binary, server.json, card) it came from.
