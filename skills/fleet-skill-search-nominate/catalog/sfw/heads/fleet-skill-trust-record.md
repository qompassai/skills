---
name: fleet-skill-trust-record
description: >-
  Record and use skill outcome evidence: verification-strength labels,
  maturity tiers with Wilson-interval trust, and outcome-ranked skill
  retrieval (D-1068, from the Zep Agent Skills adaptation pass). Use when
  finishing a task that used a skill (record the outcome), when choosing
  between candidate skills (re-rank by verified outcomes), when a learned
  skill is admitted or promoted (set its evidence block), or when auditing
  whether frontmatter maturity still matches the recorded evidence.
license: Apache-2.0
metadata:
  content_label: sfw
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
---


# Skill Trust — outcome evidence, maturity, and ranking (D-1068)

One job: make the project's skill catalog carry what Zep Agent Skills
(arXiv:2611.01386v1, §5.4) carries and ours did not — a recorded,
verification-labelled outcome history per skill, a trust number that
stays honest at small n, and retrieval ranking that uses those outcomes
instead of keyword relevance alone. Tool: `~/workspace/bin/skill-trust.py`
(stdlib Python 3.12+). Canonical outcome log: `outcomes.jsonl` beside
this file. Design record: `~/workspace/zep-deltas-20261107/REPORT.md`.

## The schema (for new skills, and existing skills at next revision)

Add one block under the existing `metadata:` mapping in SKILL.md
frontmatter. No other frontmatter change.

```yaml
metadata:
  evidence:
    strength: independent        # none | self-reported | reviewer | independent
    supporting-families: 1       # count of strongly verified attempt families
    maturity: provisional        # provisional | corroborated | established
```

Field contracts:

- **strength** — the verification strength of the evidence the skill's
  admission rests on, set from the *verifier's identity*, never from a
  claim: `independent` = a deterministic gate (test suite, clippy/lint
  gate, checksum/read-back) or the user's own verdict; `reviewer` = a
  separate reviewer (another agent/model, or Pax gating a worker's
  output); `self-reported` = the executing agent's own report, unchecked;
  `none` = asserted, no evidence. An agent recording its own work can
  claim at most `self-reported` for it. **Admissibility (user ruling,
  2026-12-20):** a `reviewer`/`independent` label counts only when the
  record cites a verifiable gate artefact (see the outcome log's
  `evidence` contract). A strong label without a citation that
  re-verifies is bookkeeping, whatever it declares.
- **Recording discipline (user ruling, 2026-11-22, decision walk #2 D3)** —
  rated weight comes only from admissible `reviewer`/`independent`
  records (strong label + verifiable artefact citation). Lane
  briefs no longer ask a finishing agent to record its own outcomes as the
  default path: Pax records outcomes at gate time with `reviewer`
  verification (or `independent` where a deterministic gate or the user's
  verdict supplies it), passing `--evidence` at the gate artefact — the
  tool stamps the artefact's sha256 into the record as its citation, and
  refuses a strong record with no artefact to cite. A lane that does record
  its own work must label it `self-reported` at recording time —
  bookkeeping only, never presented as rated evidence at audit.
  **Adopted as the standing route 2026-12-27** (user ruling on
  two-pass cycle 9, Proposal 1): gate-time recording per Procedure
  step 1 is how admissible records are produced in the normal course
  of work; the first backfill under the route is recorded in hatch
  `~/workspace/skill-reviews/ADOPTION-2026-12-27.md`.
- **supporting-families** — how many distinct task attempts (families)
  with strongly verified, admissible decisive outcomes support this
  skill. Retries of one task are one family.
- **maturity** — the tier as of the last human promotion: `provisional`
  (1 family), `corroborated` (≥2 families), `established` (Wilson trust
  ≥ 0.60). This field is *declared state*: it changes only by a human
  (Pax/user) editing the file after an audit proposes the change.
  Admission and promotion stay human-gated — no auto-admission (D-1068
  keeps the memo's reject of Zep's auto default).

Skills without the block are not defective; they are *unrated*, and the
outcome log carries their state until their next revision adds it.
**UNRATED is the standing word for every skill with no admissible
evidence** — block or no block, records or no records (user ruling,
2026-12-20). It describes the evidence, never the skill's value.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-skill-trust-record/SKILL.md (~2954 est. tokens)
