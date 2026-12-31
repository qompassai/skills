---
name: game-re-label-evidence
description: >-
  Label every reverse-engineering claim with how it is known —
  observed, measured, inferred, or unknown — and the evidence behind
  it, so RE findings entering project records, and clean-room
  contracts never carry more certainty than they earned. Use whenever
  a task states what a studied program does, writes a census or
  extraction finding, drafts a behaviour contract, or reviews another
  pass's RE claims. Trigger keywords: evidence label, observed,
  measured, inferred, unknown, how do we know, claim provenance,
  static reading, ground truth.
---

# RE Evidence Labels — every claim carries how it is known

A reverse-engineering finding is only as good as the evidence under
it. This skill is the project's labelling discipline for RE claims:
four labels, each with a defined evidence burden. It applies to
census reports, extraction records, format decoders, behaviour
contracts, and any sentence of the form "the game does X" that lands
in a record, a tracker row, a  entry, or a gate report.

## The four labels

- **observed** — read directly in the shipped code or data. The
  claim names what was read: the function, the file, the offset, the
  table. "Observed in the event-graph asset for stage 3" is a claim;
  "the game probably reads this table" is not observed.
- **measured** — produced by running the original code or data
  through an instrument: an emulator, the isolated seat, a decoder
  over the whole file population, a dynamic census. The claim records
  the instrument and the inputs. A number without its run artefact is
  not measured — provenance-first () already binds gate numbers;
  this extends the same rule to RE claims.
- **inferred** — a reasoned conclusion from observed or measured
  evidence that has not itself been directly read or run. The claim
  states what would confirm it: the function to trace, the input to
  run, the file population to check. An inference with no named
  confirmation path is a guess and does not ship.
- **unknown** — an open question, written down as one. Unknowns are
  deliverables, not embarrassments: a census that lists its unknowns
  is complete; one that papers over them is not.

## The rules

1. **Label at the claim, not the document.** A record can hold all
   four labels in one paragraph. The label sits with the sentence it
   covers.
2. **Never state runtime behaviour from static reading alone.** Code
   that *could* run a branch is observed; that it *does*, under what
   inputs, is measured or it is inferred with the run named as its
   confirmation. This is the single most common RE overclaim.
3. **Measure what must be exact.** Arithmetic, random generation,
   procedural generation, physics, timing — anything a rebuild must
   match — is not settled by reading. It is measured by running the
   original (the project's route: fathom's dynamic census, the
   isolated seat, an emulator ), or it stays inferred.
4. **A decoder claim is population-shaped.** "This format field is
   the stage index" from one file is inferred. It becomes measured
   when the decoder reads every file of that type to the last byte
   and the field behaves as claimed across the population.
5. **Labels survive copying.** When a finding moves — pass record →
    → tracker → contract — its label moves with it. A claim
   that loses its label in transit is treated as unknown until
   re-derived.
6. **Promotion is an act, not drift.** Inferred becomes measured only
   by running the named confirmation and filing the artefact. Nobody
   upgrades a label by re-reading the same evidence harder.
7. **The checker stance.** Reviewing another pass's RE work: find
   the claims whose labels outrun their cited evidence and mark them
   down. Doubt is recorded beside the claim, not in a side channel.

## Where the labels land

- **Pass records and gate reports** — claims in the findings carry
  labels inline.
- ** ingest** — the label is part of the entry's provenance;
  an unlabelled RE claim ingests as unknown.
- **Clean-room contracts** (`game-re-run-cleanroom`) — the specifier
  labels every contract clause; the porter treats inferred clauses
  as at-risk and unknowns as questions, never as licence to invent.
- **Verify reports** (`game-re-verify-tiers`) — a parity result is
  measured by construction; the compared/excluded lists state what
  the measurement does not cover, which is the unknown residue.

## Source

Adapted from the GameFrame reverse-engineering framework
(tanepiper/game-frame): its entry-point rules make every claim carry
one of these four labels with its evidence. Method re-expressed in
project words under the project's ADAPT-AS-SKILL ruling of 2026-12-16;
GameFrame's documentation and skills prose is CC0 1.0 and its code
Apache-2.0. No upstream text or code is copied here.

## Guardrails

- Preconditions: every RE claim carries one of the four labels (observed, measured, inferred, unknown) with the evidence the label's burden requires, at the claim itself.
- Forbidden: stating runtime behaviour from static reading alone as more than observed; promoting a label by re-reading the same evidence; letting a claim travel (record, bloch, tracker, contract) without its label — an unlabelled claim ingests as unknown.
- Stop conditions: a claim whose label outruns its cited evidence is marked down at review, with the doubt recorded beside the claim, not in a side channel.
- user-escalation: none; promotion from inferred to measured is an act — running the named confirmation and filing the artefact — never a judgement call.

## Outputs

- Labelled claims in the artefact under work: pass records and gate reports (labels inline), bloch entries (label in the provenance), clean-room contracts (every clause labelled), and verify reports (the measured result plus its unknown residue).
- Verification: each label meets its burden — observed names what was read, measured names the instrument and inputs and files the run artefact, inferred names its confirmation path, unknown is written down as an open question. Failure output: the marked-down claim with its corrected label and the doubt recorded beside it.
