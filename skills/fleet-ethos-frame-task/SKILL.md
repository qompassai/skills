---
name: fleet-ethos-frame-task
description: Frame an agent task with a confirmed intent record — purpose, boundaries, success criteria — where every field is either confirmed by the requester or honestly marked unknown. Use when commissioning a lane, a subagent, or any multi-step task whose framing will be shared between author, worker, and reviewer.
metadata:
  domain: governance
---

<!-- Provenance: adapted from NVIDIA skill `ethos-orchestrate` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. The ETHOS file format is not adopted; the confirmed-intent standard is, fitted to the estate lane-brief system. -->

# Confirmed intent

Before work starts, write the intent record the worker and reviewer will share:

- **Purpose** — what outcome, in one or two sentences.
- **Boundaries** — what is out of scope, what must not be touched, what needs separate approval.
- **Success criteria** — the gates the result will be judged by, stated measurably where the domain allows.
- **Unknowns** — everything the framing needs but does not yet know.

## The honesty rule (the point of this skill)

Every field is either **confirmed** (the requester said it, or a record shows it) or written as `_(none)_` / "unknown". Never fill a gap with a plausible guess: a guessed boundary reads as an instruction, and a guessed success criterion gets optimised against. An honest blank surfaces the question while it is still cheap.

## Estate fit

This standard rides inside the existing lane-brief template rather than replacing it: the brief's scope, gates, and stop conditions are the intent record; fields the commissioner cannot fill stay blank and are named as open questions in the brief, not silently defaulted. Where a brief_check-style gate exists, an unfilled-but-required field fails the check instead of passing on invented text.

## Procedure

1. Draft the record from the request and the records it cites — nothing else.
2. Mark each field confirmed or unknown; resolve unknowns by asking or by reading the cited record, never by inference from similar past tasks.
3. Hand worker and reviewer the same record. Disagreements about framing are settled against it, and amendments are written into it (dated), not carried in chat.

## Guardrails

- Preconditions: a task is being commissioned whose framing will be shared between author, worker, and reviewer; the request and the records it cites are available to draft from.
- Forbidden: filling any field with a plausible guess — a guessed boundary reads as an instruction and a guessed success criterion gets optimised against; drafting from similar past tasks instead of the cited records; carrying amendments in chat instead of writing them into the record, dated.
- Stop conditions: a required field cannot be confirmed or honestly marked unknown from the request or its cited records — surface it as an open question before work starts; worker and reviewer disagree on framing — settle it against the record first.
- Owner-escalation acts: resolving an unknown that only the requester can confirm is the requester's act; this skill asks, it does not infer the answer.

## Outputs

- Artefacts: the confirmed intent record — purpose, boundaries, success criteria, and unknowns — where every field is either confirmed by the requester or honestly marked `_(none)_` / "unknown".
- Homes: inside the existing lane-brief template (the brief's scope, gates, and stop conditions are the intent record); the same record is handed to worker and reviewer.
- Formats: the brief template's fields; amendments are written into the record, dated, not carried in chat.
- Verification: each field is traceable to the requester's words or a cited record; a brief_check-style gate fails an unfilled-but-required field instead of passing on invented text.
- Failure output: the fields that remain unknown, named as open questions — never a complete-looking record built on inference.

