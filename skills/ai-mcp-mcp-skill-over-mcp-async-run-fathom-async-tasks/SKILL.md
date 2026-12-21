---
name: ai-mcp-mcp-skill-over-mcp-async-run-fathom-async-tasks
description: >-
  Operate fathom's task-shaped tools across sessions: submit a
  long-running extraction-class call as an MCP Task in one session,
  persist the handle, and collect the result by handle in a fresh
  session — including the no-re-discover rule (a collecting session
  that re-runs server/discover rebinds itself and orphans prior
  handles with 'unknown task'; go straight to tasks/get). Covers
  the persistent `fathom serve --http` requirement (the Tasks store
  is in-process memory; a stdio spawn dies with its session and
  takes its handles with it), polling at the server's stated
  pollIntervalMs, and TTL expiry handling. Use when a fathom call
  must outlive its session, when collecting a previously submitted
  fathom task, or when a collect fails with 'unknown task'.
  Trigger keywords: fathom tasks, submit collect, tasks/get,
  cross-session collect, unknown task, no-re-discover, task handle,
  SEP-2663 fathom.
---

# Fathom async tasks — submit in one session, collect in another

> Composition skill. The generic Tasks lifecycle (five states,
> `CreateTaskResult`, the `-32021` refusal) is the authoring
> discipline in `ai-mcp-mcp-task-async-author-task-surfaces`; this
> skill is the *operating* pattern for fathom as a client, measured
> in the D7 seed battery (2026-12-19, record
> `records/` §7.2).

## Why the shape is forced

Fathom's MCP Tasks store is **in-process memory**. A stdio spawn
dies with its session and takes its task handles with it, so
cross-session collect is only possible against **one persistent
`fathom serve --http` instance** that both sessions talk to. That
is also the service model the composition amendment itself
specifies — the approximation is faithful to the design under use.

The task-capable set is fathom's extraction class (37 tools,
policy-gated before any task exists). Whether a given call comes
back task-shaped is the **server's sole decision** per request;
the client asks for task augmentation and accepts either shape.

## The pattern

1. **Submit.** In session 1, against the persistent HTTP instance,
   make the call task-augmented. The server returns a
   `CreateTaskResult` with the task handle. A synchronous result
   instead of a handle is a valid outcome — the server decided;
   record the result and stop.
2. **Persist the handle before the session ends.** Write the
   handle, the tool name, the arguments, and the submission time
   into the task's record or run artefact. A handle that lives
   only in a dying session's transcript is a lost result.
3. **Poll or walk away.** While session 1 lives, poll `tasks/get`
   at the server's stated `pollIntervalMs` — no faster. The five
   states are `working`, `input_required`, `completed`, `failed`,
   `cancelled`; terminal results stay readable until `ttlMs`
   expiry.
4. **Collect in a fresh session — go straight to `tasks/get`.**
   **THE NO-RE-DISCOVER RULE:** a collecting session that re-runs
   `server/discover` rebinds the session and **orphans every prior
   handle** — the subsequent `tasks/get` answers `unknown task`
   (measured firsthand in the battery: handles survive connection
   close, but not a re-discover). The stock-harness instinct to
   discover on connect is exactly the move that breaks collection.
   Connect, skip discover, call `tasks/get` with the saved handle.
5. **Verify the payload, not the status string.** Completion is
   the artefact in hand: extracted files on disk with matching
   SHA-256, a census result equal to its ground truth on the
   task-relevant fields. A `completed` status with an unverified
   payload is an uncollected task.

## Measured behaviour (seed battery, 2026-12-19)

- T3 (`extract_zip_archive` on a 3-file fixture) and T4
  (`census_game_tree`), each submitted in session 1 and collected
  by a fresh session: **3/3 legs completed under every seed
  strategy arm**; the control arm (tool absent from the profile)
  failed as required. Extracted files SHA-256-verified; census
  results matched the frozen ground truth.
- The re-discover failure was reproduced in the same runs: a
  collecting session that re-ran `server/discover` first got
  `unknown task` for handles from the earlier session.

## Failure modes

- **`unknown task` on collect** — the handle's session re-discovered,
  the HTTP instance restarted (in-process store), or `ttlMs`
  expired. Diagnose in that order; only TTL expiry is
  unrecoverable, and it means re-submitting the work, not
  reporting the task as failed.
- **Handle lost with a stdio session** — the pattern was run
  against stdio. Restart under `serve --http` and re-submit.
- **`input_required`** — the task is waiting on input, not stuck;
  answer it via `tasks/update` or report the blocker; do not
  cancel-and-resubmit as a first move.
- **Polling faster than `pollIntervalMs`** — wastes the session
  and can starve the run; the stated interval is the contract.

## Chains

- Per-tool sections for the extraction-class tools live in their
  folded family skills (games pack tranche of this layer).
- The seed strategies that decide which profile a session serves
  are D7's subject; the battery record above is the evidence.
