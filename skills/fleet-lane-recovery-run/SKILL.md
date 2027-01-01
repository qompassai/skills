---
name: fleet-lane-recovery-run
description: "Recover a lane that ended interrupted, errored, wedged, or with no result: census the machine before claiming anything — enumerate the dead lane's seats, worktrees, branches, target files, and processes, attribute every artefact found, and only then report state or re-dispatch. Use whenever a subagent, lane, or coordinator finishes without a result, errors mid-work, goes quiet past its stall threshold, or a re-dispatch or takeover brief is being written for work a previous lane touched. The standing bar: silence establishes nothing — a missing final answer, an empty record path, or a quiet lane is not evidence that no work was done."
compatibility: >
  Requires access to the machines the dead lane touched (hatch and primo, named with every path), its seats/worktrees under ~/.local/share/pax/ on primo, and git for branch and worktree census; census tooling is read-only until state is reported.
metadata:
  origin_lane: qompassai
  domain: infrastructure
---

# Lane Recovery — census before claims

## References index (load on demand; this body is the operational core)

- `references/census-procedure.md` — the enumeration itself: what to
  list, in what order, on which machine, and what each observation
  proves and does not prove.
- `references/redispatch-checklist.md` — the compact checklist form
  for briefs: the lines a re-dispatch or takeover brief must carry.
  The lane-brief template's DISPATCH block points here.
- `references/case-ardor-panel-false-premise.md` — 2026-12-19: a
  re-dispatch brief asserted "no work was done" about a lane that had
  in fact created a seat, a branch, and partial work. The false
  premise was caught only by the re-dispatch's own verify-first pass.
- `references/case-character-builder-daemon-restart.md` —
  2026-12-19: a resumption lane died in a daemon restart with no
  checkpoint; state recovered by a manual census before the third
  dispatch.
- `references/case-fathom-evals-coordinator-wedge.md` — 2026-12-19:
  a coordinator wedged ~37 minutes; the takeover brief's first job
  was attributing staged deletions nobody had claimed.
- `references/case-phlow-prepared-edits-wedge.md` — 2026-12-19: a
  lane wedged after preparing its edits; the takeover inherited a
  verified mid-work state instead of a guess.
- `references/case-fr06-fr07-notice-treadmill.md` — 2026-12-19:
  the second stoppage class. Three Owner approvals and three
  closure dispatches consumed, zero edits made, each stop a fresh
  execution-risk notice on a different file of the same seat.

## Purpose

Lanes die: daemon restarts, transport errors, wedges, silent
coordinators. The death is rarely the damage. The damage is the next
agent **misreading the corpse** — reporting "nothing happened" about
a lane that left a seat, a branch, and half-landed work, or
re-dispatching on a premise the machine contradicts. On 2026-12-19
this estate hit the failure four times in one day; every recovery
worked because someone censused the machine before asserting
anything. This skill makes that the standing, checkable procedure
instead of a habit that depends on who is on shift.

## The one rule

**Never assert absence from silence.** A missing final answer, an
empty or missing record path, an errored run, or a lane gone quiet
establishes *nothing* about machine state. Silence is a trigger for
a census, never a finding. The sentence "the lane did nothing" is a
claim about seats, branches, files, and processes, and it is exactly
as expensive to earn as any other claim: by enumeration.

## When this fires

- A lane, subagent, or coordinator ends **interrupted, errored, or
  with no result** (including NO-RESULT: no terminal report, however
  much artefact progress it made).
- A lane is **quiet past its stall threshold** (the lane-quiet
  watchdog's flag, or a coordinator's own observation).
- A **re-dispatch or takeover brief** is being written for work a
  previous lane touched.
- A **status sentence** about a dead lane's work is about to be said
  to the Owner — in a report, a walk item, or a synthesis.
- A lane is stopped by an **execution-risk notice** on the content
  it was processing — the second stoppage class, handled by its
  own section below.

If none of these has happened, this skill does not apply; live-lane
steering is not recovery.

## Step 1 — Census before claims

