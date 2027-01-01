---
name: learn-srs-manage-cards
license: MIT
description: >
  Operate the user's Anki collection through AnkiConnect — the project's spaced-repetition practice for keeping studied material recallable over the long term. Cards carry definitions, terms, and facts the user has studied; Anki's scheduler brings each card back for review at expanding intervals, timed to when recall of it is fading, and the grade recorded at each review sets the next interval — days, then weeks, then months — so material prepared for a test or a course is still recallable long after it was first learned. Create and edit notes and flashcards, list, search, update, or delete decks and notes, and work through the cards scheduled as due, recording a grade for each card reviewed. The artefact changed is the Anki database — decks, notes, and card scheduling state. Not tutoring or teaching a topic, not course study notes, and not any other app's saved lists: use when the ask names Anki, decks, notes, or due cards, or asks for this spaced-review practice itself.
metadata:
  domain: anki
  content_label: privileged-ops
compatibility: Requires Anki desktop running with the AnkiConnect add-on (API version 6) at http://localhost:8765, and the Anki Markdown add-on's note types for markdown cards (stock Anki Basic types are the named fallback); scripts/anki.sh is the only route to the collection.
---

# Anki Cards — Author, Manage, Review (project)

Adapted for the project from terkelg's `anki` skill
(github.com/terkelg/anki-markdown @ f7bb34f16d6f7ee7c23f965c892fb1444df6cb1d,
MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md)
for what was kept and the project changes (pruned description, both
prerequisites named with a stock-Anki fallback, numeric ID validation
in the script, project path resolution, dialect moved to references).

## Method boundary

Cards bank what problem-first work produced; they do not replace it.
This skill is the retention layer after the struggle — it authors,
manages, and rates cards. It does not teach, generate problem sets,
or substitute for working the material.

The practice this machinery serves is spaced repetition. Material
a learner has studied — a definition, a term, a fact — fades from
recall on a curve measured in days; a review that lands just as the
material is fading, and is graded honestly, resets it on a longer
interval. Worked steadily, the due queue is that timing made
visible: each due card is one Anki's scheduler has brought back
because its interval has run out, and the grade from its review
(Again, Hard, Good, Easy) is what stretches the next interval —
days at first, then weeks, then months. That is how a collection
built from studied material stays recallable across a course or a
test season instead of evaporating between study sessions.
Authoring feeds the same loop: one atomic fact per card (a term
and its definition is the canonical shape) is what makes each
review a clean recall test and each grade meaningful.

The bundled script is the only driver:

```bash
ANKI="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd)/scripts/anki.sh"
# Project path resolution: resolve the script relative to this skill's
# own directory on disk (the directory containing this SKILL.md).
# There is no $SKILL_PATH variable in the project harness.
ANKI="<this skill's directory>/scripts/anki.sh"
```

## Preflight — both prerequisites, and the fallback

Before any action, establish all of the following and report what is
missing rather than failing silently mid-run:

1. **Anki desktop is running, with the AnkiConnect add-on installed
   and enabled.** Every action talks to AnkiConnect's local HTTP API
   (API version 6) at `http://localhost:8765`. If Anki is not running,
   every action fails at the request.
2. **The Anki Markdown add-on is installed** — it provides the
   `Anki Markdown` (Front/Back) and `Anki Markdown Cloze`
   (Text/Extra) note types this skill prefers. This is a second,
   separate add-on from AnkiConnect.
3. `curl` and `jq` are on PATH (the script checks and refuses without
   them).

**Stock fallback:** if the Anki Markdown add-on's note types are
absent (check with `models`), do not fail and do not silently switch:
use Anki's built-in `Basic` type for question-answer cards and the
built-in `Cloze` type for fill-in cards, write fields as plain
markdown without the add-on dialect extensions, and **state in the
run report that the stock fallback was used** and which types were
substituted.

## CRITICAL: User Approval Required

**NEVER add, update, delete, or rate cards without explicit user
approval.** This gate is non-negotiable.

Before adding any cards:

1. Display all proposed cards in full (front + back, or the full
   cloze text).
2. Ask the user to confirm: "Ready to add these cards?"
3. Only proceed after an explicit "yes" / approval.

Separate confirmations for the other mutating actions:

- `delete`: ask explicit confirmation before deleting notes, naming
  the notes.
