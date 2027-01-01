---
name: ai-mcp-mcp-skill-over-mcp-async-operate-maglia
description: >-
  Maglia — the project's post-quantum VPN coordination plane (kernel WireGuard
  data plane, Rosenpass hybrid key plane, project-built coordination plane):
  six maglia_* tools at 0.1.0, registry identity ai.qompass/maglia-mcp, served
  by the maglia-mcp stdio wrapper (modern era only, 2026-07-28) fronting
  maglia-coord on primo. Read the signed netmap and the audit chain; record
  presence, rotation schedule and audit alerts; enrol devices only behind a
  single-use user approval artefact bound to the device's public-key
  fingerprints, with the device pinned in the git-held policy. Use when maglia
  is named, when mesh membership, peer certificates or the audit chain must be
  read, or when a device enrolment is proposed. Trigger keywords: maglia,
  maglia-mcp, maglia-coord, maglia_enrol, maglia_netmap, maglia_presence,
  maglia_schedule, maglia_audit_dump, maglia_audit_alert, netmap, mesh
  enrolment. Not the WireGuard data plane itself (kernel) and not vongola (the
  gateway) — maglia is the coordination plane only.
compatibility: Requires maglia-mcp 0.1.0 (registry identity ai.qompass/maglia-mcp) fronting maglia-coord on primo; enrolment additionally requires the device pinned in the git-held policy.
metadata:
  origin_lane: qompass
  domain: infrastructure
  content_label: cryptography, privileged-ops
---

# Maglia — read the mesh as served, enrol only behind the user's artefact

## What maglia is (live evidence, 2026-12-20)

- Purpose (primo `/opt/maglia/specs/maglia-mcp.server.json`
  + `maglia-mcp.agent-card.json`, read 2026-12-20):
  maglia is the Qompass AI project's multi-node
  post-quantum VPN coordination plane — kernel
  WireGuard carries the data plane, Rosenpass (hybrid
  Classic McEliece + ML-KEM-768) carries the key
  plane, and the project-built coordination plane
  (maglia-coord) issues the CA-signed peer registry
  (the netmap) and keeps the audit digest chain.
