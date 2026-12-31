---
name: game-re-run-pipeline
description: >-
  Take a studied game from intake to a landed clean-room rebuild:
  intake, census, extraction, measurement, behaviour specification,
  source-blind build, tiered verification, and landing, run on the
  project's own surfaces (game-intake, fathom and its extract lane,
  the reader rungs, the clean-room split, verify tiers, the
  night-school tracker). Gates are evidence labels on every claim,
  population-complete decoders, parity evidence per slice, and a
  sealed record per stage. Trigger when the user asks to reverse
  engineer a game end-to-end, rebuild a title or system clean-room,
  start RE on a new title, or when the request is vague — "study
  this game", "make this ours", "extract and rebuild it".
compatibility: Requires the project surfaces on primo — game-re-intake, fathom and its extract lane, the reader rungs, the clean-room split, verify tiers, and the night-school tracker — plus a sealed record home per stage.
metadata:
  category: re-extraction
---

# RE Pipeline — from a studied game to a landed clean-room rebuild

## 1. Plain-English version

A studied game enters as files and leaves as project-owned knowledge
and code: every format decoded, every mechanic that matters
measured, the rebuild implemented clean-room and proven against the
original, and the whole trail written down so no session re-derives
it. Done means the title's tracker row in night-school carries its
evidence and its rebuild state truthfully — and, at the corpus
end-state, the three-target build proof is banked and the E-21
preflight is clean. A summary of a game is not the deliverable; the
measured, labelled, reusable artefacts are.

## 2. Parameters

Set these before the first stage runs; they are part of the lane
brief.

| Parameter | Meaning | Example |
|---|---|---|
| TITLE | The title's key in the RE tree / tracker | `modification-app` |
| HOLDING | Where the original sits (never modified) | primo `/mnt/bulk2/originals/<dir>/` |
| RE_HOME | The title's canonical home | primo `/mnt/bulk2/re-homes/<key>/` |
| SCOPE | Understand / document / rebuild, and how deep per system | rebuild: saves + event graphs; document-only: audio |
| SECTION3 | The §3 determination of record for the title | CLEARED / EXCLUDED / unruled — unruled and EXCLUDED titles do not enter extraction |
| TARGETS | Build targets owed at the end-state | Linux native, Android, Windows |

## 3. The stages

One stage at a time, in order; a stage's artefact of record is the
next stage's input. Small tasks may enter mid-loop, but no stage is
skipped silently — the record names the stages not run and why.

**Step 0 (before stage 1).** A title's programme opens by
instantiating its closure census as a tracked artefact in the
programme home — the 18-class census form, every row opened
UNRECONCILED, filled in as the work lands, never reconstructed
afterwards. The step's standing form is
`CLOSURE-CENSUS-STEP0.md` in the lane-brief template home (hatch
`~/workspace/lane-brief-template/`), which points at the census
instrument of record.

| # | Stage | Question it answers | Artefact of record |
|---|---|---|---|
| 1 | Intake | What arrived, where does it live, is it already in the tree? | Intake manifest line; per-title RE home |
| 2 | Census | Which files hold the game's own code and data? Which engine, which containers, which versions exist? | Two-layer engine census; file census with hashes |
| 3 | Extract | What is in every container and format, field by field? | Decoders proven on the whole file population; extraction tree |
| 4 | Observe / measure | What does the original actually do, and what are the exact numbers? | Measured evidence: seat runs, dynamic census, ground-truth captures |
| 5 | Specify | What behaviour must the rebuild have, stated neutrally? | Behaviour contracts (clean-room), one per slice |
| 6 | Build | The project implementation, source-blind where clean-room applies | Code in torogao/lumen/ardor or the owning reader rung |
| 7 | Verify | Does the rebuild match, at the risk tier the slice carries? | Parity report with compared/excluded lists and counts |
| 8 | Land | Is it written down, labelled, tracked, and sealed? | Sealed lane record; tracker row updated; bloch ingest |

Foundations first within a title: the save system, the random
generator, the game clock, and the main data container are measured
and specified before dependent systems — everything else reads them.

### Hand-offs between stages

Stages run as lanes under a coordinator. The project's lane law
governs (brief_check before dispatch, sealed records, E-21/E-22
where they apply) and is stricter than any convention in this skill.
Within that law, RE lanes use this contract:

- One lane, one stage, one title-slice. A lane does only its stage.
- Every lane ends with a **hand-off block** in its record: the
  artefact produced (path + hash), its evidence labels' state, the
  **Decisions** taken, the **Open** items — each open item that asks
  the user something is surfaced by the coordinator before the next
  stage is dispatched.
- Only the lander lands: commits, tracker updates, and bloch ingest
  happen in the landing stage, not opportunistically mid-stage.
- A lane never spawns the next stage itself; the coordinator reads
  the hand-off, checks the evidence, and dispatches.

## 4. The gate stack

In order; a gate that cannot run is a named hand-off, never a
silently dropped gate.

1. **§3 gate** — the title's determination of record stands before
   any extraction. Fail closed: unruled means unextracted.
2. **Evidence gate** — every claim in every stage artefact carries
   its label (`game-re-label-evidence`); a stage whose findings
   are unlabelled does not land.
3. **Population gate** — a decoder is done when it reads every file
   of its type to the last byte; single-sample decoders are
   prototypes and are recorded as such.
4. **Originals gate** — originals are never modified; corpus
   binaries run only in the isolated seat, only for named gaps.
5. **Clean-room gate** — for rebuild slices, the specifier/porter
   split ran as specified (`game-re-run-cleanroom`): contract reviewed
   for leakage, packet manifested, porter fresh and source-blind.
6. **Parity gate** — verification at the slice's tier with counts
   (`game-re-verify-tiers`); parity-or-better (D-456) for engine
   surfaces; zero-compared runs fail.
