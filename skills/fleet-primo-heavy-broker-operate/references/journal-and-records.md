# Journal and records — what is written where, and how to replay

Since the v2 addendum build (2026-12-21) the broker keeps a real
journal: a structured, append-only, hash-chained log of every
queue event with its decision inputs, and it is the artefact of
record for admission disputes. Around it sit the live queue store,
the contention log, and the per-run summaries. This reference
describes each artefact, the replay procedure, and the journal's
named limits. (The v1 build had no journal — a three-artefact
model; that description is superseded, see the grill record's
v2 addendum.)

## The records of record

### 1. The queue journal — `journal/queue-journal.log` (the history)

Append-only, one key=value line per queue event:

```
jseq=<n> ts=<ISO> job_id=<id> event=<event> <decision inputs> chain=<sha256>
```

- `chain = sha256(prev_chain || line-without-chain)`, genesis prev
  is the literal `GENESIS`. Writes serialise under
  `journal/.jlock`; the chain head + last jseq live in
  `journal/.chain`, rewritten under the same lock. Any interior
  edit, reordering, or deletion breaks the recompute from GENESIS
  — verify before citing the journal in a dispute (a python
  one-liner recomputing the chain is the check; the production
  chain was verified end-to-end at cutover and at this skill's
  v2 re-grill).
- Events: `register`, `reregister`, `grant`, `admit`, `release`,
  `wait`, `deregister`, `reap-stale`, `quarantine`,
  `holder-crash`, `queue-invalidated`, `registration-failed`,
  `cutover`. Registrations and admissions ARE journalled, with
  their inputs (seq, position, peak, MemAvailable, margin,
  required_kb, wall_s, exit, reasons).
- `primo-heavy-broker.sh status [--tail N]` replays it: holder +
  queue + the last N journal lines in one command.
- Two named limits. (a) The chain is tamper-EVIDENT, not
  tamper-proof: anyone who can write the broker home can rewrite
  the whole chain; it detects partial edits, reordering, and
  interior deletion, which is the dispute class it exists for.
  (b) `journal_write` never fails the caller — a journaling fault
  must not stop the admission machinery, so a failed journal write
  is silent in the journal itself; the contention log (below) is
  the second record. A third, structural: if `journal/.chain` is
  lost or corrupt, the next write restarts jseq/chain from
  GENESIS and the seam will not verify — treat a chain that fails
  at line 1 of a new segment as a `.chain` incident, not a forged
  history, and say which you found.
- One event class lags: `holder-crash` lines are written by the
  throttled stale-state reaper (`REAP_INTERVAL_S`, 300 s), so the
  line can trail the crash by up to that interval. The lock state
  itself is never wrong — only the journal line's timing.
- Signal deregistrations (HUP/INT/TERM in-queue, exits
  129/130/143) are plain removals and are NOT journalled; a
  registration that vanishes with no journal line was signalled,
  admitted (look for its `admit`), or removed by an operator —
  the journal plus the contention log distinguish the latter two.

### 2. The queue store — `queue/` (live state only)

One file per waiting registration (format in
queue-discipline.md), plus `queue/quarantine/` (corrupt entries
moved aside by the reap pass, named `<job_id>.<epoch>` — evidence,
not live state). The store answers *who is waiting, in what
order, since when, and are they alive* — and nothing about the
past: on admission the entry is removed, at reap it is removed,
on deregistration it is removed. `queue-status` renders it in
sequence order. History lives in the journal, not the store.

### 3. The contention log — `contention/YYYY-MM-DD.log` (the refusals)

Append-only key=value lines, one per refusal, slice expiry, reap,
quarantine, invalidation, or broker event, each carrying `ts,
class, kind, job_id, peak_gb, reason, holder` plus reason-specific
fields (`queue_waited_s`, `queue_position`, `queue_reason`,
`queue_seq`, `heartbeat_age_s`, `fairness_waiter`, …). This is
where every *negative* admission-path decision is named —
including the direct-path refusals the journal does not carry
(`global-lock`, `lock-held`, `memory`, `fairness`, …). The
journal and the contention log overlap on queue events by design:
the journal is the ordered history, the contention log is the
refusal ledger the C-6 summariser folds.

