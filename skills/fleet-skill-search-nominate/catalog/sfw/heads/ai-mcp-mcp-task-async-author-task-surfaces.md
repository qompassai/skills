---
name: ai-mcp-mcp-task-async-author-task-surfaces
description: >-
  Author MCP Tasks surfaces (the io.modelcontextprotocol/tasks
  extension, SEP-2663, Stable 2026-07-28) on project MCP servers:
  task-augmented tools/call returning CreateTaskResult with
  resultType "task", server-sole-decider negotiation, the -32021
  missing-capability refusal, the five-state lifecycle driven by
  tasks/get, tasks/update and tasks/cancel, ttlMs and
  pollIntervalMs discipline, and status notifications. Conversion
  of an existing synchronous call to task-shape is never a
  default: it requires the standing rule's recorded
  trial-and-compare on the same workload first. Use when adding,
  reviewing, or ruling fit for a Tasks surface on any fleet MCP
  server, or when a call's duration or approval-wait shape is
  being considered for task conversion. Trigger keywords: MCP
  Tasks, SEP-2663, io.modelcontextprotocol/tasks, CreateTaskResult,
  task-augmented, tasks/get, long-running tool call.
compatibility: Requires an project MCP server under authoring or review, with the SEP-2663 specification and schema of record (Stable 2026-07-28) available as the primary source.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# MCP Tasks — the project authoring discipline (SEP-2663)

One job: every task-shaped surface in this project is built the
same way — a task is an augmentation of an ordinary `tools/call`,
decided by the server per request, visible only to clients that
declared the extension on that request, and driven through one
five-state lifecycle — and no existing synchronous call is
converted to task-shape without the recorded trial-and-compare
of §6 first.

**Fleet state (corrected 2026-12-12, MCP Tasks wiring lane;
record: `~/workspace/mcp-tasks-wiring-20261212/RECORD.md`).**
The paragraph this replaces claimed no project server was
task-shaped; a firsthand census disproved it. Task-shaped and
advertised: **fathom** (37 extraction-class tools; no approval
hold — its policy engine gates before any task exists),
**phlow** (`phlow_run`; operator-approval hold via
`input_required`), **ardor** (localization jobs; the fleet's
one DURABLE store), **netorare** (finetune-class tools). The
wannier template (rmcp/mcp-app-repo cell) ships the mechanism
wired over rmcp 3.8.0's native `TaskManager` with a
no-augmentation shipped policy and the two-shape comparison
harness as gate tooling. One fleet-wide defect was found and
cured the same day: all four hand-rolled stores minted
sequential task ids, contrary to SEP-2663's unguessable-id
requirement; ids are now `task-` + 128-bit random hex
everywhere. Torogao's named heavy tools are fit but unwired
(blocked on its MCP-features landing); model-gate/gguf-radar
have no MCP server (CLIs) — no-fit; bunker is last (HTTP).

Sources of record: the primary-source review of
`modelcontextprotocol/ext-tasks` in the sibling Apps skill
(`~/workspace/custom-skills/ai-mcp-mcp-app-async-author-app-surfaces/references/primary-sources.md`
§6) — SEP-2663, Stable schema/spec revision 2026-07-28,
`specification/2026-07-28/tasks.md` (911 lines), the 350-line
schema per revision, and the TypeScript package
`@modelcontextprotocol/ext-tasks` (requester/receiver halves,
read for shape only; the project is Rust/rmcp). Licence:
Apache-2.0; this skill's text is re-derived into project wording,
never copied, except for protocol identifiers, method names,
and field names (facts, not expression). Where this skill and
the Stable spec ever disagree, the spec governs and the
disagreement is named, not silently resolved.

## References index

Load this body first; open references on demand.

- `references/task-lifecycle.md` — the lifecycle in depth: the
  negotiation sequence, the `CreateTaskResult` shape, each of
  `tasks/get` / `tasks/update` / `tasks/cancel` and the status
  notifications, the five statuses and their transitions, the
  TTL/poll discipline, and the error-handling chapter's project
  reading (including `-32021` and the HTTP routing headers).
- `references/conformance-tasks.md` — the acceptance mapping in
  depth: the TEN dedicated conformance scenarios named one by
  one, what each asserts, their `not_scored` status under
  SEP-1730, and the project proof that substitutes until a suite
  run against a task-shaped project server exists.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-task-async-author-task-surfaces/SKILL.md (~4459 est. tokens)
