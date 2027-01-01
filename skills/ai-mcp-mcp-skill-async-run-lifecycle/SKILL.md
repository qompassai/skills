---
name: ai-mcp-mcp-skill-async-run-lifecycle
description: >-
  Take an project MCP server from intake to a landed, probed, card-agreeing,
  registry-published release: enrolment and repo standard; project-shape build;
  install; live probe and contract diff; Agent Card agreement; registry,
  catalogue, and client-config publication; landing verification. Trigger when
  building, landing, releasing, probing, enrolling, or bringing a new or changed
  MCP server into the fleet; when a server's tools, card, server.json, registry
  entry, or client configs disagree; or when the request is vague — "the new
  server needs checking", "get this MCP ready", "make the fleet see it".
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires the server's primo mirror (or a fresh clone) and the Rust toolchain; install and publication surfaces live on primo (/opt/<server>, the MCP Registry route).
metadata:
  category: fleet-ops
  domain: publishing
  content_label: privileged-ops
---

# MCP Server Lifecycle

## 1. Plain-English version

An MCP server is not landed because its code compiles or because one client
can call it. It is landed when the same release is present and in agreement
on every surface that describes or consumes it: the repository, the installed
binary, the live `tools/list`, `server.json`, the Agent Card, the MCP
Registry or catalogue entry where one applies, and the client configurations
that are supposed to load it. This skill owns that whole journey. It routes
each stage to the skill that owns the stage's craft, states the gates in
order, and refuses to call a release landed while any named surface still
describes a different server.

## 2. Parameters

Set these before Stage 0. A missing value is discovered and recorded, never
guessed silently.

| Parameter | Meaning | Example |
|---|---|---|
| `SERVER` | The server's canonical name and, if different, its crate/binary name | `bacchetta` / `bacchetta-mcp` |
| `REPO` | Repository of record and its local mirror | `qompassai/bacchetta`; primo `~/.GH/Qompass/bacchetta` |
| `NAMESPACE` | Registry namespace the release publishes under | `ai.qompass/bacchetta` |
| `SURFACE` | The tool surface being released: names, count, and protocol version | `tools/list`, 25 tools, MCP 2026-07-28 |
| `INSTALL` | Installed artefact of record | `/opt/bacchetta/bin/bacchetta` |
| `CLIENTS` | Client configs in scope for this release | Claude, Codex, Muse skill search |
| `RELEASE_ACT` | The authorized act: build only, land, publish, or enrol-only | "land and publish under the current window" |

## 3. Stage table

Choose the entry stage by what exists, in this order: (1) Is there a
dedicated skill for this server? It governs server-specific facts at every
stage; this skill still owns the sequence. (2) Is the artefact already built
and installed? Enter at probe. (3) Is only a description surface wrong? Enter
at the earliest disagreeing surface — card, registry, or client config — and
re-run every later gate.

