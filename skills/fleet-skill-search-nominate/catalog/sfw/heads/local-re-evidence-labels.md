---
name: game-re-label-evidence
description: >-
  Label every reverse-engineering claim with how it is known —
  observed, measured, inferred, or unknown — and the evidence behind
  it, so RE findings entering project records, bloch, and clean-room
  contracts never carry more certainty than they earned. Use whenever
  a lane states what a studied program does, writes a census or
  extraction finding, drafts a behaviour contract, or reviews another
  lane's RE claims. Trigger keywords: evidence label, observed,
  measured, inferred, unknown, how do we know, claim provenance,
  static reading, ground truth.
metadata:
  content_label: sfw
  category: re-extraction
---


# RE Evidence Labels — every claim carries how it is known

A reverse-engineering finding is only as good as the evidence under
it. This skill is the project's labelling discipline for RE claims:
four labels, each with a defined evidence burden. It applies to
census reports, extraction records, format decoders, behaviour
contracts, and any sentence of the form "the game does X" that lands
in a record, a tracker row, a bloch entry, or a gate report.

## The four labels

- **observed** — read directly in the shipped code or data. The
  claim names what was read: the function, the file, the offset, the
  table. "Observed in the event-graph asset for stage 3" is a claim;
  "the game probably reads this table" is not observed.
- **measured** — produced by running the original code or data
  through an instrument: an emulator, the isolated seat, a decoder
  over the whole file population, a dynamic census. The claim records
  the instrument and the inputs. A number without its run artefact is
  not measured — provenance-first (D-713) already binds gate numbers;
  this extends the same rule to RE claims.
- **inferred** — a reasoned conclusion from observed or measured
  evidence that has not itself been directly read or run. The claim
  states what would confirm it: the function to trace, the input to
  run, the file population to check. An inference with no named
  confirmation path is a guess and does not ship.
- **unknown** — an open question, written down as one. Unknowns are
  deliverables, not embarrassments: a census that lists its unknowns
  is complete; one that papers over them is not.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-label-evidence/SKILL.md (~1235 est. tokens)
