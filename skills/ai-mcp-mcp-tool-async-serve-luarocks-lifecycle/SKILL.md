---
name: ai-mcp-mcp-tool-async-serve-luarocks-lifecycle
description: >-
  Serve the LuaRocks lifecycle as MCP tools and tasks on
  skillhost: make, update, test, validate, and publish as
  composable verbs — fast verbs as plain tools, long verbs
  task-shaped under SEP-2663, publish behind an approval
  hold — with the lifecycle skills served as resources under
  SEP-2640 and gunsmith/bespoke as the catalogue. Use when
  wiring the rock lifecycle into skillhost or a fleet MCP
  surface. Trigger keywords: rocks over MCP, skillhost,
  SEP-2640, SEP-2663.
compatibility: Requires skillhost (the project LuaSkills-style MCP host) with gunsmith as the SFW catalogue, and the custom.luarocks connector route available for the publish verb.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: software-development
  language: lua
---

# LuaRocks over MCP — the lifecycle as tools, tasks, and served skills

One job: compose three things that already exist into one
working surface — the lifecycle procedure
(`dev-lua-luarocks-manage-lifecycle`), the publish route (`luarocks`),
and the project's two MCP disciplines (`ai-mcp-mcp-skill-async-serve-skills` for
serving skills, `ai-mcp-mcp-task-async-author-task-surfaces` for task-shaped calls) — hosted
on skillhost, the project's LuaSkills-style MCP host, with the
twins (gunsmith for SFW, bespoke for NSFW) as the catalogue the
surface reads and writes.

## The distinction this skill exists to hold

Skills-over-MCP is **not** an agent using a skill. Three
different things are in play, and the composition fails if they
are blurred:

- A **skill on disk** (a SKILL.md an agent reads) is guidance.
  Nothing is served; nothing is callable.
- **Skills served over MCP** (SEP-2640, `ai-mcp-mcp-skill-async-serve-skills`) means
  the server exposes the skill itself as a resource under a
  `skill://` URI — enumerated by `skills/list`, fetched by
  `skills/get`, every file digest-pinned — so a client discovers
  and retrieves the *procedure* from the server.
- **Tools and tasks** are how the verbs get *executed*: the
  server runs make/test/publish; the client calls them.

This surface does all three deliberately: skillhost **serves**
the lifecycle skills as resources (so any connected harness
retrieves the same procedure the fleet uses), and **exposes**
the lifecycle verbs as tools/tasks (so the procedure is not just
read but run, under the gates). Serving the skill without the
tools is a library; tools without the served skill is a black
box; the project pattern is both, identified as the pair
server-identity + URI, never the URI alone.

## The verb table (shape decided per verb, not by habit)

| Verb | Shape | Why |
|---|---|---|
| `rock_make` | plain tool | Bounded, fast, idempotent against a named tree; returns the build result synchronously. |
| `rock_lint` | plain tool | One rockspec, one verdict — the fast half of validation. |
| `rock_test` | **task** (SEP-2663) | Suites run long and stream; task-augmented `tools/call`, polled via `tasks/get`, cancellable via `tasks/cancel`. |
| `rock_validate` | **task** | The four-gate stack includes a clean-tree install; minutes, not seconds. Its result is the gate record, per gate. |
| `rock_update` | **task** | Bump + rebuild + retest is validate-shaped work; the bump decision (upstream vs revision) is an input, never the server's invention. |
| `rock_publish` | **task with an approval hold** | Outward and effectively irreversible; see below. |

Task discipline is `ai-mcp-mcp-task-async-author-task-surfaces`', applied whole: the server
is the sole decider on augmentation, a client that did not
declare the tasks extension gets the `-32021` refusal rather
than a silent synchronous fallback, task ids are unguessable
(`task-` + 128-bit random hex), and `ttlMs`/`pollIntervalMs` are
set from the verb's real duration class. No verb is converted to
task-shape by default outside this table, and a change to the
table is a recorded ruling, not an implementation detail.

## Publish is the gated verb

- `rock_publish` never runs straight through. It stages
  everything the `luarocks` route needs (packed rock, gate
  record from `rock_validate`), then holds in `input_required`
  until an operator approves — the same approval-hold shape
  phlow's `phlow_run` uses, and the same authorization rule as
  `dev-rust-cargo-publish-crates`: an explicit user authorization naming
  the rock and the version. A window or standing authorization
  covers only its named scope.
