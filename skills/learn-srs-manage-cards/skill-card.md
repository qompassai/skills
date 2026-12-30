# Skill Card: learn-srs-manage-cards

## Description: Manage Anki flashcards through AnkiConnect. Use when the user wants to (1) author cards from material they have already worked through, (2) manage decks and notes — list, search, update, or delete them, or (3) run a review-and-rate pass over due cards. Do not use for a general request to learn, understand, or be taught a topic that does not ask for cards.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Author atomic Anki flashcards from material the user has already worked through, manage decks and notes (list, search, update, delete), and run review-and-rate passes over due cards — all through the bundled `scripts/anki.sh` wrapper over the local AnkiConnect API (version 6), under a non-negotiable approval gate: no add, update, delete, or rate without explicit user approval, with proposed cards shown in full first. Cards bank what problem-first work produced; they do not replace it.

## Requirements / Dependencies:

- Anki desktop running, with the AnkiConnect add-on installed and enabled (local HTTP API at `http://localhost:8765`)
- The Anki Markdown add-on, for its `Anki Markdown` / `Anki Markdown Cloze` note types — or the stock fallback: built-in `Basic`/`Cloze` types with plain markdown, stated in the run report when used
- `curl` and `jq` on PATH
- No external services or credentials in the core loop; the `sync` action optionally triggers the user's own AnkiWeb sync

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Cards are added, updated, deleted, or rated without the user ever seeing them, so poor-quality or unwanted cards land in the user's collection

**Mitigation:** SKILL.md carries the approval gate in substance from upstream: proposed cards are displayed in full and every mutating action (add, update, delete, rate) requires an explicit user yes, with separate confirmations per action class

**Risk:** A malformed or crafted card/note ID corrupts the JSON request body sent to AnkiConnect (upstream interpolated IDs into the JSON string in `review`/`rate`)

**Mitigation:** The project script validates every card/note ID (and the `due` limit) as numeric via `require_id` and builds those requests with `jq --argjson`, matching the rest of the script

**Risk:** Card operations are redirected off the user's own machine by pointing the endpoint elsewhere

**Mitigation:** `ANKI_URL` is documented in the script as localhost-by-design; overriding it is named as a deliberate act by whoever sets the environment, never a default

**Risk:** The skill silently fails or silently degrades on a stock Anki install that lacks the Anki Markdown add-on's note types

**Mitigation:** Preflight names both prerequisites (AnkiConnect and the Anki Markdown add-on); where the add-on's types are absent, the stock fallback (built-in Basic/Cloze, plain markdown) is used and stated in the run report

**Risk:** The skill over-triggers on general learning requests and displaces problem-first work with card-making

**Mitigation:** The description is pruned to three distinct branches, explicitly excludes a learning request that does not ask for cards, and SKILL.md states the method boundary in one line

## Reference(s):

- [references/ankiconnect-actions.md](references/ankiconnect-actions.md)
- [references/addon-dialect.md](references/addon-dialect.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'Preflight — both prerequisites, and the fallback' (both prerequisites, stock fallback stated in the run report)
- skill:§Preflight — both prerequisites, and the fallback
- skill:§CRITICAL: User Approval Required
- skill:§Method boundary
- skill:§Authoring guidelines
- skill:§Operations
- skill:§Completion
- file:references/ankiconnect-actions.md
- file:references/addon-dialect.md
- file:references/upstream-provenance.md

## Skill Output:

**Output Type(s):** Anki notes added, updated, or deleted through AnkiConnect; due-card review sessions with confirmed ratings; run reports naming deck, note type used, counts, and any stock-fallback use

**Output Format:** Cards proposed in full (front + back, or full cloze text) for approval before any mutation; after the run, a report naming the deck, the note type actually used, how many notes were added / updated / deleted / rated, and any fallback or failure encountered

## Evaluation Summary:

Benchmark verdict: UNBENCHMARKED (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | no graded eval run |
| Correctness | N/A | N/A | no graded eval run |
| Discoverability | N/A | N/A | no graded eval run |
| Effectiveness | N/A | N/A | no graded eval run |
| Efficiency | N/A | N/A | no graded eval run |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | See BENCHMARK.md and the build record | `evals/evals.json` |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | See BENCHMARK.md and the build record | `evals/evals.json` |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records |

## Skill Version: sha256:2f85ad92820d (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
