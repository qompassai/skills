---
name: game-re-gametoml-cure
description: >-
  Cure a re-home game.toml whose checker reports a stale
  removal path ([REMOVAL-PATH-GONE]) after the path it names
  was removed by an attributed act: reproduce the finding
  firsthand, close the attribution from sealed records,
  confirm the vanished path's bytes are capture-accounted
  before touching the declaration, back the file up inside the
  home's scratch/ (never a top-level backup — the checker's
  coverage rule fails those), append the disposition to the
  provenance of the part that declared the vacated path, drop
  the path from [removal].paths, diff-verify exactly the
  intended lines changed, and re-run the checker to CLEAN.
  Use when check_game_home.py --full reports
  [REMOVAL-PATH-GONE] or a removal lane stops on a missing
  removal-path. Never use it to paper over an unattributed
  disappearance — that is a vanish-trend incident, not a cure
  candidate. Trigger keywords: game.toml cure, REMOVAL-PATH-GONE,
  stale removal path, re-home checker, check_game_home,
  removal set reconciliation.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ikisaw-gametoml-cure-20261216
  content_label: nsfw
---


# game.toml cure — reconciling a stale removal-path declaration

The defect class: a re-home's `game.toml` declares a path in
its `[removal]` terminal set (and usually as some part's
`path`), the path is later removed by a legitimate act, and
the removal act does not update the declaration. The checker
(primo `/mnt/bulk2/re-homes/_meta/check_game_home.py --full
<home>`) then reports `[REMOVAL-PATH-GONE]` and the home is
blocked — a removal lane stopping on it, a census marking it
ineligible — until the paper is reconciled. The cure is
bookkeeping only: it reconciles the declaration with an
already-completed, already-attributed reality. It moves no
content and excuses no loss.

Proofs of record (both sealed, both checker-CLEAN after):
ikisaw (hatch `~/workspace/ikisaw-gametoml-cure-20261216/RECORD.md`,
PRESENT `8e881f61…`) and dojo-ntr (hatch
`~/workspace/dojo-ntr-gametoml-cure-20261216/RECORD.md`,
PRESENT `f0e0beed…`) — the second executed explicitly by the
first's method, which is this protocol.

## The protocol

1. **Reproduce firsthand.** Run the checker `--full` on the
   home yourself and read the finding from its output. Never
   cure from a census summary or another lane's report of the
   finding.
2. **Close the attribution from sealed records.** Establish
   whose act removed the path and under what ruling: an user
   statement, a sealed removal record (preflight CLEAN,
   exact-path, verified absent), or — if neither exists —
   **stop**. An unattributed disappearance is a vanish-trend
   incident; this protocol does not apply, and curing the
   declaration would destroy the evidence that anything is
   wrong.
3. **Confirm the bytes are accounted before touching paper.**
   The vanished path's content must already stand
   capture-accounted in the home (the capture of record's
   accounting: CAPTURED / RULED, 0 unaccounted) or survive
   elsewhere of record (intake archive, staged parts). If any
   piece is unaccounted, the problem is a capture problem, not
   a declaration problem — stop and hand it back as such.
4. **Back up inside `scratch/`.** Copy the pre-edit
   `game.toml` to `<home>/scratch/game.toml.bak-<date>-gametoml-cure`
   and hash-verify it identical before editing. The backup
   lives in `scratch/` deliberately: the checker's coverage
   rule admits no unmanifested top-level file, so a root-level
   backup would itself become a finding.
5. **Edit exactly two places.**
   - Append the disposition to the **`provenance` of the part
     that declared the vacated path** — the part whose own
     `path` vanished (ikisaw: the holding part; dojo-ntr: the
     tooling reference part). The part keeps its `path`, pins,
     and extent as the census of record for the tree as
     captured. The appended text carries: what happened and
     when; whose act and the ruling/statement, quoted; the
     capture of record's seal and accounting line; the
     removal record's seal, if one exists; and the format
     rule — SHAPE.md: `[removal]` paths name where parts live
     now; a vacated source is provenance, not a removal
     target. No schema is invented; the original provenance
     text is unchanged, the disposition is appended.
   - **Drop the gone path from `[removal].paths`** — and only
     there. Its departure is not silent: step (a) is where it
     went on record.
6. **Diff-verify.** Diff the edited file against the backup:
   exactly the intended lines changed (the provenance append
   + the one removal-set line). Record pre- and post-edit
   sha256 in the lane record.
7. **Re-verify.** Re-run the checker `--full`: the home must
   read **CLEAN, rc=0** (the standing notes — a host-tagged
   reference part not checked from here, scratch occupancy =
   your backup — are expected, not findings). Re-confirm the
   capture accounting is unchanged and still closed; this
   cure never re-captures anything.
8. **Record + point.** Seal the lane record with the finding,
   the attribution chain (seals cited), the diff, and the
   post-cure checker output. Name the bloch pointers owed: the
   cured manifest hash supersedes the finding pointer wherever
   the finding was recorded (census, stop record), and any
   eligibility the CLEAN state restores.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-gametoml-cure/SKILL.md (~1539 est. tokens)