- Approval executes the connector route (moonrocks two-step via
  `custom.luarocks`, surrogate byte-for-byte in the path
  segment) and finishes with the read-back: public listing 200,
  `luarocks search` finds it, and the result carries both.
- A publish task that cannot produce a passing `rock_validate`
  record for the exact artefact being published refuses before
  the hold — approval is asked for a proven rock, never for a
  hope.

## Registry wiring

- The catalogue of record is the twins': a published rock lands
  as a gunsmith card (SFW) or bespoke card (NSFW) carrying the
  rockspec digest, the version, the gate record's handle, and
  the public listing URL — so "what do we publish, at what
  version, proven how" is answered by the registry, not by
  scraping luarocks.org.
- skillhost's own package lifecycle (layered discovery,
  hash-verified install/uninstall) is the model for the server's
  local state: trees it builds in are named, bounded, and
  disposable; no verb mutates the project's source trees — make
  and test run against scratch trees, and the only outward write
  in the whole surface is the approved publish.

## Honest state

~~No project server serves skills yet~~ **(struck 2026-12-19,
GQ-10, Rule 13: gunsmith serves skills over MCP today —
SEP-2640, primo `~/.GH/Qompass/gunsmith/src/skillserve.rs`,
landed `878ada8`, installed at primo `/opt/gunsmith`; see
`ai-mcp-mcp-skill-async-serve-skills` for the correction of
record)**, and this composition is
written ahead of its build (build-ahead doctrine), as the
authoring discipline for the lane that wires it — the same
posture `ai-mcp-mcp-skill-async-serve-skills` states for the registry T2 serving
build. Do not present the verb table as a live surface. When the
build lands, this skill is updated with the server's identity,
its card handle, and the spec revisions it built against
(SEP-2640 is Beta-stage; SEP-2663 is Stable 2026-07-28), and any
disagreement found in the building is named here, not silently
resolved.

## Companions

- `dev-lua-luarocks-manage-lifecycle` — the procedure these verbs run.
- `luarocks` — the publish route `rock_publish` executes.
- `ai-mcp-mcp-skill-async-serve-skills` — the SEP-2640 serving discipline.
- `ai-mcp-mcp-task-async-author-task-surfaces` — the SEP-2663 task discipline.
- `ai-mcp-mcp-skill-async-run-lifecycle` — how the hosting server itself is
  enrolled, probed, and landed.
- `ai-mcp-mcp-skill-async-verify-publish` — the read-back standard the
  publish verb's close-out follows.
- `dev-rust-cargo-publish-crates` — the authorization precedent for an
  outward, irreversible publish act.

## Guardrails

- Preconditions: the verb's shape is decided per the verb table (fast verbs as plain tools, long verbs task-shaped under SEP-2663) and, for publish, the packed rock and its gate evidence are complete before the approval hold is requested.
- Forbidden: publishing without the approval hold clearing — publish is the gated verb, outward and effectively irreversible; serving the lifecycle skills by any route other than SEP-2640 resources on skillhost as the body states; crossing the catalogue twins — gunsmith is the SFW catalogue and bespoke the NSFW one, and the two are never crossed.
- Stop conditions: a make, test or validate gate fails, or the approval hold does not clear — stop that verb and name it; publish never proceeds on an assumed approval.
- user-escalation acts: the publish approval itself, and admitting a new rock to the public listing, are user/operator acts behind the approval hold, never lane acts.

## Outputs

- Artefacts: the lifecycle acts of record — make, update, test and validate results per verb, the served lifecycle skills under SEP-2640, and, behind the approval hold, the publish result carrying both the connector route's outcome and the public listing read-back.
- Homes: the rock tree under work for build artefacts; lifecycle readings land in the calling lane's record home.
- Formats: the MCP tool and task result shapes per verb, with publish reported in the dual form the body names (connector result plus listing verification).
- Verification: a publish stands only on the listing read-back (luarocks search finds the rock at the published version) reconciled against the connector result; test and validate verdicts quote the gates' own outputs.
- Failure output: the failing verb's refusal or gate verdict verbatim, naming the stage and, for publish, the hold state it stopped at.
