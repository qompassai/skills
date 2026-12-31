---
name: writing-for-agents
description: Reference for writing and editing agent-consumed documents well — skills, AGENTS.md / CLAUDE.md, and documents reached by a pointer — the vocabulary and principles that make a document predictable.
disable-model-invocation: true
metadata:
  content_label: sfw
---

A document an agent consumes exists to wrangle determinism out of a stochastic system. **Predictability** — the agent taking the same _process_ every run, not producing the same output — is the root virtue; every lever below serves it. The scope is any agent-consumed document: a skill, an `AGENTS.md` / `CLAUDE.md`, a lane brief, a doc reached by a pointer. The packaging differs; the writing does not — the same levers make each one predictable. Skill-specific mechanics (invocation, descriptions, splitting by invocation) are stated as the skill case of the general rule.

**Bold terms** are defined in [`GLOSSARY.md`](GLOSSARY.md); look them up there for the full meaning.

## Invocation

Two choices, trading different costs:

- A **model-invoked** skill keeps a **description**, so the agent can fire it autonomously _and_ other skills can reach it (you can still type its name too). It contributes to **context load** — the description sits in the window every turn. Mechanics: omit `disable-model-invocation`, and write a model-facing description with rich trigger phrasing ("Use when the user wants…, mentions…").
- A **user-invoked** skill strips the description from the agent's reach: only you, typing its name, can invoke it — and no other skill can. Zero context load, but it spends **cognitive load**: _you_ are the index that must remember it exists. Mechanics: set `disable-model-invocation: true`; the `description` becomes human-facing — a one-line summary, trigger lists stripped.

Pick model-invocation only when the agent must reach the skill on its own, or another skill must. If it only ever fires by hand, make it user-invoked and pay no context load.

Shared reference that two **user-invoked** skills both need can live in neither: with no description, neither can fire the other, so there is no skill home that reaches both. Push it to a plain file outside the skill system — **external reference** any document can point at.

When user-invoked skills multiply past what you can remember, that piled-up cognitive load is cured by a **router skill**: one user-invoked skill that names the others and when to reach for each.

## Writing the description

A **description** is the top-level **context pointer** of a model-invoked skill, and the same object appears everywhere else: a line in `AGENTS.md` naming a doc is a context pointer too, and its _wording_, not its target, decides when the agent reaches the material and how reliably. The rules below are written for descriptions and apply to every always-loaded pointer.

A model-invoked **description** does two jobs — state what the skill is, and list the **branches** that should trigger it. Every word increases **context load**, so a description earns even harder pruning than the body:

- **Front-load the skill's leading word** — the description is where it does its invocation work.
- **One trigger per branch.** Synonyms that rename a single branch are **duplication** — "build features using TDD … asks for test-first development" is one branch written twice. Collapse them; keep only genuinely distinct branches.
- **Cut identity that's already in the body.** Keep the description to triggers, plus any "when another skill needs…" reach clause.

## Information hierarchy

A skill is built from two content types — **steps** and **reference** — that mix freely: a skill can be all steps, all reference, or both. The core decision is which to use and where each sits on the **information hierarchy**, a ladder ranked by how immediately the agent needs the material:

1. **In-skill step** — an ordered action in `SKILL.md`, the primary tier: what the agent does, in order. Each step ends on a **completion criterion**, the condition that tells the agent the work is done. Make it _checkable_ (can the agent tell done from not-done?) and, where it matters, _exhaustive_ ("every modified model accounted for", not "produce a change list") — a vague criterion invites **premature completion**.
2. **In-skill reference** — a definition, rule, or fact in `SKILL.md`, consulted on demand. Often a legitimately flat peer-set (every rule of a review on one rung) — a fine arrangement, not a smell. _This skill is all reference._
3. **External reference** — reference pushed out of `SKILL.md` into a separate file, reached by a **context pointer**, loaded only when the pointer fires. (Spans _disclosed_ reference — a sibling file like `GLOSSARY.md`, still part of the skill — through fully **external reference** that lives outside the skill system and any skill can point at.)

A demanding completion criterion drives thorough **legwork** — the digging the agent does within the work — whether the skill has steps or not, since "every rule applied" binds flat reference just as "every step done" binds a sequence.

Push too little down and the top bloats; push too much and you hide material the agent actually needs. That tension is the whole decision.

**Progressive disclosure** is the move down the ladder — out of `SKILL.md` into a linked file — so the top stays legible. Mechanics: a linked `.md` file in the skill folder, named for what it holds (this skill discloses its full definitions to `GLOSSARY.md`). Some skills are used in more than one way, and each distinct way is a **branch** — different runs taking different paths through the skill. Branching is the cleanest disclosure test: inline what every branch needs, and push behind a pointer what only some branches reach. A **context pointer**'s _wording_, not its target, decides when and how reliably the agent reaches the material.

Where the ladder decides _how far down_ a piece sits, **co-location** decides _what sits beside it_ once there: keep a concept's definition, rules, and caveats under one heading rather than scattered, so reading one part brings its neighbours with it. Scattering and **duplication** are distinct failures: scattering fragments one meaning across many places; duplication repeats one meaning in two.

## When to split

**Granularity** is how finely you divide skills, and each cut spends one of the two loads, so split only when the cut earns it. Two cuts:

