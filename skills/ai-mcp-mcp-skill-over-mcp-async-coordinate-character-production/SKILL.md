---
name: ai-mcp-mcp-skill-over-mcp-async-coordinate-character-production
description: >-
  Coordinate a character production in meister as a four-branch graph (head, body, hair, garments) with fitting review: parallel proposals, a single writer slot claimed on submission, matched comparison evidence required, approval only through review, paired-view fit comparisons with weakest-crop and held-out marks, and a fit review that cannot approve while any Fail or NotRun stands. Use when a game character is produced across specialists or a fit must be reviewed to a standard. Trigger keywords: meister_production_create, meister_production_branch_submit, meister_production_review, meister_production_compare, meister_production_fit_review.
---

# Coordinate a character production (meister)

Registered skill **SK-0725** (SFW mirror, own text). The graph of record
is meister's `src/production.rs` (group 3 / systems profile; catalog
45 → 51 with this landing), an independent implementation in meister's
own idiom extending its shotplan patterns. Records persist at
`productions/<production_id>.json` under the store root.

## The production graph

Tools: `meister_production_create`, `meister_production_branch_submit`,
`meister_production_review`, `meister_production_resume`.

- Four branches — `head`, `body`, `hair`, `garments` — start
  `NotStarted`, no writer.
- Submission requires an `artefact_ref` **and** the matched
  `comparison_ref` as evidence (`comparison_required` otherwise), and
  submitting claims the single writer slot. A concurrent write is
  refused `single_writer`, naming the active writer; the refused call
  writes nothing.
- `meister_production_review` is the only route to `Approved`. Either
  decision releases the writer slot; a Reject returns the branch to
  `NotStarted`. The production is Approved when all four branches are.
- `meister_production_resume` returns the saved record exactly as it
  stands on disk.

## The fitting review instruments

Tools: `meister_production_compare`, `meister_production_fit_review`.

- A comparison records a branch's `fit_preview_ref` against its
  `review_sheet_ref`, a result (`Pass` | `Fail` | `NotRun`), an optional
  `weakest_crop` flag naming the weakest crop, and a `held_out` mark for
  a view the fitting was not tuned against. Bounded at 64 comparisons
  per production.
- A fit review runs rounds over a 6-item checklist with an evidence
  reference. The fit is `Approved` only when **all** hold: rounds ≥ 3;
  the latest checklist is all `Pass`; no recorded comparison is `Fail`
  or `NotRun`; every branch carries a comparison; a held-out view has
  passed. Every blocking item is named in the answer — checklist items
  by index, comparisons by index and branch, missing branches, the
  held-out check, the round count. A `NotRun` blocks exactly as a `Fail`
  does: unexamined is not passed.

## Procedure

1. Create the production; specialists propose in parallel.
2. Submit each branch with artefact + matched comparison; respect the
   writer slot — a `single_writer` refusal means wait, not retry.
3. Review each branch; only review approves.
4. Record comparisons as fit work proceeds, flagging the weakest crop
   and marking held-out views honestly.
5. Run fit reviews from round 1; expect blockers to be named. Close the
   fit only at a round ≥3 with the full condition set green.

## Limits, stated plainly

Comparisons carry references and results only — these tools perform no
image measurement, and any visual verdict remains the user's eye. The
agent card and the deployed binary are regenerated/deployed by their own
acts, not by this workflow.