7. **Landing gate** — sealed record, tracker row truthful, bloch
   ingest done; at the corpus end-state, three-target build proof
   banked and E-21 preflight clean before any removal.

## 5. Which sibling skill, when

Intake and census:

- `game-re-intake` — new archives or builds arrived; re-homing;
  engine census of the tree; the extraction-pilot pick.
- `ai-mcp-mcp-skill-over-mcp-async-drive-fathom` — driving the fathom server itself: profiles, tool
  surfaces, intake scans of model artefacts.
- `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` — the extraction stage proper:
  per-engine census/extraction tools over a shipped tree.
- `ai-mcp-mcp-skill-over-mcp-async-run-fathom-dynamic-census` — ground truth from a core file;
  launch/attach questions are refusals without a per-title user
  execution ruling.

Format rungs (extraction stage, per format):

- `game-re-read-bundle-native` — Unity bundles and SerializedFiles,
  the default Unity path.
- `game-re-run-assetripper-rung` — Unity extraction where the differential
  oracle is the point.
- `game-re-read-iostore` — Unreal IoStore containers.

Method skills (every stage):

- `game-re-label-evidence` — labelling claims; reviewing another
  lane's RE findings.
- `game-re-run-cleanroom` — specifying and building a rebuild slice
  under the split.
- `game-re-verify-tiers` — proving a slice before it lands.

## 6. Exit conditions

The task exits when the title's tracker row states its true
position — census complete, extraction complete to the last
reverse-engineerable byte, rebuild state per system, parity evidence
filed — and the lane records seal. At the corpus end-state the exit
is the removal standard: three-target build proof banked with
fleet-general tools only, E-21 preflight clean, then the original
removed in its entirety. Non-exits: a census without labels, a
decoder proven on samples, a rebuild without a parity report, a
stage summary written instead of the stage run.

**Fold-back closeout (standing gate — user ruling
2026-12-19).** Meeting the exit conditions above does not
close a programme. Before the next RE work starts, the
programme's yield is folded back into the fleet: skills and
tools made or adapted from what the programme proved,
current skills updated, overlapping skills folded into one
another, open capability gaps landed or filed as scoped
commission briefs, and a cross-project evaluation (does the
yield change any other system's skills or tools?) — all
recorded in a consolidation manifest in the programme's
home. The gate applies to every directed RE programme, not
only game titles: doujin programmes, video-corpus RE,
image-board study corpora, and any other user-directed RE
close the same way. First instance: the Maji_Iki programme
(manifest: hatch
`~/workspace/maji-iki-build-20261219/CONSOLIDATION.md`). The
gate's standing task form — the (a)/(b)/(c) checklist, its
evidence requirements, the integration procedure, and its place
in the title-close sequence (after the closure census, before
seat removal) — is `FOLD-BACK-GATE-TEMPLATE.md` in the lane-brief
template home (hatch `~/workspace/lane-brief-template/`); briefs
filed under the gate are entered in that home's `QUEUE.md`.

## 7. Failure-mode catalogue

**Holdings drift (Hypnosis Master, 2026-12-19).** Holdings
are re-censused at every stage start, not trusted from the
screen record: a holding's loose tree vanished between
screen and extraction on Hypnosis Master, and the stage
proceeded only on a hash-proven archive carrier (A267
`.7z` proven file-for-file hash-identical to the surviving
B510 loose tree: 3,835 common, 0 diffs). A stage that
discovers its input tree changed says so in its record,
with the consequence named per artefact class (here: the
two A267-only player saves were unrecoverable shortfalls,
named, with nil consequence for game data).

The family's proven failures live in the method skills and the
programme records, not in this body: unlabelled certainty
(`game-re-label-evidence` §rules), contract leakage and
boundary theatre (`game-re-run-cleanroom`), zero-compared passes and
out-of-domain fuzz (`game-re-verify-tiers`), plus the project's own
standing traps — records that drift from live state (verify paths
firsthand), seats mistaken for homes, and per-game one-off tools
that do not count toward the end-state proof.

## Source

The pipeline shape and method are adapted from the GameFrame
reverse-engineering framework (tanepiper/game-frame): its
inventory → profile → observe → decompile → trace → format →
emulate → port → verify → land loop, re-expressed onto the project's
own surfaces and law under the project's ADAPT-AS-SKILL ruling of
2026-12-16. GameFrame's documentation and skills prose is CC0 1.0
and its code Apache-2.0. No upstream text or code is copied here.

## Guardrails

- Preconditions: the title is cleared for intake and one title is in flight at a time — parallel steps run within the one title, never across titles.
- Forbidden: claiming a stage complete on a plan-scoped definition (completeness is the closure census reconciling every artefact class, with the residual line named); modifying originals; skipping a gate because a later stage is waiting.
- Stop conditions: a stage whose evidence does not carry its gate label — the pipeline stops at that stage and the gap is named; broker contention yields to the fleet's running RE lanes.
- user-escalation: §3 determinations, original removal (only at census zero plus pre-flight), and the user's own play verdict are the user's acts; fleet play evidence carries progression.

## Outputs

- Artefacts: per stage — the intake record, census, extraction set, measurements, behaviour specifications, the source-blind build, tiered verification results, and the landing record; a sealed record per stage.
- Homes: the title's programme record set and the night-school tracker; originals land in primo /mnt/bulk2/originals/<per-game dir>/ and are never modified.
- Formats: each stage's own document form, with gate evidence labels on every claim.
- Verification: the gate stack — population-complete decoders, parity evidence per slice, and the closure census reconciling every artefact class before any completeness claim.
- Failure output: the pipeline stopped at the failing stage with the gap named and the residual line carried in the record — never a later stage's output presented as the missing evidence.