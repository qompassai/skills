# Live census — maglia-mcp, 2026-12-20

Taken firsthand on 2026-12-20, after the fresh-enrolment ceremony
restored the mesh (hatch `~/workspace/maglia-ceremony-20261220/`).
Method: one era-MCP (2026-07-28) stdio session to primo
`/opt/maglia/bin/maglia-mcp` over the primo-ssh channel —
`server/discover`, `tools/list`, and the two read calls below.
No record tool and no enrol call were made by this census.
Static surface cross-checked against primo
`/opt/maglia/specs/maglia-mcp.server.json` and
`maglia-mcp.agent-card.json` (both agree with the live surface).

## server/discover

```json
{"io.modelcontextprotocol/serverInfo":
  {"name": "maglia-mcp", "title": "Maglia MCP", "version": "0.1.0"}}
```

Registry identity (server.json): `ai.qompass/maglia-mcp`,
transport stdio, package version 0.1.0, implementation rmcp,
protocol era 2026-07-28, invocation command
`/opt/maglia/bin/maglia-mcp` with no args (addresses and state
dir arrive by environment: `MAGLIA_ENROL_ADDR`,
`MAGLIA_DATA_ADDR`, `MAGLIA_VALKEY_ADDR`,
`MAGLIA_MCP_STATE_DIR`).

## tools/list (six tools, as served)

### maglia_enrol — gated write
Annotations: readOnly=false, destructive=false, idempotent=false,
openWorld=false.
Required arguments: `host_id` (string; lowercase letters, digits,
dashes; max 32), `wg_pub` (WireGuard public key, base64 of 32
bytes), `rp_pub_b64` (Rosenpass public key, base64 of the raw key
file bytes), `tags` (array of policy-vocabulary strings).
Contract (tool description, verbatim in substance): executes only
when a live user approval artefact in the wrapper's approvals
directory names this exact device identity (host_id + the SHA-256
fingerprints of the presented keys); the artefact is single-use
and consumed before the one-shot credential is minted; a refusal
is written to the wrapper audit log; the device must already be
pinned in the git-held policy or the coordinator refuses with
`HOST_NOT_IN_POLICY`. Returns the coordinator's enrolment
response (countersigned certificate + assigned overlay
addresses).

### maglia_netmap — read
Annotations: readOnly=true, idempotent=true. No arguments.
Returns the current signed netmap from the data listener exactly
as served; unreachable coordinator fails with
`COORD_UNREACHABLE`, never a cached or invented map.

### maglia_presence — record
Annotations: readOnly=false, idempotent=true.
Required: `host_id`, `endpoints` (array of host:port strings).
Host must be enrolled or `NOT_ENROLLED`. Entries live 5 minutes.

### maglia_schedule — record
Annotations: readOnly=false, idempotent=true.
Required: `pair` (string), `next_rotation_epoch` (integer),
`counter` (integer). Timestamps and counters only — never key
material.

### maglia_audit_alert — record
Annotations: readOnly=false, idempotent=false.
Required: `host_id`, `alert` (seat vocabulary, e.g.
`NETMAP_SIG_INVALID`), `detail`. Appends to the audit digest
chain (hashed digests, no payloads).

### maglia_audit_dump — read
Annotations: readOnly=true, idempotent=true. No arguments.
Returns the audit digest chain exactly as served; unreachable
coordinator fails with `COORD_UNREACHABLE`.

## Read calls as served (this census)

`maglia_netmap` → isError=False. Netmap:
`generated_from_commit = e8811cef99f094278d0ffbee7acbb9d31f4f3e5e`,
`policy_hash = 4eb0988949e280faa4c9cab53f8a28fb465c729c16f038697af424c9327a4300`,
peers exactly {hatch, primo}:

- hatch: `100.64.250.2` / `fd42:5d00:1::2`, tags [fleet],
  cert issued 1797791107, expires 1797877507 (24 h TTL),
  wg `5JJGEzrAMm03jVGXUWsBO4+xuO6Wi++W0DeJ/Wp0tzM=`,
  rp sha256 `ba35b636a36abce7b67993ad668aa238d137b09bf11e1969bec957a3e6a1bdc3`.
- primo: `100.64.250.1` / `fd42:5d00:1::1`, tags
  [coordination, fleet], cert issued 1797791102, expires
  1797877502 (24 h TTL), wg
  `shZlsNyy4t+zfWw+ZUTwzzEIFwnRsGOqdWlvOnL7IAM=`, rp sha256
  `534dd7098a4a0efca19cbb37c21770b0591efb5c1a4dd13640cb6a1b10fd0b26`.

`maglia_audit_dump` → isError=False. Chain opens with the
pre-ceremony `netmap_empty_served` ("registry empty") entry and
carries `enrol` events for primo and hatch from the ceremony.

## Ceremony verification summary (same day)

The independent verification (openssl signature checks against
`ca-pub.pem`, policy/commit match, installed cert files equal
to netmap certs, wrapper audit consumption exactly once per
artefact, `approvals/` empty, both artefacts in `used/`)
passed 22/22 — record: hatch
`~/workspace/maglia-ceremony-20261220/CEREMONY-EXECUTION.md`.
Renewal probes on both nodes answered "not due" with the
half-life window (43200 s) — the renewal path is live on both
the primo timer and the hatch SSH-tunnel timer.