Before any status sentence and before any re-dispatch, enumerate
what the dead lane touched **on the machine of record** (the machine
its brief named — hatch or primo; name the machine with every path).
Full procedure: `references/census-procedure.md`. The enumeration
covers, at minimum:

- **Seat directories** the lane used or may have used
  (`~/.local/share/pax/<lane-seat>/` on primo; the lane's workspace
  home on hatch), with contents and modification times.
- **Worktrees and branches**: every worktree of the target repo,
  each branch's tip commit, and whether the tip is committed,
  pushed, or neither.
- **Target files**: the files the lane was commissioned to produce
  or modify — present or absent, and if present, their state
  (complete, partial, hash vs the record's claim).
- **Processes**: anything the lane may have left running (builds,
  brokers, watchers) — a live process is state, and it changes what
  "interrupted" means.
- **The lane's own reporting surfaces**: its record path, its
  lane-status / lane-beat entries. A missing record is a census
  observation, not a conclusion.

## Step 2 — Attribute every artefact

Every artefact the census finds gets exactly one attribution,
stated in the recovery report:

- **complete** — present, finished, and verified against the
  lane's own gate or record (reloaded from disk, not from the
  lane's say-so);
- **partial** — present and unfinished, with the stopping point
  named as precisely as the artefact allows;
- **scaffold** — structure exists (seat, branch, worktree,
  skeleton) but content is absent or uninspected; scaffold is a
  finding, not a failure and not a completion;
- **unrelated-other-lane** — present in a shared tree but another
  lane's work: name it, leave it untouched, never sweep it into
  the recovery, never claim it, never clean it up;
- **unverified** — found but not yet inspected (for example,
  content behind an approval fence): the attribution is the
  honest statement that its content is unknown.

An artefact that fits no class is reported as found-and-unclassified
with its raw census line. Inventing an attribution is the failure
this skill exists to prevent.

## Step 3 — Report state, not silence

The status sentence to the Owner is built from the census, and
only from the census:

- An interruption is reported **as interrupted, with its state**:
  "the lane died at <point>; the census found <attributed
  artefacts>; <what remains unverified>."
- Never smooth an interruption into "done", and never into
  "nothing happened". Both are claims; both need the census; the
  second additionally needs the census to have *proven the
  negative* — every surface in Step 1 enumerated and empty.
- A completion claim about recovered work cites the census
  evidence (paths, tips, hashes, gate numbers reloaded from the
  record), the same as any other completion claim.

## Step 4 — The takeover shape

When the work continues under a successor, the shape is fixed:

1. **Verify** — Steps 1–3, by the agent who will dispatch the
   successor (not delegated to the successor as its first job,
   unless the brief says verify-first and carries the reason).
2. **Close** the dead lane explicitly, so it cannot resume into
   the successor's work or be mistaken for live.
3. **Spawn** the successor with the census **in its brief**: what
   was found, how each artefact is attributed, what remains
   unverified, and the exact remaining work. The successor
   inherits facts, not a premise.

## Step 5 — Re-dispatch brief discipline

A brief that re-dispatches or takes over prior work:

- carries the attributed state from Step 2, verbatim in substance;
- states what remains **unverified** as its own line, not buried;
- instructs **verify-first** wherever content is unknown, and
  names what the successor does if the census turns out wrong
  (attribute before building on it; report the discrepancy);
- never asserts "no work was done", "nothing partial", "clean
  slate", or any equivalent unless the Step 1 census proved it —
  and then cites the census as the evidence for the assertion.

The compact form of this section, for pasting into briefs, is
`references/redispatch-checklist.md`.

## Second stoppage class — the execution-risk notice treadmill

A lane can be stopped without dying: an execution-risk notice
fires on the content it is processing, and processing that
content is fenced until the Owner approves it in plain words,
postdating the notice. The failure mode is the **treadmill**:
each approval is consumed by one dispatch, the next dispatch
reads a different file of the same seat, a *fresh* notice fires,
and the approval requirement resets — approvals and dispatches
burn in a loop and the work never moves. Worked case:
`references/case-fr06-fr07-notice-treadmill.md`. The routing
discipline:

1. **Recognize the pattern at the FIRST notice.** A seat or tree
   whose code draws one execution-risk notice is notice-prone
   *as a whole*. The notice names a pattern — processing this
   seat's code — not just the file it fired on. Plan the route
   for the whole seat from the first stop; do not discover the
   pattern one file at a time.
2. **Count stops.** After the **second** notice-stop on the same
   seat or task, do not re-dispatch the same shape to seek a
   third identical approval. Change the route (step 3, or a
   differently-shaped act), and report the pattern to the Owner
   **with the routing decision** — the count, the files the
   notices fired on, and the route now being taken. Three stops
   reported as three unrelated incidents is a misreport.
3. **Prefer the route that avoids the flagged content
   entirely** when the work's substance is documented elsewhere:
   **rebuild-from-records in a fresh seat** — new tooling written
   from the documented spec of record, gated against the data
   artefacts (which are read as data, not processed as code).
   In-place processing of the flagged code is genuinely required
   only when the artefact *is* the work — the seat's own code is
   the deliverable being cured and no spec of record describes
   it. Habit, convenience, and "the code is right there" are not
   reasons; name which case holds before choosing the route.
4. **Batch the ask.** When an approval is genuinely needed,
   scope it to the **whole seat or task in one ruling** — never
   one file per approval. Carry the verbatim approval, with its
   timestamp, in the brief. And state plainly, in the brief and
   to the Owner, that a fresh notice still resets it: this skill
   teaches the routing around the treadmill; it does not promise
   an approval will hold, and no brief may imply that it does.
   A forwarded or paraphrased approval never overrides a newer
   notice.

## What not to do

- Do not re-dispatch "from scratch" over an uncensused seat: the
  second lane builds blind on the first lane's branch, or collides
  with its worktree, and the collision is discovered at landing.
- Do not treat a quiet lane as a dead lane without the census: a
  lane inside one long brokered build is quiet and alive. The
  census distinguishes them (processes, artefact mtimes); the
  clock alone does not.
- Do not close a wedged coordinator and report its programme as
  "restarted" — report the programme's *state* (which steps are
  committed, which are in flight, which artefacts are
  unattributed), because that is what the successor is dispatched
  against.