### 4. Run summaries and traces — `runs/` (per admitted run)

`<YYYYMMDD-HHMMSS>-<class>.summary` + `.trace`, written for every
admitted run. The summary carries the admission's decision inputs
and outcome: `class, kind, peak_declared_gb, vram_declared_gb,
start, wall_s, exit, job_id, job_pgid, cpu_slot,
admitted_peaks_gb, accounting_mem_delta_peak_kb, min_memavail_kb,
job_max_group_rss_kb (telemetry only)`, and `fail=` when a guard
stopped the run (broker exit 4). The trace is the periodic
MemAvailable/load/RSS sampling during the run. QUEUE_GATED is not
persisted in the summary — it no longer needs to be: a gated run's
`register`/`grant`/`admit` lines are in the journal under its
job-id, and a run with no journal lines never went through the
gate.

### Derived: `ALERTS.md` (C-6 summariser)

`primo-heavy-contention-alerts.sh` folds the contention log +
queue store into alerts: Metric 1 refusal counts (excluding
`reason=queue-wait`), and Metric 4 queue waits — a registration
waiting ≥ 3600 s (`QUEUE_WAIT_ALERT_S`) or a queue deeper than 8
(`QUEUE_DEPTH_ALERT`) — naming the waiter, its position, the
job-ids ahead of it, and the current holder. The summariser's
one-line output format and ALERTS.md format are unchanged by the
FIFO amendment; the hatch C-6 sweep consumes them as before.

### Side records

- `refusals.log` (broker home) — the wrapper's pre-submission
  refusals (exit 2), one line each: timestamp, cwd, args. These
  never reached the broker. (Broker-side registration failures are
  NOT here — they are journalled `registration-failed` and exit 2
  from the broker itself.)
- `holders/` — live holder records (removed at run end);
  `lasthold/<class>/` — last holder per class, for the fairness
  window; `waiters/<class>/` — the pre-queue C-2 waiter intents,
  still written on the never-queued path (driver-bound mesh
  serves); `wedged/` — quarantined orphaned state from past
  incidents (evidence, not live state); `queue/quarantine/` —
  corrupt queue entries (above).

## Replay procedure — reconstruct one admission

Given a job-id and a window:

1. **The journal is the spine.** `rg <job_id>
   journal/queue-journal.log` gives the ordered event chain:
   `register` (seq, class, peak, boot_id) → any `wait` lines
   (reason, position, waited_s, block inputs) and `reregister`s →
   `grant` (position, MemAvailable, margin) → `admit`
   (MemAvailable, required_kb) → `release` (wall_s, exit).
   Verify the chain recomputes from GENESIS before treating it
   as evidence.
2. **What did it wait behind?** The journal's `wait` lines name
   the block reason per slice (`not-head` carries the blocker
   job-id); the contention log's `queue-wait` lines for the same
   window carry the same story in refusal-ledger form, and the
   head job's own summary brackets the interval.
3. **Was anything reaped, quarantined, or invalidated around
   it?** Journal `reap-stale` / `quarantine` /
   `queue-invalidated` lines and contention `reason=queue-reap` /
   `queue-quarantine` / `queue-invalidated` lines in the window
   name the removed registrations and why.
4. **Was it ever queued at all?** No journal lines for the job-id
   means it never went through the gate: a driver-bound mesh
   serve (never queues, by design) or pre-v2 history. There is no
   fallback admission any more — a registration failure exits 2
   and the job does not run — so "it ran but was never queued" is
   not a live ambiguity; if the records seem to show it, the
   job-id in the journal differs from the one in the summary
   (a renamed relaunch) — check both.

## The bloch link

Lane-close ingest for broker work follows the standing bloch-first
discipline: the implementation record (broker home `RECORD.md`,
copy at hatch `~/workspace/broker-fifo-20261221/`) is the artefact
ingested; this skill and its verification seat (hatch
`~/workspace/broker-fifo-verification-20261221/`) cite it. The
broker itself writes no bloch entries at runtime — bloch carries
the lane records about the broker; the journal, contention log,
and summaries above carry the broker's own runtime truth. Do not
cite bloch as evidence for an admission decision; cite the
journal and the summary.