- `update`: confirm the exact fields and note IDs before updating.
- `rate`: show the card and the suggested rating, then wait for user
  confirmation before submitting.

Read-only actions (`sync` aside — it triggers AnkiWeb sync on the
user's own account, so treat it as an action the user asked for, not
a background step) need no gate: `decks`, `models`, `fields`, `find`,
`info`, `due`, `review`, `tags`.

## Authoring guidelines

- Test exactly one fact or idea per card; make questions atomic,
  simple, short, clear, and unambiguous, each with one unique,
  specific answer.
- Avoid long lists or multiple items in one card.
- Add context or hints so the future reader understands the card;
  personalize with examples or mnemonics if helpful; connect cards
  to the user's goals and projects to avoid "orphan" facts.
- Create multiple variants of important questions from different
  angles, as multiple simple cards.
- Choose the type by shape: `Anki Markdown` (Front/Back) for a
  question-answer pair with a specific question; `Anki Markdown
  Cloze` (Text/Extra) where hiding parts of a statement is more
  natural than writing a question. Under the stock fallback these
  become `Basic` and `Cloze`.
- Use markdown for both fields; always use syntax highlighting for
  code. The rendering dialect (cloze extensions, `{lang}` inline
  code, math delimiters, callouts, front/back formatting) is
  reference, not decision material — it lives in
  [references/addon-dialect.md](references/addon-dialect.md).

## Operations

Run via `$ANKI <action> [args...]`. The full action → AnkiConnect
verb map is in
[references/ankiconnect-actions.md](references/ankiconnect-actions.md).

| Action | Description |
|---|---|
| `sync` | Trigger AnkiWeb sync |
| `decks [--stats]` | List decks, optionally with total/due counts |
| `models` | List note types |
| `fields <model>` | Fields for a note type |
| `find <query>` | Search notes (Anki query syntax) |
| `info <id> [id...]` | Note details |
| `add <deck> <model> <json-fields> [--tags "t1 t2"]` | Add one note (approval-gated) |
| `add-bulk <deck> <model> <json-array> [--tags "t1 t2"]` | Add many notes (approval-gated) |
| `update <id> <json-fields>` | Update note fields (approval-gated) |
| `delete <id> [id...]` | Delete notes (approval-gated) |
| `due [deck] [--limit N]` | Get due cards |
| `review <card-id>` | Show one card for review |
| `rate <card-id> <1-4>` | Rate a card: 1 Again, 2 Hard, 3 Good, 4 Easy (approval-gated) |
| `tags [--pattern str]` | List tags |

Typical authoring workflow: `sync` → `decks` → `models` (verify the
chosen note type exists; fall back per Preflight if not) → `fields`
→ `find` (check for duplicates) → show proposed cards in full → on
explicit approval, `add` / `add-bulk` → `sync`.

## Completion

A run is done when: preflight established both prerequisites (or the
stock fallback was used and stated in the run report); every mutating
action was shown in full and explicitly approved before it ran; and
the run report names the deck, the note type actually used, how many
notes were added / updated / deleted / rated, and any fallback or
failure encountered.

## Guardrails

- Preconditions: both prerequisites are checked first — Anki desktop running with AnkiConnect enabled, and the note types the card needs present (or the stock-Anki fallback named); the user approves card changes as the skill's own CRITICAL section requires.
- Forbidden: writing to the collection through any route other than scripts/anki.sh; inventing card content the studied material does not support; deleting decks or notes outside the operation the user asked for.
- Stop conditions: AnkiConnect does not answer at http://localhost:8765 — stop and name the missing prerequisite; no partial write is reported as done.
- user-escalation: bulk edits and deletions of existing notes are the user's explicit acts, confirmed before they run.

## Outputs

- Artefacts: the notes and cards created or edited in the user's Anki collection, the deck and note listings or search results asked for, and the review session's recorded grades — each grade setting the card's next interval under Anki's scheduler.
- Homes: the user's Anki database, reached only through AnkiConnect via scripts/anki.sh; this skill keeps no copy of the collection.
- Formats: the Anki Markdown note types (Front/Back, Cloze) where installed, else the stock Basic types under the named fallback; note and card IDs are the numeric IDs AnkiConnect returns.
- Verification: writes are read back through AnkiConnect (the note or deck as stored) before they are reported; a review is complete only when every due card worked was graded.
- Failure output: the named missing prerequisite or failed action — never a card reported created that Anki does not hold.
