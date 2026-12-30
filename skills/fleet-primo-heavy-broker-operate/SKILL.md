---
name: fleet-primo-heavy-broker-operate
description: >-
  Operate and diagnose the primo heavy broker — the FIFO class-lock admission
  broker for primo heavy compute (~/.local/share/pax/heavy-broker/): the FIFO
  queue (register once, idempotent by job-id, sequence-number order, strict
  head-of-line, 12 GiB RAM floor, global one-job serialization, stale-waiter
  lease reaping), the hash-chained queue journal and records of record (queue
  store, contention log, per-run summaries, C-6 ALERTS.md), status as the
  picture, the named refusal reasons and the wrapper/broker exit-code
  contract, and the failure diagnosis playbook (killed wrapper mid-wait or
  mid-run, duplicate job-ids, torn queue state, full broker-home filesystem,
  split admission, reboot with non-empty queue). Use when submitting or stuck
  behind brokered heavy work on primo, when a brokered job starves, is
  refused, or vanishes, or when changing how lanes share primo's heavy
  compute. Trigger keywords: heavy broker, primo-heavy-broker, run_brokered,
  queue-status, exit 3, ALERTS.md, broker starvation.
metadata:
  origin_lane: broker-fifo-verification-20261221
---

# Operate the primo heavy broker — FIFO queue, records, diagnosis

One job: primo's heavy compute (big cargo builds and tests, GPU
jobs, extractions) is admitted by one standing broker so the box
stays usable and no two heavy jobs collide. Since the FIFO
amendment (2026-12-21) admission ORDER is a persistent queue, not a
poll-and-refuse race: **a job registers once, keeps its place, and
is admitted strictly in registration order when it is head and the
field is clear.** Everything else about admission — global
one-at-a-time serialization, per-class locks, the 12 GiB RAM floor,
the feasibility screen, the 6 GiB SIGSTOP backstop — is unchanged
and remains the admission authority. The queue decides order only.

The broker is standing infrastructure on primo at
`~/.local/share/pax/heavy-broker/` (`primo-heavy-broker.sh`,
`run_brokered.sh`, `primo-heavy-contention-alerts.sh`, `README.md`).
It is NOT a lane seat and is never cleanup-eligible. Broker law of
record: hatch `~/AGENTS.md`, "Primo heavy-compute class locks";
as-built FIFO record: `RECORD.md` in the broker home (v2 — the
2026-12-21 addendum build: hash-chained journal, quarantine,
boot invalidation, no-fallback registration, admit mutex).

## The shape, in one screen

- **Register once.** `run_brokered.sh` (the only sanctioned driver)
  submits `primo-heavy-broker.sh run …`; the broker's FIFO gate
  registers the job under its job-id in `queue/<job_id>` and assigns
  the next arrival sequence from `queue/.seq`, under
  `queue/.qlock` (flock). **Order is the sequence number, never the
  wall clock** — primo's clock skew cannot reorder the queue.
- **Idempotent by job-id.** Re-registering the same job-id keeps the
  original `seq` and `registered` stamp — position IS what is
  preserved; the other fields are rewritten from the new invocation
  (a re-declared peak replaces the old one). One logical job = one job-id across every retry
  and driver generation — minting a fresh id per generation sends
  the job to the back of the line (the NeDO starvation lesson).
- **Sleep, don't knock.** A registered job sleeps in-queue; the gate
  re-checks every 30 s (`PRIMO_HEAVY_QUEUE_POLL_S`) and refreshes its
  heartbeat each cycle. One `run` invocation waits at most one
  **slice** of 1500 s (`PRIMO_HEAVY_QUEUE_SLICE_S`), then exits 3 —
  registration and position **persist**, so the wrapper's next
  attempt continues the same wait. The wrapper's attempt loop is a
  progress-log cadence, not a re-registration.
- **Strict FIFO, no overtaking.** A job is admitted only when no
  live registration with a lower sequence exists ahead of it AND
  the field is clear: no live holder, global lock free, its class
  lock(s) free, and MemAvailable ≥ its declared peak + 12 GiB.
  Grant also takes the single-instance **admit mutex**
  (`queue/.admit-lock`): while one gated broker holds it, no other
  gated broker can pass its gate, so grant-to-admission is atomic;
  it is released at the admission point, once the holder records
  exist, and the job child never inherits it.
  A RAM-blocked head blocks the whole line behind it — by ruling,
  not by accident. The one designed exception predates the queue:
  a driver-bound mesh serve never queues; it rides its driver's
  global slot.
