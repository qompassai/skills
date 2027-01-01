---
name: research-wide-run
description: >
  Run broad parallel research across many independent inputs with one
  shared output schema and one normalized result set. Use for wide
  research, parallel research, high-volume lookup, and screening tasks.
metadata:
  domain: research-and-evaluation
---

# Wide Research

## Host contract

This skill is model-agnostic: it runs on any host model that supplies the capabilities and bindings below. A binding is an adapter point — a role the host fills with its own service or tool; roles are named generically, never by product.

Assumed capabilities:
- Splitting a request into independent per-item tasks
- Defining a minimal, explicit output schema and holding workers to it
- Normalizing, deduplicating, and reconciling many partial results

Bindings:
- **Coordinator dispatch** (required): runs exactly one coordinator for the whole operation, which assigns one worker per input and collects their results. Workers may run concurrently through a parallel execution mechanism with explicit concurrency control.
- **Research sources** (required): whatever lookup, search, or reading access each worker needs for its single item.
- **Run inspection** (optional): shows a long batch's progress, per-item state, and resource use so concurrency can be tuned.

Approval discipline: starting the fan-out is the user's request itself; no outward or irreversible action is inherent to this skill. Do not expand the input list, widen the schema, or send results to anyone beyond the user without the user's approval.

## Provenance

Re-authored 2026-12-17 by pass records/ from the platform-bundled skill `wide-research`, method-only: the workflow, checks, and gates were restated in project form and no source text was copied. Platform bindings in the source were replaced by the adapter points in the host contract. Audit entry: AUDIT.md `wide-research` in the task programme home (the authoring machine `records/`).

## When to use it

- Use it when the task splits into many independent subtasks, such as
  one company, person, or topic per input.
- Use it when every subtask should return the same structured fields.
- Use it when the user asks for wide or parallel research, or for
  high-volume lookup or screening.
- Do not use it for a single-item task.
- Do not use it when subtasks depend on each other; sequence those
  instead, because parallel workers cannot see each other's results.

## Set up the operation

- Write one concise operation brief: a single sentence naming the goal.
- Prepare the input list: one independent item per element.
- Define the output schema: required fields and their allowed types.
- Write the per-input worker instructions as a template, so every
  worker is asked the same thing about its own item.
- Fix the completion format in advance: the exact shape of the final
  result object.
- Keep the schema minimal and explicit. Avoid optional or free-form
  fields unless the user asked for them.
- Deduplicate and normalize the input list before dispatching anyone.

## Run it through one coordinator

- Use exactly one coordinator for one user goal.
- Never fan out multiple sibling coordinators at the top level; the
  single coordinator is what keeps the result set coherent.
- Instruct the coordinator to assign one worker per input and to keep
  each worker scoped to its own item only.
- Give items stable keys in a long batch, so a retry or a resume can
  tell finished work from missing work.
- Keep coordination inside the run itself, not in shared counters or
  flag files that workers race on.
- Each worker returns only the schema fields for its item, plus a
  clear failure note when it cannot complete it.

## Control concurrency and failure

- Complete one item first and inspect its result quality and its
  resource needs before raising concurrency.
- Increase concurrency only while the resource needs still fit.
- Queued work that has been accepted stays queued; do not resubmit
  work that is still waiting.
- After a failure, address the cause, then retry only the missing
  work, preserving completed results and checkpoints.
- Count each completed item once, even if it needed several attempts.

## Report back

- Tell the user promptly that the wide research has started; do not
  block silently on completion.
- The coordinator returns a single result object carrying the total,
  the success count, the failure count, the per-item results, the
  per-item failures, and any notes.
- In the final report, state verified coverage as successes over the
  total, and name the unresolved gaps.
- Distinguish pending, failed, stopped, and never-started inputs;
  they are different states and must not be merged.
- Never present partial coverage as complete coverage.

## Guardrails

- Preconditions: the input list and the output schema are fixed before the fan-out starts, and exactly one coordinator owns the operation.
- Forbidden: expanding the input list or widening the schema mid-run; sending results to anyone beyond the user without the user's approval; presenting a partial reconciliation as the full result.
- Stop conditions: a worker's result cannot be normalized into the schema, or items remain unreconciled after the coordinator's pass — the gap is reported by name, never silently dropped.
- user-escalation: any outward or irreversible action the run surfaces (sending, publishing, purchasing) is the user's act, requested, never taken by the run.

## Outputs

- Artefacts: one reconciled result set — every input item answered in the declared schema, deduplicated and normalized by the single coordinator, with per-item provenance to its worker.
- Homes: the result set lands in the commissioning task's record; this skill keeps no store of its own.
- Formats: the minimal explicit schema declared before the run is the contract — prose summaries quote it, never replace it.
- Verification: the reconciliation accounts for every input item exactly once; unreconciled items are named, not dropped.
- Failure output: the list of failed or unreconciled items with the reason per item — never a clean-looking result with silent gaps.