- Do not let a recovery report carry a number (counts, hashes,
  tips) that the census did not produce.

## Relations

- `fleet-state-verify` — the general principle (check the live
  machine, not the log) this skill specialises to dead lanes.
- `fleet-lane-audit-run` — audits lane action logs at harvest;
  complementary: it judges what lanes *did*, this skill recovers
  what a dead lane *left*.
- `fleet-primo-dispatch-worker` — dispatch mechanics for primo
  Claude workers; this skill governs what happens when any lane,
  on any harness, does not come back.
- `fleet-sessions-diagnose` — the retrospective post-mortem; a
  recovery under this skill may feed it, but diagnosis is not a
  substitute for census-first recovery.
- `fleet-git-wip-guard` — governs destructive git acts on the
  trees a census finds dirty; recovery never becomes an excuse to
  discard another lane's uncommitted work.

## Guardrails

- Preconditions: a lane has ended interrupted, errored, wedged, or resultless — and nothing about its work has been claimed yet; the census comes before any claim.
- Forbidden: treating silence as evidence (a missing answer, empty record, or quiet lane proves nothing); re-dispatching over an un-censused seat; discarding an artefact before it is attributed.
- Stop conditions: an artefact cannot be attributed to the dead lane, another lane, or the Owner — it is reported unattributed and left in place, never swept.
- Owner-escalation acts: a takeover that would discard or overwrite the dead lane's work is proposed on the record first; census and reporting need no escalation.

## Outputs

- Artefacts: the state report — the dead lane's seats, worktrees, branches, target files, and processes, each artefact attributed, and the re-dispatch or takeover brief where one follows.
- Homes: the recovery lane's record; the re-dispatch brief takes the estate lane-brief form with the census cited inside it.
- Formats: census counts from mechanical enumeration (never a tally from memory); every path named with its machine (hatch vs primo).
- Verification: the census reconciles against the live machine state at report time; a claim in the report traces to an enumerated artefact.
- Failure output: what could not be censused or attributed, named plainly — never a "nothing was done" report built on silence.

