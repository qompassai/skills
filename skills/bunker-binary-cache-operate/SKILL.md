---
name: bunker-binary-cache-operate
description: >-
  Work with bunker, the project's Nix binary cache with
  post-quantum hybrid signing, from its current state: five
  binaries at primo /opt/bunker/bin (bunker, bunker-mcp,
  bunker-proxy, bunkeradm, bunkerd), the 8-tool MCP face
  (artifact_prune included, landed 2026-12-15) with MCP
  Tasks wiring on artifact_push + path_push, the
  triple-sign law (Ed25519 compatibility arm, advertised
  hybrid Ed25519+ML-DSA identity, SPHINCS+ third arm),
  the classical_public_key rule for stock-Nix consumers,
  file-based key custody, the bunker-proxy TLS front, and
  the production service at bunker.qompass.ai:4430 live
  since 2026-12-12. Use when a lane touches bunker
  caches, signing, custody, the bunker MCP face, the
  proxy, or the /opt install. Trigger keywords: bunker,
  bunkerd, bunkeradm, bunker-proxy, triple-sign,
  classical_public_key, narinfo, hybrid signing, SPHINCS.
compatibility: Requires primo access to the bunker install at /opt/bunker/bin with its file-based key custody, and the bunker-mcp server for the MCP face; stock-Nix consumers need the classical_public_key rule applied.
metadata:
  origin_lane: qompassai
  domain: bunker
  content_label: cryptography, sensitive-data, privileged-ops
---

# Bunker — PQ-signed Nix cache (GQ-05 refresh, 2026-12-19)

Every load-bearing fact below traces to a live artefact
read in the refresh act — primo `/opt/bunker/specs/
agent-card.json`, the primo mirror `~/.GH/Qompass/bunker`
(main @ `5710fbf`), the installed binaries' hashes, and
the mirror source for each CLI surface. Census of record:
`references/live-census-20261219.md`.

## Install status (/opt) — INSTALLED, re-verified 2026-12-19

Five binaries at primo `/opt/bunker/bin/`: `bunker`,
`bunker-mcp`, `bunker-proxy`, `bunkeradm`, `bunkerd`
(workspace version 0.1.0 — every crate in the mirror's
workspace carries `version = "0.1.0"`, and the agent card
reads version `0.1.0`). Provenance is split by build, and
the split is the current state, not a pending refresh:

- `bunkerd` + `bunkeradm`: replaced 2026-12-18 with builds
  of main `5710fbf` (the artefact-header cure, commit
  `674f286` merged by `5710fbf`). Live sha256 verified in
  this act against the deploy record: bunkerd
  `ee419267…`, bunkeradm `6fbc10ae…`. Previous binaries
  backed up at primo `/opt/bunker/bin.bak-20261218-header-cure/`.
- `bunker`, `bunker-proxy`, `bunker-mcp`: 2026-12-15 builds
  (file dates 2026-12-15; the server-crate-only header cure
  did not touch them). Backups of the pre-Dec-15 set sit at
  primo `/opt/bunker/bin.bak-20261215-112641/`, plus
  `bunker-mcp.bak-20261215-pre-name-convention` beside the
  live binary.

~~Struck (the pre-refresh claim): the four binaries from
branch `pax/bunker-candidate-signing-20261208` @ `b21a678`
plus bunker-mcp from `bb83388`, "7 tools of record", and
an 8th tool `artifact_prune` "built and gated on its
branch with its /opt refresh following" — all superseded
by the Dec-15 and Dec-18 builds above.~~

Build law, unchanged: the tree needs cargo 1.99.0
(edition 2024); a plain host toolchain (1.80.1) cannot
build it — the landing manifest records two failed plain
attempts with cause, and the Dec-18 box build likewise
ran fenix cargo 1.99.0. Build inside the tree's
`nix develop`; do not retry the plain route or downgrade
the edition.

## The MCP face — 8 tools, Tasks wired

primo `/opt/bunker/specs/agent-card.json` (generated
2026-12-15, gunsmith 0.7.0, sourceCommit `370bbef`,
registryName `ai.qompass/bunker`, rmcp, stdio, MCP era
2026-07-28) lists **8 tools of record**: cache_info,
artifact_push, artifact_list, artifact_index,
artifact_verify, artifact_pin, **artifact_prune**,
path_push. `artifact_prune` is installed at /opt — the
refresh the old skill awaited has landed; its admin-side
counterpart is `bunkeradm artifact-retention` (below).

MCP Tasks (SEP-2663, `io.modelcontextprotocol/tasks`) is
wired on main (commit `b3b3b9a`, an ancestor of the card's
sourceCommit, so the installed Dec-15 bunker-mcp carries
it): exactly two tools are task-eligible —
`artifact_push` and `path_push`, the two long, size-scaled
uploads (`client/src/bin/bunker-mcp/tasks.rs` TaskPolicy).
A policy-augmented call from a client that declared the
extension may return a task handle served by rmcp's
TaskManager (`tasks/get` / `tasks/update` /
`tasks/cancel`); every other tool is synchronous-only.

There is no `server.json` under primo `/opt/bunker/specs/`
— the agent card is the only spec artefact there. Do not
cite a server.json for bunker.

## Operator surfaces (from mirror source, main @ 5710fbf)

- **bunkerd** — `--config/-f <path>`, `--listen/-l
  <addr>` (overrides config), `--tokio-console`, and
  `--mode` ∈ {monolithic (default), api-server,
  garbage-collector, db-migrations, garbage-collector-once,
  check-config}.
