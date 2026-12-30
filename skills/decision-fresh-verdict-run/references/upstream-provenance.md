# Upstream provenance — decision-fresh-verdict-run

- **Source:** `clean-room`, github.com/backnotprop/bro,
  path `skills/clean-room/`, repo HEAD
  `08f40b4ba959d11ce7dcddd13aa2a6ab720be3a5`.
- **Licence:** **NONE.** The bro repo root carries no LICENSE
  file and independent listings record "No license detected".
  (The same author's separate pstack repo is MIT; that licence
  does not travel to this repo.) Absence is recorded as absence:
  no licence is claimed for the upstream, and none is carried in
  this bundle.
- **How the source was read:** plain-text web fetch only — the
  agskills.dev read-only preview of the upstream `SKILL.md`,
  read in full by the reviewing lane and re-read in full by the
  building lane on 2026-12-19. Nothing was executed, installed,
  or cloned for this build, and **no upstream text is copied
  verbatim into this bundle**: because verbatim adoption is not
  licensed, this skill is a fresh project authorship written from
  the reviewed method. The upstream's second file,
  `agents/openai.yaml`, was not individually read (see the
  residual line in the review of record); it is vendor display
  metadata with no project function and is not carried.
- **Review of record:** hatch
  `~/workspace/skill-batch5-20261219/REVIEW-clean-room.md`
  (verdict ADAPT, with three named amendments — all implemented
  here, items 1–3 below).

## What was kept (the method, in substance)

- Isolation as the integrity mechanism: a fresh session with no
  fork, continuation, or handoff, and no prior verdict included
  on a rerun.
- One decision per run, with "should we" separated from
  "how should we".
- Evidence-only brief inputs: verified facts, fixed constraints,
  open questions, direct evidence; opinions, prior conclusions,
  and leading language stripped; all live options presented
  fairly, including "no action".
- The brief bias-filter test: could a reader guess the hoped-for
  answer? If yes, rewrite.
- Mandatory adversarial self-check: challenge premises, consider
  other choices, search for evidence against the forming
  conclusion.
- The falsifiability fields as required output: one verdict, its
  reasons, the strongest opposing case, why that case loses, and
  what would change the verdict.
- The verdict returned unchanged, even when it contradicts the
  coordinator or the asker, with the single loop-back: correct
  the brief and rerun fresh when an unsupported assumption drove
  the answer.
- User-invocation posture (`disable-model-invocation: true` in
  the upstream frontmatter as listed by independent previews).

## What the adaptation changed, and why

1. **INSUFFICIENT-EVIDENCE verdict added (review amendment 1).**
   Upstream instructs "do not accept 'it depends'", which forbids
   the answer project fail-closed discipline sometimes requires.
   The project version names INSUFFICIENT-EVIDENCE as a first-class
   verdict — with the missing evidence and what obtaining it
   would require stated — and bars forcing a call past the
   evidence.
2. **Mandatory residual line added (review amendment 2).** Every
   returned verdict names what was NOT examined and what the
   verdict does not cover (brief exclusions, unchecked sources,
   unweighed options). Upstream returned the verdict
   complete-looking, with no reconciliation of what was omitted.
3. **Non-colliding name (review headline fight).** "Clean-room"
   is project law vocabulary — the D-456/D-457 parity-gated build
   discipline with its closure census and removal consequences.
   This skill is named for what the method does
   (`decision-fresh-verdict-run`) and its body states explicitly
   that it is not, and cannot discharge, that build discipline.
4. **Rule-13 relationship stated.** Upstream excludes even a
   prior verdict from a rerun's inputs, with nothing said about
   the record. The project version keeps that exclusion for the
   fresh session's inputs and adds the record rule: prior
   verdicts are carried as history in the record — struck
   through, dated, pointing at the correcting verdict — never
   hidden or deleted.
5. **Bias filter strengthened from self-test to gate with a
   failure exit.** Upstream's filter is a self-administered check
   by the brief's author. The project version keeps the test in
   substance, makes passing it a dispatch precondition, and adds
   the honest exit: a brief that cannot be neutralised is
   reported as such instead of being dispatched in disguise.
6. **Completion criteria added.** Upstream is a five-step
   protocol with no done-state. The project version adds a
   checklist (single framed decision, bias filter passed, fresh
   session, complete verdict shape or INSUFFICIENT-EVIDENCE,
   residual line present, unsteered relay, record preserved) so
   a run's completeness is checkable.
