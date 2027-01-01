---
name: writing-owner-voice-draft
description: >-
  Draft or substantially revise written prose that will be read as
  the user's: cover letters, manuscripts, peer reviews, grant and
  report prose, public posts, and project documentation in his name,
  checked against his measured stylometric fingerprint. "Voice" here
  is writing style on the page — word choice, cadence, register —
  and no audio is recorded, spoken, or synthesized.
metadata:
  domain: writing
  content_label: sensitive-data
compatibility: Requires python3 (standard library only) for scripts/check_voice.py and scripts/stylometry.py, and the skill's own references/ corpus files (voice-profile.md, corpus-manifest.md, fingerprint.json) present beside SKILL.md.
---

# The user's Writing Voice

> Formerly `local-matt-voice` — renamed 2026-12-10 by user ruling, so historical citations of the old name resolve to this skill.

## When this applies

- Draft or substantially revise text that will be read as the user's. Cover letters, manuscripts, peer reviews, grant and report prose, public posts, and project documentation in his name.

- Do not use this for code, commit messages, or internal notes.

## Load the profile first

- Read `references/voice-profile.md` in full before drafting. Study the measured fingerprint table, the per-genre section for the genre at hand, and the negative checklist.

- Skim two or three exemplar passages in that genre until the cadence is in ear.

## Pick the register by genre

- Treat letter, commentary, scholarly article, and project prose as near-mirror images. First person, question rate, and assertion density all flip between them, so follow the profile's per-genre sections and do not blend registers.

- Peer review is not profiled yet. No verified user-authored review is in the corpus, so say so and draft conservatively from the scholarly register.

## Draft structurally first

- Follow his argument shape. Open with the news or TLDR, then the frame (a distinction or a question), then the evidence, then the obligation.

- Keep the sentence rhythm bimodal, with long evidence sentences and short verdict sentences. If every sentence is the same length, the draft is already wrong.

## Check deterministically

- Run `python3 scripts/check_voice.py <draft-file>` on any draft of 200 words or more. Read the verdict and the top contributing features. The feature list is the revision brief.

- Fix the top features that are genuinely off, such as em-dash stacking, missing short sentences, filler transitions, or register bleed, then re-run.

- Deliver the draft with the final delta and verdict. CLOSE is necessary, not sufficient. The user's ear is the final gate, and a draft he has to re-voice has failed even at a good score.

## Hard rules

- Never pad the corpus with agent-written or co-authored text passed off as sole-authored. New corpus pieces enter through the manifest with authorship basis stated, and the fingerprint is rebuilt.

- Quote the user only from corpus pieces, verbatim, short, and attributed to the source piece.

- Treat the checker as a measuring instrument, not a target to game. Do not sprinkle semicolons or truncate sentences mechanically to move the delta. Revise the writing and let the score follow.

- Keep register discipline. Scholarly puts numbers first, uses "we" sparingly, and never uses "I". Project prose uses "we" throughout, with TLDR lines and values stated as decisions.

## Files

- Read the profile in `references/voice-profile.md` for the fingerprint, the reading, per-genre guidance, the negative checklist, and validation.

- Read `references/corpus-manifest.md` for every corpus piece with its source, authorship basis, tier, and status. Quarantine and gaps are listed there.

- Treat `references/fingerprint.json` as the numeric reference (feature means and standard deviations, calibrated verdict bands) consumed by the checker.

- Treat `references/stylometry-raw.json` as the raw measurement output.

- Run the measuring tool at `scripts/stylometry.py` (stdlib only) and the draft scorer at `scripts/check_voice.py` (deterministic, no LLM).

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When no profiled genre fits the piece, draft conservatively from the scholarly register and log the gap in the corpus manifest so the profile can grow.

- When the user's ear disagrees with a passing score, keep his reading and treat the miss as a profile or checker gap to record, not as a draft to defend.

## Intake addendum 2026-12-24 — Pre-delivery tell scan

Checklist technique adapted clean-room from blader/humanizer (MIT; pattern families from Wikipedia's "Signs of AI writing"), link intake 2026-12-24. The voice-calibration half of that source is already covered by this skill and eigenstyle and is not landed. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Pre-delivery tell scan for user-facing prose. Read once through and mark, strongest first: claims dressed up as pivotal or historic without a fact added; praise or importance asserted instead of shown; attributions to unnamed experts/consensus; trailing -ing phrases that rproject the sentence as analysis; stock AI vocabulary and synonym cycling; not-X-but-Y contrasts that add weight but no information; forced triads; dashes, bold labels and title-case headers applied by rule rather than by meaning; chatbot greetings/closers left in standalone text. A weak tell alone is not an edit — it needs company in the same passage. Two hard constraints on any rewrite: (1) no fabrication — never add a fact, name, date, number or citation the source did not contain; (2) after rewriting, diff the facts against the source — every claim, name, number, date and quote must survive unchanged. Traits that are simply the writer's habits (including dash use at the writer's own rate) are preserved, not normalised away.

## Guardrails

- Preconditions: references/voice-profile.md is read in full — fingerprint table, the per-genre section for the genre at hand, and the negative checklist — and two or three exemplar passages in that genre are skimmed before any drafting.
- Forbidden: padding the corpus with agent-written or co-authored text passed off as sole-authored; quoting the user from anything but corpus pieces, verbatim, short, and attributed; gaming the checker (sprinkling semicolons or truncating sentences mechanically to move the delta); blending registers across genres.
- Stop conditions: the genre at hand is not profiled (peer review today) — say so and draft conservatively from the scholarly register instead of inventing a profile; the user's ear disagrees with a passing score — his reading stands and the miss is recorded as a profile or checker gap.
- user-escalation: the user's ear is the final gate — CLOSE from the checker is necessary, not sufficient, and a draft he has to re-voice has failed even at a good score.

## Outputs

- Artefacts: the draft or revised prose itself, delivered with the checker's final delta and verdict for any draft of 200 words or more.
- Homes: the draft lands where the task names (the letter, manuscript, review, or doc being written); the corpus and fingerprint stay in this skill's references/ and change only through the manifest.
- Formats: the genre's own register governs form — letter, commentary, scholarly article, and project prose are near-mirror images and are never blended; quotes from the user are verbatim, short, and attributed to the source piece.
- Verification: scripts/check_voice.py is run on the draft, the top contributing features are read as the revision brief, genuinely-off features are fixed in the writing, and the checker is re-run — the delivered delta and verdict come from that final run.
- Failure output: the draft with its delta and the gap named (unprofiled genre, checker/user-ear disagreement recorded as a profile gap) — never a score presented as the user's approval.
