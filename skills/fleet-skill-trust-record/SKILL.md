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
compatibility: >
  Requires the estate skill-trust tool at ~/workspace/bin/skill-trust.py and the registry/outcome stores in this skill directory (registry.json, outcomes.jsonl); rated weight counts only reviewer/independent records with a cited artefact.
metadata:
  domain: research-and-evaluation
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
---

# Skill Trust — outcome evidence, maturity, and ranking (D-1068)

One job: make the estate's skill catalog carry what Zep Agent Skills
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
  gate, checksum/read-back) or the Owner's own verdict; `reviewer` = a
  separate reviewer (another agent/model, or Pax gating a worker's
  output); `self-reported` = the executing agent's own report, unchecked;
  `none` = asserted, no evidence. An agent recording its own work can
  claim at most `self-reported` for it. **Admissibility (Owner ruling,
  2026-12-20):** a `reviewer`/`independent` label counts only when the
  record cites a verifiable gate artefact (see the outcome log's
  `evidence` contract). A strong label without a citation that
  re-verifies is bookkeeping, whatever it declares.
- **Recording discipline (Owner ruling, 2026-11-22, decision walk #2 D3)** —
  rated weight comes only from admissible `reviewer`/`independent`
  records (strong label + verifiable artefact citation). Lane
  briefs no longer ask a finishing agent to record its own outcomes as the
  default path: Pax records outcomes at gate time with `reviewer`
  verification (or `independent` where a deterministic gate or the Owner's
  verdict supplies it), passing `--evidence` at the gate artefact — the
  tool stamps the artefact's sha256 into the record as its citation, and
  refuses a strong record with no artefact to cite. A lane that does record
  its own work must label it `self-reported` at recording time —
  bookkeeping only, never presented as rated evidence at audit.
  **Adopted as the standing route 2026-12-27** (Owner ruling on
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
  (Pax/Owner) editing the file after an audit proposes the change.
  Admission and promotion stay human-gated — no auto-admission (D-1068
  keeps the memo's reject of Zep's auto default).

Skills without the block are not defective; they are *unrated*, and the
outcome log carries their state until their next revision adds it.
**UNRATED is the standing word for every skill with no admissible
evidence** — block or no block, records or no records (Owner ruling,
2026-12-20). It describes the evidence, never the skill's value.

## The outcome log

One JSON object per line. Fields:

| field | contract |
|---|---|
| `ts` | ISO 8601 UTC timestamp of the use |
| `skill` | canonical id: directory name, lowercase, `_` folded to `-` |
| `outcome` | `success` \| `failure` \| `partial` \| `abandoned` |
| `verification` | `none` \| `self-reported` \| `reviewer` \| `independent` |
| `verifier` | who/what verified; **required** when verification is `reviewer` or `independent`, else null |
| `family` | task-attempt id; all retries of one attempt share it |
| `evidence` | artefact citation: for `reviewer`/`independent` records, `<absolute path>#sha256:<hex>` of the run/report artefact (D-713) — `record` stamps it from the file; anything else (bare path, prose pointer, null) makes the record bookkeeping |
| `seeded` | true only for records backfilled from existing reports; live records are false |

Counting rules (the scorer enforces them): a family's final record is
its outcome; only success/failure outcomes with `reviewer` or
`independent` verification **and an evidence citation that re-verifies
against its artefact** count as supporting families and as *trials*.
Partial, abandoned, weakly verified, and strong-labelled-but-uncited
(or stale-citation) records are kept as bookkeeping (`excluded`) and
move nothing. Admissibility is re-checked at every computation: if an
artefact is moved or edited after recording, its records stop counting
until a fresh record cites the artefact as it now stands.

## The statistics

- **Trust** = lower bound of the 95% Wilson score interval of the trial
  success rate. 1/1 → 0.2065; 2/2 → 0.3424; 48/50 → 0.8654; 0 trials → 0.
- **Search weight** = `(k·n/(n+1) + s) / (k + t)`, k = 2 (estate
  parameter: the prior is worth two trials), n = supporting families,
  s/t = trial successes/trials. Verified failures push it below the prior.
- **Ranking** = lexical score × search weight. Candidates with no strong
  evidence (unrated) keep the neutral weight 0.5 — today's outcome-blind
  order is the control and is preserved for them until evidence exists.

## Procedure

1. **Gate-time recording is the standing route (adopted 2026-12-27,
   Owner ruling on two-pass cycle 9, Proposal 1).** When a lane's
   gate passes on a real artefact — a gate report, a landing
   account, a landed commit the lane produced — the gating agent
   (Pax, or the agent who verified the gate; never the executing
   lane recording itself) records one outcome per skill the lane
   materially used, before the lane is reported done:
   `skill-trust.py record --skill <id> --outcome <o>
   --verification reviewer --family <task-id>
   --verifier <who checked what> --evidence <artefact path>
   [--friction <efficiency|friction|waste>]`.
   The tool stamps the citation into the record as
   `<absolute path>#sha256:<hex>` and refuses a strong record whose
   artefact is missing — a strong claim without an artefact is not
   weakened evidence, it is not recorded at all. Claim
   `independent` instead of `reviewer` only where a deterministic
   gate (test suite, checksum/read-back) or the Owner's own verdict
   supplies the verification. Admissibility is re-verified at every
   computation: `score` and `audit` re-hash each cited artefact, so
   a record counts only while its citation re-verifies — if an
   artefact is moved or edited after recording, its records stop
   counting until a fresh record cites the artefact as it now
   stands. Only success/failure records at `reviewer`/`independent`
   with a live citation count as trials and supporting families.
   A lane that records its own work anyway labels it
   `self-reported` at recording time: those rows stay bookkeeping,
   are never promoted after the fact, and are never presented as
   rated evidence. Retries of the same task reuse the same
   `--family`.
   **Citations point at immutable artefacts only (Owner ruling,
   2026-12-27, from the DRIFT-clear pass).** The `--evidence`
   artefact must be a write-once record: a landed account, a gate
   report, a benchmark file of record, a landed commit — something
   whose bytes will not change after the record is stamped. Never
   cite a living document that keeps receiving edits (cycle
   records, queues, closing grills, programme trackers): the next
   edit changes its hash and the citation dies, silently demoting
   the skill to UNRATED at the next computation. Where the only
   artefact of a gate is a living document, the record waits until
   the document reaches its final state for that cycle, or cites a
   frozen copy of it (a snapshot written once, under the gate's own
   work directory). This rule exists because it already failed
   once: the cycle-9 backfill cited the cycle record itself, and
   the next disposition appended to that record killed the
   citation within the hour (hatch
   `~/workspace/skill-reviews/DRIFT-CLEAR-2026-12-27.md`). The optional friction tag (Owner ruling 2026-12-06)
   is bookkeeping only: it records "succeeded wastefully" for
   Pass 2 of the two-pass review and is never read by aggregation —
   it cannot affect trials, trust, or weight.
2. **When choosing between skills**, run `muse.skill_search` as usual,
   save the candidate names in order to a JSON file
   (`[{"name": "..."}]` — or include numeric `"lexical"` scores if a
   future search exposes them), then `skill-trust.py rank --candidates
   <file>` and prefer the re-ranked order. Weights can reorder
   candidates; they never make an unlisted skill appear.
3. **Weekly**, the two-pass skill-review cycle (Pax-owned cron
   `skill-two-pass-review`, shape in `references/TWO-PASS-REVIEW.md`)
   runs `skill-trust.py audit`. Its scope is hygiene + coverage only
   (Owner ruling, 2026-12-20): it compares each declared evidence
   block against the log-computed (admissible-only) tier, lists
   log-only skills, and leads its record with the verified-evidence
   coverage numbers — below the charter floor, the empty ledger is
   the cycle's lead finding and Proposal 1, never a deferral. Act on DRIFT lines by editing the
   frontmatter (a promotion) or by recording the missing outcomes —
   never by editing the log's history.
4. **At admission of a new skill**, set its evidence block from the
   candidate record: strength from the admission evidence's verifier,
   supporting-families from the log, maturity `provisional` unless the
   computed tier already justifies more and the human gate agrees.
5. **At rename or buildout**, an evidence block may move to a new id
   only through `skill-trust.py rename` / `rename-batch` (which
   re-attributes the log in the same act) and only when the log carries
   a matching record under the new id. A fresh authoring copy carries
   no block: the skill ships unrated until evidence exists under its
   own id. Standing guard of record: hatch
   `~/workspace/custom-skills/README/migration-history.md` (Owner
   ruling, 2026-12-20).

## Non-goals

No auto-admission, no auto-promotion, no vector retrieval, no change to
`muse.skill_search` itself (the re-ranker consumes its output). The
paper never measured this ranking; the estate adopts it on mechanism
fit, with the outcome-blind order retained as the control for unrated
skills (memo §2, item 9).

## Guardrails

- Preconditions: the task that used the skill has finished, and its outcome can be tied to a citable artefact; the verifier's identity is known, since the strength label is set from it.
- Forbidden: recording a strong outcome with no artefact to cite; presenting a self-reported record as rated evidence; letting declared maturity drift from the recorded evidence without an audit.
- Stop conditions: no artefact exists to cite — a strong record is refused and the outcome is recorded weaker or not at all, never backfilled with a guess.
- Owner-escalation acts: changing maturity by hand is a human act recorded as such; the statistics never edit themselves.

## Outputs

- Artefacts: the outcome record in outcomes.jsonl, the registry entry's evidence block, and the trust statistics (verification-strength labels, maturity tier, Wilson-interval trust) derived from them.
- Homes: outcomes.jsonl and registry.json in this skill directory; the tool of record is ~/workspace/bin/skill-trust.py.
- Formats: the outcome-log schema of record, each strong record carrying an `<absolute path>#sha256:<hex>` artefact citation.
- Verification: a record whose artefact is moved or edited after recording stops counting; registry builds and checks are re-run after any recording pass.
- Failure output: the refused record and its missing citation named — never a trust number asserted without the records behind it.