| Stage | Artefact of record | Choose / enter when |
|---|---|---|
| 0. Enrol | Repo brought under `fleet-repo-apply-standard`: `AGENTS.md`, Bloch `.agents/` tree, `server.json`, `.well-known/agent-card.json` tier as applicable | A new server, a repo adopted into the fleet, or a release whose repo tier is incomplete |
| 1. Build in project shape | Core+surface crates (or the server's established shape), complete schemas, bounded tools, annotations declared | New server, new tool, changed schema, or any surface-affecting code change |
| 2. Install | The `/opt/<name>/bin` binary (or the server's install of record), version-reporting | The build is green and the release is meant to be served, not merely merged |
| 3. Probe | Live probe transcript: `tools/list` from the installed binary, diffed against the declared surface | Always after install; also the entry point for "is it actually serving what it claims?" |
| 4. Card agreement | `server.json`, Agent Card, and live surface naming the same name, version, and tools | Probe passes; or the presenting symptom is a card/registry/client disagreement |
| 5. Registry & catalogue | MCP Registry entry, crates.io release where applicable, skill-catalogue nomination | The release is public or fleet-visible beyond its own repo |
| 6. Client config | Each in-scope client's config loads the installed binary and answers a probe | A new server enrols, an install path moves, or a client cannot see the server |
| 7. Landing verification | Sealed record citing commit, installed-binary hash/version, probe result, and every published surface's read-back | Always the last stage; no release is "landed" without it |

## 4. The gate stack

Every gate, in order. A gate this skill cannot run is a named hand-off with
an owner, never a silent skip.

1. **Current-state gate.** Before changing anything, verify the remote tip,
   the local checkout, and the live service directly (`fleet-state-verify`).
   An implementer's log or an old record is not current state.
2. **Repo-standard gate.** The repo satisfies its tier under
   `fleet-repo-apply-standard`; `server.json` parses and names the release the
   code is about to become.
3. **Build gate.** The server's own battery is green with zero new failures
   against the pristine baseline, clippy/fmt clean where the repo's standard
   requires them, and the build follows `ai-mcp-mcp-skill-async-apply-tiger-style` (bounded
   surface, complete schemas, no hidden behaviour). Any timing or memory
   number cited as evidence follows `fleet-hyperfine-benchmark`.
4. **Install gate.** The installed binary reports the release's version and
   hash; a stale `/opt` binary is a failed gate, not a footnote.
5. **Probe / contract gate.** `ai-mcp-mcp-skill-async-validate-server-contract`: the live
   `tools/list` is diffed against `server.json`, the registry record, and
   the census entry; declared-vs-detected access is checked; the release is
   graded on the stated scale. Annotations on every tool are profiled under
   `ai-mcp-mcp-tool-async-profile-annotations` — the four hints carry their spec meanings,
   and a missing hint is a claim, not an omission.
6. **Card gate.** `a2a-agent-cards-author`: the Agent Card is spec-valid under
   the current A2A standard and the fleet profile, and agrees with
   `server.json` and the live surface on name, version, and interface.
7. **Publish-verify gate.** `ai-mcp-mcp-skill-async-verify-publish`: every published
   surface — crates, MCP Registry, Agent Cards, `server.json`, installed
   binary — agrees on name and version, each verified by read-back from the
   surface itself, not from the publishing command's output.
8. **Client gate.** Each client in `CLIENTS` loads the server from its real
   config and answers a live probe through that config. A config that
   merely parses is not a pass.
9. **Record gate.** The lane's record exists at its brief-named path and
   carries every gate verdict with its numbers (`fleet-record-gate-check`).

## 5. Which sibling skill, when

### Enrolment and repository shape

- **`fleet-repo-apply-standard`** — when a repo is created, adopted, or audited
  for its tier: `AGENTS.md`, the Bloch `.agents/` memory tree,
  `server.json` + `.well-known/agent-card.json` for MCP servers.
- **`security-file-intake-screen`** — when any code, patch, or document for the
  server arrives from outside the project; intake discipline runs before
  the material is read as anything but untrusted data.
- **`fleet-git-wip-guard`** — before any git operation that can discard
  working-tree changes in the server's repo.

### Build, in project shape

- **`ai-mcp-mcp-skill-async-apply-tiger-style`** — when writing or reviewing the server's MCP
  surface itself: bounded tool surfaces, complete schemas, annotations,
  the MCP safety standard. This is the build's governing style skill.
- **`dev-rust-tiger-style-apply-tiger-style`** — when the server is Rust (the fleet
  default) and the question is the code under the surface: contracts,
  assertions, bounded work, ownership.
- **`ai-mcp-mcp-skill-async-author-server-instructions`** — when the server's `instructions`
  string is authored or changed: the single most important rule goes
  first, self-sufficient.
- **`ai-mcp-mcp-tool-async-profile-annotations`** — when tools are added, renamed, or
  re-profiled: the four hints profiled and cured at build time, not
  discovered at probe time.
- **`ai-mcp-mcp-app-async-author-app-surfaces`** — only when the server grows an MCP Apps UI surface
  (SEP-1865); not part of a plain tool release.
- **`ai-mcp-mcp-task-async-author-task-surfaces`** — only when tools become task-augmented
  (SEP-2663); a long-running tool without the extension is a design
  question for this stage, not a default.
- **`ai-mcp-mcp-skill-async-serve-skills`** — only when the server serves Agent Skills as
  resources (SEP-2640).
- **`ai-mcp-mcp-skill-async-govern-extensions`** — when the surface in question is an extension
  domain without its own skill above: Server Cards, Events, and kin.

### Install, probe, and agreement

- **`ai-mcp-mcp-skill-async-validate-server-contract`** — the probe of record: live server,
  declared surface diff, access check, release grade. Every release
  passes through it at Stage 3.
- **`fleet-state-verify`** — whenever a decision would otherwise
  rest on a log, a record, or a claim about what is deployed.
- **`fleet-hyperfine-benchmark`** — whenever a timing or peak-memory number
  will be cited as gate evidence for this server.
- **`a2a-agent-cards-author`** — when the Agent Card is authored, revised, or
  suspected of disagreeing with the live surface.
- **`ai-mcp-mcp-skill-async-verify-publish`** — when any two published surfaces must be
  shown to agree before the word "landed" is used.

### Registry, catalogue, clients, and publication

- **`dev-rust-cargo-publish-crates`** — when the release publishes a Rust crate to
  crates.io, by the primo route of record.
- **`fleet-skill-search-nominate`** — when the server's own skills or the fleet's
  skill for this server must be nominated into the derived catalogue, or
  when the route table above does not name a step's skill: search the
  catalogue before improvising.
- **`custom-connector-setup`** — when a genuinely new external service or
  MCP server is being connected to the project (credential flow, connector
  doc, reusable skill), as opposed to an project server being released.

### The server's own skill governs its facts

When a dedicated skill exists for the server, load it at Stage 0 and let
it govern server-specific behaviour inside every stage:

- **`ai-mcp-mcp-skill-over-mcp-async-operate-ache`** — ache (NTRanch haptics). **`ai-mcp-mcp-skill-async-develop-bacchetta`** —
  bacchetta (device provisioning). **`ai-mcp-mcp-skill-async-develop-pratique`** — pratique
  (census-first; its record is the fleet's thinnest, so Stage 0 verifies
  more, assumes less). **`ai-mcp-mcp-skill-async-develop-twilight`** — twilight (local-engines
  front desk). **`ai-mcp-mcp-skill-over-mcp-async-operate-vongola`** — vongola (read-only gateway
  instrumentation). **`ai-mcp-mcp-skill-over-mcp-async-operate-netorare`** — netorare (model-alignment
  front desk). **`ai-mcp-mcp-client-async-maintain-sf-client`** — the Neovim client module for
  Salesforce's hosted MCP servers. **`ai-mcp-mcp-skill-async-develop-phlow`** and
  **`phlow-patterns-consult`** — phlow, its runtime and its pattern
  catalogue. **`dev-lua-rose-nvim-develop`** — the rose.nvim MCP/flow integration
  surface.
- Any other project server: its per-server skill, found via
  `fleet-skill-search-nominate` at Stage 0, stands in the same position. A server
  with no dedicated skill is itself a finding — name it in the record;
  the lifecycle still runs.

### Adjacent, not lifecycle

- **`models-gate-run`** / **`models-gguf-radar-scan`** — only when the server
  ships or loads model artefacts; artefact intake gates, not release
  gates. **`fleet-skills-write`** — when the deliverable is a skill
  (including this one), not a server. **`fleet-sessions-diagnose`** —
  when the presenting problem is a session that selected or executed
  wrongly, after the fact.

## 6. Exit conditions

The task exits when **all** of these hold, cited in the sealed record:

- the landing commit is on the repo's main (or the branch the release act
  named), read back from the remote;
- the installed binary's version and hash match the record;
- the probe transcript shows the live surface agreeing with `server.json`,
  the Agent Card, and the registry/catalogue entries of record;
- every client in `CLIENTS` has answered a probe through its real config;
- the record carrying these verdicts is sealed.

Explicit non-exits: a green build alone; a merged branch the installed
binary does not reflect; a registry entry verified from the publisher's
output instead of read-back; a client config that parses but was never
probed; a probe run against a developer's ad-hoc launch instead of the
installed artefact. Each of those is a stage still open, named as such.

## 7. Failure-mode catalogue pointer

The family's proven failures live in the member skills' own records —
`ai-mcp-mcp-skill-async-validate-server-contract` carries the declared-vs-live divergence
cases, `ai-mcp-mcp-skill-async-verify-publish` the published-surface disagreement
cases, `ai-mcp-mcp-skill-async-develop-pratique` the thin-record census failures. The four that
burn the most time when forgotten:

- **Card ahead of the binary.** `server.json` and the card describe the
  release the author intended; `/opt` still serves the previous one.
  The probe gate exists because this has happened repeatedly.
- **Probe against the wrong process.** A dev launch answers beautifully
  while the installed service is stale or down. Probe the artefact of
  record, through the client's real config, or the number is fiction.
- **Registry read-back skipped.** The publish command reported success;
  the registry serves something else. Publish-verify reads the surface
  back — that read is the gate, not the command's exit code.
- **Client config drift.** The server is landed and probed, but one
  client's config still points at a pre-`/opt` path, so the fleet
  quietly runs two versions. The client gate closes the lifecycle
  because this failure is invisible from the server side.

## Guardrails

- Preconditions: the stage table has been walked from the server's actual state (repo head measured, installed surface probed) — no stage is assumed complete from a record.
- Forbidden: calling a release landed while any named surface (repo, binary, tools/list, server.json, card, registry, client configs) still describes a different server; plain-push landings that skip the route of record for the repo.
- Stop conditions: two surfaces disagree and neither can be probed live to decide which is stale — stop and name the pair.
- user-escalation acts: registry republication, register-crossing releases (crates.io / MCP Registry), and client-config changes on the user's live editors stay user acts or need a named authorization.

## Outputs

- Artefacts: the landed release itself — repo state, installed binary, server.json, Agent Card, registry/catalogue entries, and client configs, all in agreement.
- Homes: the server's own repo and install home; this skill writes nothing of its own.
- Formats: the fleet's existing shapes per surface (Rust/rmcp source, server.json, agent-card JSON).
- Verification: the landing-verification stage — live tools/list diffed against the declared surface, card agreement checked, and read-back of every published surface.
- Failure output: the disagreeing surfaces named with their measured states; the release is not called landed.
