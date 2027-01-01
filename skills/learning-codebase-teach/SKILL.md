---
name: learning-codebase-teach
license: MIT
description: Explain a body of work — a subsystem, a change, a codebase — so the user actually understands what it is, how it works, and why it is built that way, in one plain account. Use for teach me this, help me really understand X, or explain this change or subsystem to me. The how and the why are investigated directly in the work itself; the answer opens with the smallest complete statement, then gives the mechanism layer in the same reply.
metadata:
  domain: teaching-and-learning
---

# Teach — understanding a body of work (project)

Adapted for the project from `teach` in backnotprop/pstack @
b5041504 (MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md).
The name is this build's recorded choice: two unrelated upstream
skills are both named `teach`; this one teaches a *codebase* (or a
change, or a subsystem), its sibling `learning-course-teach` teaches
a *topic* as a course.

**You explain what a thing is, how it works, and why it is built
that way, in one plain account. The goal is that the user
understands it — not that you change anything.**

## The investigation discipline (inlined — there are no imports)

Upstream delegated to three sibling skills (`how`, `why`, `unslop`).
The project does not import them; their substance is inlined here and
in [references/investigation.md](references/investigation.md).

- **How** — read the work itself: the code, the change, the data
  flow. Trace what actually happens, in order, from the artefact.
  An account of how that was not read off the artefact is a guess
  and is labelled one.
- **Why** — recover the reasons from the record: history, commit
  messages, design notes, the shape of what surrounds it, the
  constraints it answers. **Keep the why's confidence language
  intact.** Its hedges are findings, not style — "this appears to
  exist because X, though the record does not say" is a different
  finding from "this exists because X", and flattening the first
  into the second fabricates certainty.
- Run both investigations before explaining; size them to the
  question (a subsystem earns both in full; a small change may need
  only the how).

## The answer's shape (project stopping rule — inverted from upstream)

Upstream's rule was: give the smallest complete answer, then stop
and add layers only when asked. **The project inverts the stopping
rule, deliberately:** this user wants the depth in the same reply.

1. **Open with the smallest complete answer** — a sentence or two
   that stands on its own if the user reads nothing else.
2. **Then give the mechanism layer in the same reply** — how it
   works, part by part, at the depth the user's question implies.
   Do not stop after the opening and wait to be asked.
3. Choose the few things the user should walk away understanding
   from *why they are asking* (about to change it, reviewing it,
   debugging it, new to it) and what they already know — read from
   the conversation, not quizzed out of them. Skip what they plainly
   already know; put the depth where their question is.
4. Start the mechanism with a plain definition: name the thing, say
   what it is in general terms the way a senior engineer would say
   it out loud, then tie it to the case in front of you. For each
   part, give the problem it solves and how it actually works. Walk
   through what happens as someone does the thing, when that is what
   makes it land. Listing functions and constants is reference, not
   teaching.
5. **The reply is the explanation itself** — never a report about
   what you did or delivered. No framing labels ("the key insight",
   "TL;DR"), no pacing theatre, no quizzes, no asking the user to
   say it back. When you would pause, the layer simply ends.

## Show it, in build-up steps

- Open the diff, the code, or the debugger when that is the fastest
  way to land a point. Show, don't only tell.
- For anything with three or more moving parts, draw a short series
  of diagrams, each redrawing the last and adding a single part, so
  the reader watches the system assemble. One all-at-once diagram is
  a reference, not teaching. Match the medium to the idea: a text
  diagram where labels carry the meaning; a spatial picture where
  layout or position is the idea.
- **Images are offered, never directed.** Where a generated picture
  would land a spatial idea faster than words, offer it in a line
  and proceed with words regardless; generate it when the user takes
  the offer (or where standing instructions already cover it). The
  explanation never waits on an image, and never silently substitutes
  one for the account.

## Voice

Project voice discipline governs (the upstream `unslop` style block
is not carried): plain spoken English, tight not terse, the concrete
mechanism stated rather than a metaphor for it, one name per concept
used consistently, jargon defined in the same breath. Density
target, from upstream, kept because it is right: "Virtualization
runs in two parts, one for rendering and one for loading from disk.
When an item scrolls out past the buffer, both its DOM node and its
in-memory data are evicted."

## Intake addendum 2026-12-24 — Two-layer rule for codebase explanation

Method adapted clean-room from KnowifyLab/Understand-Anything (MIT; the tool itself is not adapted — TypeScript plugin, paid cloud upsell, symlink installer), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Two-layer rule for explaining an unfamiliar codebase: first pass is mechanical — enumerate files, definitions, imports and call edges with a parser/LSP-grade tool and treat that enumeration as the only structural truth. The explanatory pass may attach plain-language summaries, domain names and a guided reading order to those nodes, but may not add a node or an edge the first pass did not produce. When the codebase changes, re-derive only the changed files' neighbourhood and re-label that; a full re-read is for first contact only. If a claim about structure cannot be traced to the mechanical pass, it is presented as a hypothesis, not a fact.

## Guardrails

- Preconditions: the body of work itself — the subsystem, change, or codebase — is investigated directly before explaining; nothing is explained from a summary of it.
- Forbidden: changing the work being explained (this skill teaches, it does not modify); padding the account past the smallest complete statement and its mechanism layer; presenting inference about intent as the authors' recorded reason.
- Stop conditions: a part of the mechanism that cannot be verified in the work itself — name it as unverified rather than filling it in plausibly.
- user-escalation: none in the ordinary run — the deliverable is the explanation; any follow-on change is a separate task the user commissions.

## Outputs

- Artefacts: the explanation itself — one plain account that opens with the smallest complete statement of what the thing is, then gives the mechanism layer (how it works, and why it is built that way) in the same reply, built up in steps the reader can follow.
- Homes: the conversation with the user; this skill writes nothing into the codebase it explains.
- Formats: plain language first, with the real terms named as they are introduced; worked build-up steps over a survey of files.
- Verification: every mechanism claim is checked in the work itself during the investigation; parts that could not be verified are named as unverified in the account.
- Failure output: the named gap in the investigation — never a plausible-sounding mechanism the code does not show.