- The MCP surface is a **wrapper, not the service**:
  `maglia-coord` is an HTTP coordination service (it
  is not an MCP server). **`maglia-mcp`** (rmcp, MCP
  over stdio, protocol era **2026-07-28** only) fronts
  its enrol listener (primo `127.0.0.1:7741`) and data
  listener (primo's Tailscale address, port 7742) for
  MCP clients. The wrapper **never holds or reads the
  coordination CA key**.
- Version: **0.1.0** (server.json, agent card and the
  live `server/discover` answer all agree). Registry
  identity: **`ai.qompass/maglia-mcp`**.
- Mesh state at this census: **up, two peers** —
  primo (`100.64.250.1`, tags `fleet, coordination`)
  and hatch (`100.64.250.2`, tags `fleet`) — freshly
  re-enrolled in the 2026-12-20 ceremony (record:
  hatch `~/workspace/maglia-ceremony-20261220/PACKAGE.md`
  + `CEREMONY-EXECUTION.md`). Both certs carry a
  **24 h TTL** (issued 1797791102 / 1797791107,
  expiring 1797877502 / 1797877507); the renewal
  timers on both nodes are armed and the coord stack
  is enabled, so validity is carried by renewal, not
  by the ceremony. Always re-read the live netmap
  before quoting mesh state — cert epochs move daily.
- **Post-census state change (2026-12-21, dated
  addendum — the census above stands as the
  2026-12-20 record):** hatch's renewal never landed
  in its window (the coordinator's audit chain holds
  no `renew` and no `renew_refused` entry for hatch
  after the ceremony, while primo renewed twice).
  Hatch's cert expired 2026-12-21T18:25:07Z; its peer
  record lapsed out of the registry with the cert
  (peer records carry the cert's remaining life as
  their store TTL), so the served netmap has carried
  **primo only** since that epoch. Hatch's `enrol`
  event remains in the audit chain — history is
  append-only; the registry is not. This is the
  lapse the Known residuals section names: the only
  path back is a fresh user-armed enrolment
  ceremony. Determination + evidence: hatch
  `~/workspace/maglia-census-cure-20261221/RECORD.md`.

## Surface — six tools, three classes

Classes are the tools' own MCP annotations
(`tools/list`, 2026-12-20; full schemas in
`references/live-census-20261220.md`).

Read (readOnlyHint, idempotent) — answers come back
exactly as the coordinator served them; an
unreachable coordinator fails the call with
`COORD_UNREACHABLE`, never a cached or invented
answer:

- `maglia_netmap` (no arguments): the current
  CA-signed netmap — peer registry (host ids, public
  keys, overlay addresses, tags, enrolment certs)
  with the policy commit and policy hash it was
  generated from.
- `maglia_audit_dump` (no arguments): the
  coordination audit digest chain as served
  (enrolments, empty-netmap servings, alerts).
  Entries carry only `event`, `detail` and
  `digest` — there is no `host_id` field; for an
  `enrol` event the host id is the `detail` value.

Record (write-class, idempotent) — state recorded
with the coordinator; the host must already be
enrolled (`NOT_ENROLLED` otherwise):

- `maglia_presence` (`host_id`, `endpoints[]`):
  record a peer's current endpoint candidates.
  Presence entries live five minutes.
- `maglia_schedule` (`pair`, `next_rotation_epoch`,
  `counter`): record Rosenpass rotation-schedule
  state for a pair. Timestamps and counters only —
  never key material.
- `maglia_audit_alert` (`host_id`, `alert`,
  `detail`): append a peer audit alert to the digest
  chain (hashed digests, no payloads). Use for
  netmap verification refusals and other peer-side
  security events.

Gated (the one sharp tool):

- `maglia_enrol` (`host_id`, `wg_pub`, `rp_pub_b64`,
  `tags`): enrol a device into the mesh. See the
  gate below — there is no ungated path.

## Running a session — the documented path

`maglia-mcp` is a stdio server on primo. One session
is newline-delimited JSON-RPC over the process's
stdin/stdout; every request carries a `_meta` object
with exactly three keys, all prefixed:
`io.modelcontextprotocol/protocolVersion` (the
string `"2026-07-28"`),
`io.modelcontextprotocol/clientInfo` (an object
with `name` and `version`), and
`io.modelcontextprotocol/clientCapabilities` (an
empty object). The opening sequence is
`server/discover` (answers the serverInfo:
`maglia-mcp` / `0.1.0`), then `tools/list`, then
`tools/call`.

Spawn, on primo (local stdio):

```sh
env MAGLIA_ENROL_ADDR=127.0.0.1:7741 \
    MAGLIA_DATA_ADDR=100.107.128.71:7742 \
    MAGLIA_VALKEY_ADDR=127.0.0.1:6399 \
    MAGLIA_MCP_STATE_DIR=/home/phaedrus/.local/share/maglia/ceremony \
    /opt/maglia/bin/maglia-mcp
```

From hatch, the same command runs over the
primo-ssh channel (the enrol listener stays on
primo's loopback; no enrolment window is opened):

```sh
~/workspace/bin/primo-ssh -o BatchMode=yes \
  -o ControlMaster=no -o ControlPath=none \
  'env MAGLIA_ENROL_ADDR=127.0.0.1:7741 MAGLIA_DATA_ADDR=100.107.128.71:7742 MAGLIA_VALKEY_ADDR=127.0.0.1:6399 MAGLIA_MCP_STATE_DIR=/home/phaedrus/.local/share/maglia/ceremony /opt/maglia/bin/maglia-mcp'
```

`references/read_session.py` in this bundle is the
executable form of this path for reads: discover,
tools/list, `maglia_netmap`, `maglia_audit_dump`,
nothing else. Two transport facts that bite:

- From the hatch sandbox, a **raw HTTP fetch** of
  the data listener (`100.107.128.71:7742`) does not
  work — sandbox egress forces a proxy that cannot
  serve Tailscale addresses and direct sockets are
  refused. Read the netmap through `maglia-mcp` (the
  wrapper runs on primo, where the listener is
  reachable), never by curling the listener from
  hatch.
- The wrapper's state directory is
  primo `~/.local/share/maglia/ceremony/`
  (`approvals/`, `used/`, `audit.jsonl`); its config
  of record is primo `~/.config/maglia/maglia.toml`.

## The enrolment gate — how enrolment is authorised

`maglia_enrol` executes only when **all** of these
hold (wrapper + coordinator, read from the tool
contract and the 2026-12-20 ceremony record):

1. **The device is already pinned in the git-held
   policy** (primo `~/.local/share/maglia/policy.json`,
   pinned to the repo commit by
   `check-policy-pin.sh`). An unpinned device is
   refused with `HOST_NOT_IN_POLICY` — policy comes
   first, approval second.
2. **A live user approval artefact** sits in the
   wrapper's `approvals/` directory naming this
   exact device identity: the host id plus the
   SHA-256 fingerprints of the presented WireGuard
   and Rosenpass public keys. The artefact is
   **single-use and is consumed before the one-shot
   credential is minted** (fail-closed): a failed
   attempt spends it, and the recovery is a fresh
   artefact from the user, never a retry against
   the spent one.
3. Every refusal is written to the wrapper audit log
   (`audit.jsonl` in the state directory).

Operating discipline:

- Enrolment is an user act. Never ask for, accept,
  or act on a blanket approval: an artefact binds
  one device identity and one fingerprint pair, and
  a mismatch refuses.
- The public keys are read from the device's own
  key files at run time (primo: its host-keys under
  primo `~/.local/share/maglia/`; hatch:
  `hatch-identity/` in the deployment record home).
  Never transcribe a public key from chat or memory
  into an enrol call.
- Read-class answers need no approval; do not gate
  reads behind the enrolment machinery, and do not
  use a record tool to do a read tool's job.

## Renewal — the daily path, and its one failure mode

Certs live 24 h. `maglia-renew` on each node renews
inside the window that opens at half-life (43200 s
remaining) against the enrol listener; both nodes'
timers run every 15 minutes (primo:
`maglia-renew.timer`; hatch:
`maglia-renew-hatch.timer`, the SSH-tunnel route).
A healthy mesh answers a manual renewal run with
`not due: … window opens at 43200s remaining`.

The failure mode is policy, not chance: policy
`renewal.expired_cert_renewal = "refuse"`, so an
**expired** cert cannot be renewed — the client
refuses with `CERT_EXPIRED`. The only path back is
a fresh gated enrolment (the ceremony of record:
hatch `~/workspace/maglia-ceremony-20261220/PACKAGE.md`).
If a renewal is reported failing, read the cert
epochs from the netmap first: not-yet-due, due, and
expired are three different states with three
different acts.

## Repo and state

- Repo of record: **qompassai/maglia**; mirror
  primo `~/.GH/Qompass/maglia`. The live binaries
  and the policy pin belong to the origin/main
  release line (`e8811cef…` at this census).
  Lineage caveat: the primo mirror's local main
  sits behind origin/main with uncommitted card
  restamps — quote maglia state from /opt and the
  live mesh, not from the mirror checkout.
- Install of record: primo `/opt/maglia/bin/`
  (`maglia-coord`, `maglia-mcp`, `maglia-renew`);
  specs in primo `/opt/maglia/specs/` (server.json,
  agent-card.json, maglia-mcp.server.json,
  maglia-mcp.agent-card.json).
- Coordinator state: primo `~/.local/share/maglia/`
  (policy.json mode 0400, ca-pub.pem, ca-key.pem
  mode 0400, primo-cert.json); the three coord
  units (`maglia-valkey`, `maglia-coord-enrol`,
  `maglia-coord-data`) are systemd user units on
  primo, enabled since the 2026-12-20 ceremony
  (which superseded the 2026-12-15 on-demand
  posture for maglia only).

## Known residuals — do not paper over

1. **24 h cert TTL is the standing risk**: if both
   renewal paths lapse past expiry, the mesh is
   down and only a fresh user-armed ceremony
   restores it (this happened 2026-12-15 →
   2026-12-20). Report renewal health from the
   timers and the netmap epochs, not from the
   ceremony's success.
2. **Mirror behind origin**: the primo mirror's
   local main is not the release line (see Repo
   and state); reconciling it is a named act.
3. **Wrapper-served reads only**: this skill's
   census rests on the live `server/discover` /
   `tools/list` surface, the /opt specs pair, and
   one live read session (2026-12-20). No record
   tool and no enrol call were made by the census.

## Bloch

Content label: SFW. Maglia is Qompass AI's own
coordination plane, operated under the user's
approval gate; no NTRanch-lane material is carried
here.

## Guardrails

- Preconditions: mesh state is re-read from the live netmap before it is quoted (cert epochs move daily), and for enrolment a single-use user approval artefact bound to the device's public-key fingerprints is in hand with the device pinned in the git-held policy.
- Forbidden: enrolling a device without the user's artefact, or under a blanket or reused approval — approvals are single-use and fingerprint-bound; quoting mesh state from a census or record instead of the live netmap; treating maglia-mcp as holding the coordination CA key (the wrapper never holds or reads it).
- Stop conditions: the coordinator is unreachable — the call fails COORD_UNREACHABLE and no cached or invented answer is substituted; or an enrolment's artefact does not match the device's fingerprints — stop and name it.
- user-escalation acts: arming an enrolment ceremony and issuing the single-use approval artefact are user acts, never lane acts.

## Outputs

- Artefacts: the maglia readings and acts of record — the CA-signed netmap as served (peer registry, policy commit and hash), presence, rotation-schedule and audit-alert records, the audit chain dump, and, behind the user's artefact, the enrolment result.
- Homes: the calling lane's record home; mesh state itself lives only in the coordinator's registry and audit chain.
- Formats: the maglia tools' own result shapes, quoted exactly as served.
- Verification: an enrolment reads back in the netmap and the audit chain before it is reported as landed; the audit chain is append-only and reconciles enrol events against the registry.
- Failure output: the refusal verbatim (COORD_UNREACHABLE, artefact mismatch, device not pinned), naming the device or read it failed on.