- **Admission ends the registration.** On admission the queue entry
  is removed and the holder records (`holders/global`,
  `holders/<class>`) become the run's state of record; at run end
  they are dropped and `lasthold/` is stamped. The grant, the
  admission, and the release are each journalled with their
  decision inputs.
- **Dead waiters are reaped.** A registration is live iff its
  heartbeat is within the 180 s lease (`PRIMO_HEAVY_QUEUE_LEASE_S`)
  OR its broker token OR its driver token (pid + /proc start-time)
  verifies. A waiting broker whose own driver provably died drops
  its registration at once and exits 3 — journalled
  (`deregister reason=driver-dead`). Any gate cycle reaps other
  registrations that are provably dead (heartbeat stale AND both
  tokens dead), logging `reason=queue-reap` — reaps are never
  silent. Entries stamped with a foreign (or no) boot_id are
  invalidated at the next gate pass (`queue-invalidated`,
  journalled), and an entry whose `seq` is missing or non-numeric
  is quarantined to `queue/quarantine/` (`quarantine`,
  journalled), never trusted.

## Submit work — the driver discipline

```sh
~/.local/share/pax/heavy-broker/run_brokered.sh \
    [--job-id <id>] [--class <cpu|gpu-a6000|gpu-4070>] \
    [--kind <kind>] [--peak-gb <N>] [--vram-gb <N>] \
    [--max-attempts <N>] [--sleep-s <N>] <script> [args...]
```

- Pass the **script path, never an interpreter**: the wrapper
  submits `bash <script>`; passing `bash <script>` would run
  `bash bash <script>` (rc 126) *after* admission, burning the
  admission. The wrapper refuses an interpreter, a missing script,
  a malformed job-id, or a bad numeric option at submission time —
  exit 2, before any broker state exists, and the refusal is
  appended to `refusals.log` in the broker home.
- No `--job-id` → the wrapper derives one deterministically from
  the script's real path (`job-<base>-<sha10>`), so relaunching the
  same job from the same seat reuses the same identity. If a driver
  gives up, relaunch THE SAME driver; never chain a renamed one.
- Declare the peak honestly: cpu/cargo and cpu/cold-compile default
  to 12 GiB; cpu/extract has NO default — `--peak-gb` is mandatory,
  from the job's own measured history. GPU classes declare VRAM per
  card. Admission accounting is by MemAvailable delta, never
  process-group RSS; load average is advisory only.
- Start rounds at the full attempt budget (default 600 attempts,
  45 s apart). A give-up-and-relaunch does not lose queue position
  any more (the registration persists), but a renamed job-id does.

## See the state — one command first

```sh
~/.local/share/pax/heavy-broker/primo-heavy-broker.sh status [--tail N]
```

prints the current holder, the queue in sequence order with wait
durations, and the tail of the hash-chained journal — one command,
complete picture. `queue-status` remains for the queue alone:
`seq job_id class peak_gb waiting_s heartbeat_age_s live`. Then,
by question:

- *Who is running?* `holders/` records (`global`, `cpu`, `cpu.2`,
  `cpu.3`, `gpu-a6000`, `gpu-4070`) + the newest
  `runs/*.summary` / `runs/*.trace`.
- *Why was a job refused / made to wait?* The journal
  (`journal/queue-journal.log`) — every queue event with its
  decision inputs; and the contention log
  `contention/YYYY-MM-DD.log` — key=value lines with a named
  `reason=` (table in references/queue-discipline.md).
- *Is contention becoming a pattern?* `ALERTS.md` via the C-6
  summariser (`primo-heavy-contention-alerts.sh`); Metric 4 alerts
  on queue waits ≥ 3600 s and queue depth > 8.

The full records model — what is journalled where, and how to
replay an admission after the fact — is
references/journal-and-records.md. Read it before disputing any
admission: the broker's decisions are replayable from the
hash-chained journal first, then the contention log and the run
summaries.

## Exit codes — the contract

Broker `run` / wrapper:

| code | meaning |
|---|---|
| 0 | the job ran; the code returned is the job's own |
| 2 | usage / submission refusal (bad args, interpreter-as-script, missing script, malformed job-id — no broker state touched; the wrapper also logs it to `refusals.log`) — OR broker **registration failure**: `event=registration_failed reason=queue-store-unwritable`, journalled; no fallback, no half-registered job. The wrapper retries only on 3, so a broker 2 passes straight through |
| 3 | not admitted this attempt: a named declaration refusal (`reason=` in the contention log), the FIFO wait slice expired (`reason=queue-wait`; position kept), the entry was consumed by a twin driver (`reason=entry-consumed`), or the driver died while waiting (registration dropped) |
| 4 | guard conformance: the admitted run was stopped by a guard — the memory guard SIGSTOPped the job (left stopped for the operator) or a mesh serve was torn down for non-conformance; the run summary carries `fail=` |
| 129 / 130 / 143 | the waiting broker took HUP / INT / TERM in-queue: it deregisters first, then exits — the place in line is given up cleanly |
| the job's own | any other code is the admitted job's exit code, passed through |

Two hard edges to know by name:

- **Registration failure fails the submission.** If the queue
  store cannot take a registration, the broker prints
  `event=registration_failed … reason=queue-store-unwritable`,
  journals `registration-failed`, and exits 2 — there is NO
  fallback to direct admission and no half-registered state (the
  entry write is tmp+rename: a failed write leaves the old entry
  or none). Corollary: a run with no journal lines never went
  through the gate — it was a driver-bound mesh serve (which never
  queues) or pre-v2 history. Do not go looking for its queue
  position.
- **Corrupt queue entries are quarantined, not sanitised.** An
  entry whose `seq` is missing or non-numeric is moved to
  `queue/quarantine/` and journalled (`quarantine`); an entry
  stamped with a foreign or missing boot_id is invalidated
  (`queue-invalidated`). The sanitisation that remains is narrow:
  a non-numeric `registered` at re-registration resets the stamp,
  an unreadable `seq` forfeits the position (a fresh sequence is
  issued), and a garbage `heartbeat` reads as 0 and takes the
  stale path.

## Diagnose — first moves

Work the playbook (references/diagnosis-playbook.md) — each entry
is symptom → evidence to read → cause → cure. The standing order:

1. `queue-status` — is the job registered, where, is it live?
2. `holders/` — is something actually running, and is its record
   consistent with the locks?
3. The journal around the job's window (`status --tail`, or
   `journal/queue-journal.log`) — every queue event with its
   decision inputs; then the contention log — the named `reason=`
   lines are the broker's own account of every refusal, slice
   expiry, and reap.
4. The job's `runs/*.summary` — declared peak, admitted peaks,
   min MemAvailable, exit, wall time.

Never diagnose from a lane's self-report when the broker's records
can be read. Never delete queue files, holder records, or waiter
intents by hand to "unstick" the broker — the reaper and the lease
exist precisely so state expires by rule; a hand-deletion destroys
the evidence the next diagnosis needs. (The one sanctioned manual
removal: `broker-smoke.sh` removes its own smoke intent, and a lane
removes its own proven-dead registration when the playbook says
so.)

## Change discipline

- After ANY broker or wrapper change: run `broker-smoke.sh` in the
  broker home (submission refusal + a no-op job through the full
  wrap path), and re-run the FIFO battery cases the change touches
  (playbook entries double as the battery list).
- Backups beside the file, named `.bak-<date>-<slug>`; the README's
  amendment log gains an entry with the new sha256 in the same act.
- The broker scripts are edited on primo only, in the broker home —
  never from a lane seat copy.

## References index

- `references/queue-discipline.md` — the FIFO mechanics in full:
  store format, constants and env overrides, the gate cycle, the
  field-clear test, named refusal reasons, exit codes.
- `references/journal-and-records.md` — the records of record
  (the hash-chained queue journal first, then the queue store,
  contention log, run summaries/traces, ALERTS.md), the journal
  event vocabulary, the replay procedure, and the journal's named
  limits (tamper-evident, not tamper-proof; journal writes never
  fail the caller).
- `references/diagnosis-playbook.md` — the failure playbook: the
  evaluation-battery cases as diagnosis entries (killed mid-wait,
  killed mid-run, duplicate registration, torn state, full
  filesystem, split admission, reboot with a non-empty queue) plus
  the standing symptoms (starvation, RAM-blocked head,
  never-queued runs).