- **By invocation** — split off a **model-invoked** skill when you have a distinct **leading word** that should trigger it on its own, or another skill must reach it. You pay **context load** for the new always-loaded **description**, so that independent reach has to be worth it.
- **By sequence** — split a run of **steps** when the steps still ahead (a step's **post-completion steps**) tempt the agent to rush the one in front of it (**premature completion**). Keeping them out of view encourages the agent to do more **legwork** on the current task. Hiding only works across a **real context boundary** — a hand-off or a subagent dispatch, where the later steps genuinely leave the agent's context. An inline call leaves the later steps in context and clears nothing, so a split claimed inside one inline run is no split at all.

## Pruning

Keep each meaning in a **single source of truth**: one authoritative place, so changing the behaviour is a one-place edit.

The **environment** is a source of truth too — `package.json` scripts, config files, the directory layout, `--help` output — and a document that restates it is a **cache**: a copy of a lookup, earning its load only when the lookup is expensive. Cache what the agent cannot find by looking: the unwritten convention, the reason behind a choice, the gotcha no config confesses. Leave one-file, one-command lookups to the environment, where they cannot go stale.

Check every line for **relevance**: does it still bear on what the document does?

Then hunt **no-ops** sentence by sentence, not just line by line: run the no-op test on each sentence in isolation, and when one fails, delete the whole sentence rather than trim words from it. Be aggressive — most prose that fails should go, not be rewritten. The test is **model-relative, not reader-relative**: two people disagreeing about a no-op disagree about the model's default, and settle it by running the document, not by debate or assertion.

## Leading words

A **leading word** is a compact concept already living in the model's pretraining that the agent thinks with while running the skill (e.g. _lesson_, _fog of war_, _tracer bullets_). Repeated throughout the text (though not necessarily - a strong leading word might only be needed once), it accumulates a distributed definition and anchors a whole region of behaviour in the fewest tokens, by recruiting priors the model already holds.

It serves predictability twice. In the body it anchors _execution_: the agent reaches for the same behaviour every time the word appears. In the description it anchors _invocation_: when the same word lives in your prompts, docs, and code, the agent links that shared language to the skill and fires it more reliably.

Hunt for opportunities to refactor skills to use leading words. A triad spelled out at three sites (**duplication**), a description spending a sentence to gesture at one idea — each is a passage begging to **collapse** into a single token. Examples include:

- "fast, deterministic, low-overhead" -> _tight_ — one quality restated across a phase — into a single pretrained word (a _tight_ loop).
- "a loop you believe in" -> _red_ — converts a fuzzy gate into a binary observable state (the loop goes _red_ on the bug, or it doesn't).

You win twice over: fewer tokens, _and_ a sharper hook for the agent to hang its thinking on. Assume every skill is carrying restatements that leading words retire — go find them.

## Failure modes

Use these to diagnose issues the user may be having with the skill.

- **Premature completion** — ending a step before it's genuinely done, attention slipping to _being done_. Defence, in order: sharpen the completion criterion first (cheap, local); only if it is irreducibly fuzzy _and_ you observe the rush, hide the post-completion steps by splitting (the sequence cut) — and the split hides them only across a real context boundary (a hand-off or a subagent dispatch); an inline call leaves them in context and clears nothing.
- **Duplication** — the same meaning in more than one place. Costs maintenance and tokens, and inflates a meaning's prominence on the ladder past its real rank.
- **Sediment** — stale layers that settle because adding feels safe and removing feels risky. The default fate of any skill without a pruning discipline.
- **Sprawl** — a skill simply too long, even when every line is live and unique. Hurts readability and maintainability and wastes tokens. The cure is the ladder: disclose **reference** behind pointers, and split by **branch** or sequence so each path carries only what it needs.
- **No-op** — a line the model already obeys by default, so you pay load to say nothing. The test: does it change behaviour versus the default? The test is model-relative: a disagreement about a no-op is a disagreement about the default, settled by running the document, not by debate. A weak leading word (_be thorough_ when the agent is already thorough-ish) is a no-op; the fix is a stronger word (_relentless_), not a different technique.
- **Negation** — steering by prohibition backfires: _don't think of an elephant_ names the elephant and makes it more available, not less — the negation is a weak modifier and the strongly-activated concept overruns it, so the ban half-reads as an instruction to do the thing. Prompt the **positive** — state the target behaviour so the banned one is never spoken; keep a prohibition only as a hard guardrail you can't phrase positively, and even then pair it with what to do instead.

## Guardrails

- Preconditions: the document being written or edited is agent-consumed (a skill, an AGENTS.md / CLAUDE.md, a lane brief, or a doc reached by a pointer), and its invocation case — model-invoked or user-invoked — is settled before description advice is applied.
- Forbidden: deleting or adding a `disable-model-invocation` field as a prose edit — that field is the invocation contract the host honours, and changing it changes who can fire the skill; restating what the environment already shows (a cache with no unwritten convention behind it); keeping a sentence that fails the no-op test by trimming words instead of deleting the sentence.
- Stop conditions: a disagreement about whether a line is a no-op is a disagreement about the model's default — it is settled by running the document, not by debate or assertion in the edit.
- Owner-escalation: none in the writing itself; a change to a document's invocation contract follows the owning skill's or document's own ruling route.

## Outputs

- Artefacts: the written or edited agent-consumed document itself — skill, AGENTS.md / CLAUDE.md, lane brief, or pointed-to doc — with each meaning in a single source of truth and reference disclosed behind pointers where the ladder puts it.
- Homes: the document lives at its own home (the skill directory, the repo root, the brief's record home); this skill writes no artefact of its own beside the edit.
- Formats: the document's own format governs; a model-invoked description states what the skill is plus one trigger per branch, and bold terms are the GLOSSARY.md terms.
- Verification: every line re-checked for relevance, every sentence run through the no-op test, duplication and scattering hunted, and each step's completion criterion made checkable — the edit is verified against the document's own run, not its plausibility.
- Failure output: the diagnosis in the failure-mode vocabulary (premature completion, duplication, sediment, sprawl, no-op, negation) with the passage named — never an edit whose only claim is that it reads better.
