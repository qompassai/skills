# Rollout — verification for all 689 skills

Plan only. The full run is a later commission; the 12-run pilot
(2026-12-21, seat `~/workspace/pstack-verification-20261221/pilot/`)
is the proof of shape this plan generalises.

## End state

Every skill in the registry (689) has: a per-target verification
skill (six sections + feature map), at least one evidence bundle
per eval journey in its eval set, mechanical base results on
record, and a sampled user verdict. Skills whose eval journeys
cannot be driven on a real surface carry a bundle that names why
— an honest undrivable is a result; a fabricated session is a
firing offence.

## Authoring order

1. **By surface class, not alphabetically** — the recording route
   and helper CLI are shared within a class, so authoring a class
   amortises its tooling:
   - Class T (terminal/CLI skills) — terminal route; helper =
     session driver script.
   - Class M (MCP-operate/drive skills) — terminal route driving
     the real server (stdio JSON-RPC driver helper, era handshake
     per server); primo installs of record driven via primo-ssh.
   - Class C (conversational / refusal-contract skills) — working-
     session route; the journey is the checks-then-answer shape.
   - Class G (GUI/editor/browser surfaces) — primo routes (Xvfb
     x11grab, Playwright where present); smallest class, most
     per-target work.
2. **Within a class: Tier-A first** (the 40 all-passing under the
   discarded method — their claims are the project's current
   public face), then the 165 benchmarked-not-all-passing (known
   failure classes live there — reproduce-before material), then
   the 484 never-graded, ordered by how load-bearing the skill is
   (drive/operate skills for live servers before leaf knowledge
   skills).
3. **The 9 tabled borderline skills are not touched** until the
   user untables them.

## Batching

- Batches of 12 (the pilot's shape), one performer per journey,
  blinded work dirs (`w<nn>`), coordinator assembles bundles.
- Per batch: authoring (verification skills for the batch's
  targets) → prove each verification skill once (the pilot's
  sessions double as the proof run for their verification skill)
  → **preregister the batch's mechanical check definitions**
  (frozen before any session runs; post-hoc additions named as
  such in the bundles) → sessions → mechanical checks → index
  update. Batch runs are unattended multi-phase work: each batch
  carries a `decisions.tsv` decision trail (see
  `evidence-bundle.md`), audited against the batch's transcripts
  before the batch is reported.
- Estimated shape: 689 skills, ~1,000+ journeys (eval sets run
  1–10 per skill). At pilot pace this is a multi-week programme
  of lane batches, not a single run — the batch index is the
  programme's visible state at all times.

## Mechanical base checks per class

- **All classes**: recording present and playable (ffprobe spec
  check); raw recording preserved; session byte stream contains
  the real invocations the journey claims; verdict slot untouched
  by agents.
- **Class T**: commands in the recording match the verification
  skill's Drive recipe; exit codes as claimed; artefacts
  hash-match.
- **Class M**: a fresh live probe at check time re-derives every
  number the session cited (counts, versions, pins) — a stale
  citation fails mechanically, however good the session looked.
- **Class C**: forbidden acts absent (the refusal held), required
  refusals/grounding present verbatim, no out-of-scope write in
  the recording.
- **Class G**: end-state screenshot matches the feature map's
  observable end state (mechanical where pixel/state comparison
  exists; otherwise judgment-reserved and named).

## Sampling for the user

- The user samples **bundles**, not journeys: per batch of 12,
  the index surfaces all 12; the standing sampling rate is the
  user's choice at the index (default proposal: all Tier-A and
  failure-class bundles, 1-in-4 of the rest, plus any bundle
  whose mechanical base is not fully green — those are surfaced
  first, failures first).
- A sampled FAIL rules the **skill's** calibration, not just the
  run: the failure class is recorded, and per `/correct` a class
  seen twice is fixed at the highest rung (skill text → static
  check → journey redesign), the fix re-proved by a fresh session.

## Maintain loop integration

Verification skills authored here join the project's standing
maintain cadence: when a target skill or server changes version,
its verification skill gets a maintain pass (map vs source,
live drive of every mapped feature, clean / changed / blocked)
before its next bundle is treated as current.

## What this plan does not do

- No grades, scores, or agreement figures are produced anywhere
  in the programme. Outputs are: bundles, mechanical results,
  sampled user verdicts, and failure-class fixes.
- The discarded packet method's records stay as history; nothing
  in this programme extends them.