- **bunkeradm** (global `--config/-f`) — 7 commands:
  `generate-hybrid-key --name`, `make-token` (subject,
  validity, per-pattern pull/push/delete/create-cache/
  configure-cache/configure-cache-retention/destroy-cache
  grants), `show-hybrid-public-key <file>`,
  `generate-sphincs-key --name`,
  `show-sphincs-public-key <file>`, `migrate-cache-keys`
  (moves per-cache private keys from the database into
  0600 files under the configured signing.cache-keys-dir),
  and `artifact-retention [--cache <name>] [--apply]` —
  a dry run by default that names exactly the artefacts
  the retention policy makes eligible (pinned artefacts
  and `latest` targets are never eligible); `--apply`
  deletes exactly the named set.
- **bunker** (client) — `login`, `use <cache>` (writes
  the Nix consumer config; see the signing law),
  `push [--stdin] [--no-closure] [-j N]`,
  `cache create|configure|…`, `watch-store`, and
  `artifact push|ls|pin|unpin|pull|rm`.
- **bunker-proxy** — the TLS front. Flags, each with a
  `BUNKER_PROXY_*` env twin: `--listen` (env
  `BUNKER_PROXY_LISTEN`, default `[::]:4430`),
  `--tls-cert` / `--tls-key` (PEM; env
  `BUNKER_PROXY_TLS_CERT` / `BUNKER_PROXY_TLS_KEY`),
  `--upstream` (env `BUNKER_PROXY_UPSTREAM`, default
  `127.0.0.1:8080`), `--rate-limit-rps` (default 100/s per
  client IP) and `--rate-limit-burst` (default 200).
  Production role: on the OCI box it listens on :4430
  presenting the Let's Encrypt certificate for
  `bunker.qompass.ai` in front of bunkerd (deploy record
  2026-12-18 §1).

## Deployed service (from the 2026-12-18 records — not re-verified live in this act)

Bunker is a production service, not only an /opt install:
live since 2026-12-12 on the OCI box, fronted at
`https://bunker.qompass.ai:4430/<cache>` (the :443
listener is vongola's and 404s bunker paths), production
cache `qompass` (public, priority 41, triple-signing,
file custody). Primo runs no bunkerd unit by design — the
service lives on the box; primo's /opt set is the client /
MCP / admin install. Basis: hatch
`~/workspace/bunker-deploy-update-20261218/RECORD.md` §1
and §4 (the Dec-18 header-cure redeployment to both primo
/opt and the box). The H6 bunker-front manifest signing
remains a pending user act (record:
`bunker-front-broadside-20261218/RECORD.md` §H6) — do not
present the served set as signed.

## Signing law (of record from the landing programme)

- Hybrid mode triple-signs: Ed25519 (stock-Nix
  compatibility only, labelled as such), the advertised
  hybrid Ed25519+ML-DSA identity key, and SPHINCS+
  (SLH-DSA) as its own Sig line under its own key name.
  The agent card states the same shape: "triple-signed
  narinfo (classical Ed25519, hybrid, and SPHINCS+
  signature arms)".
- A stock-Nix consumer substitutes from a hybrid cache
  iff the cache's **classical** key — the
  `classical_public_key` cache-config field — is in its
  trusted-public-keys, and the hybrid key is not (a
  hybrid payload anywhere in trusted-public-keys aborts
  every substitution). `bunker use` writes
  `classical_public_key` only, never `public_key`.
- Bunker-aware verification (the MCP face's
  `artifact_verify`, per its live tool description):
  the classical Ed25519 signature is required and must
  verify when the cache's classical key is known; the
  SPHINCS+ arm is required and must verify whenever the
  server advertises a SPHINCS+ key; verification fails
  closed in both directions. An Ed25519-only check is
  the stock-Nix compatibility check, not bunker-aware
  verification.
- Custody: all three key types live as 0600 files under
  one mechanism; private keys are never in the database.
  `bunkeradm migrate-cache-keys` is the enforcement act
  that moves any per-cache private keys out of the
  database into 0600 files.
- Measured cost: a triple-signed narinfo is 27,803 B
  vs 481 B classical-only.

## Guardrails

- Preconditions: the operation (push, prune, serve, sign) and its target cache are named, and the install state is read from the live artefacts of record before anything runs — the census in references is a dated record, not a live claim.
- Forbidden: weakening the triple-sign law or substituting a single-arm signature where the law requires the hybrid identity; exposing or moving key material outside its file-based custody; pruning artefacts outside the named set or on a count taken from a stale census.
- Stop conditions: the live install disagrees with the census of record, a signature does not verify, or the deployed service does not answer as recorded — stop and name the disagreement rather than operating on the recorded state.
- user-escalation acts: rotating signing keys, changing the deployed service, or admitting a new consumer class is an user act; this skill operates the cache as installed.

## Outputs

- Artefacts: the cache acts of record — push and prune results with artefact counts and hashes, signature verification results under the triple-sign law, and MCP-face readings quoted as returned.
- Homes: the bunker service and cache homes the install defines; readings land in the calling lane's record home.
- Formats: the bunker tools' and MCP face's own result shapes, with counts, paths and hashes quoted exactly as returned.
- Verification: a pushed artefact is verified by its narinfo and signature read-back; a prune reconciles artefact by artefact against the named set before it is reported.
- Failure output: the failing operation's refusal or verification mismatch verbatim, naming the artefact or cache it failed on.
