# Diagnosis playbook — the broker's failure cases

Each entry: **symptom → read first → cause → cure**. Read the
broker's own records before believing any lane's account (the
records model is journal-and-records.md). The first four reads,
always: `status` (holder + queue + journal tail in one command);
`holders/`; the day's contention log; the job's
`runs/*.summary`.

## 1. Wrapper killed mid-wait (the registration that won't die)

**Symptom.** A job's driver was killed (terminal closed, lane
closed, kill -9) while its broker waited in-queue; the queue
shows the registration long after, or other jobs report it ahead
of them.

**Read.** `queue-status` — the entry's `live` column and
`heartbeat_age_s`. The queue file itself: `broker_start` /
`driver_start` tokens. The journal for the job-id: a
`deregister reason=driver-dead` line means the broker noticed
and cleaned up already.

**Cause.** Signals HUP/INT/TERM are trapped (deregister, exit
129/130/143) — a clean kill leaves nothing, and that
deregistration is the one queue exit that is NOT journalled.
SIGKILL (or a dead driver under a live broker) cannot trap: the
broker's own gate judges its own driver by the start-ticks it
captured at entry, notices a provably dead driver, and drops the
registration at once (exit 3, journalled `deregister
reason=driver-dead`; if a twin driver shares the job-id and a
different live broker tends the entry, the registration is left
intact — `reason=driver-dead-shared`). If the *broker* also
died, nothing is left to notice — the registration goes stale by
lease: heartbeat ages past 180 s and both tokens fail, and the
next gate cycle on the box reaps it (`reason=queue-reap`,
journalled `reap-stale`, with `heartbeat_age_s`).

**Cure.** None needed in the normal course — wait for the reap
(it is bounded by the next broker invocation's gate cycle, not
by a daemon). If the entry is provably dead (both pids gone,
heartbeat stale) and it is blocking diagnosis, confirm the reap
line appears after any broker invocation; do NOT hand-delete the
queue file except as the last resort, and if you do, record the
deletion and the file's contents in the lane record first — the
file was the evidence.

## 2. Broker or wrapper killed mid-run (holder-crash)

**Symptom.** A heavy job is running (or was) and its broker or
wrapper died; the box may or may not still be doing the work.

**Read.** `holders/global` + `holders/<class>`: `job_id`,
`broker_pid`, `job_pgid`, `start`. Is the broker pid live? Is the
job's process group live? The job's `runs/*.trace` — still being
appended?

**Cause / behaviour.** The broker supervises the job's detached
process group; flock locks are held by the broker process, so a
dead broker releases the locks, but the holder *records* remain.
A holder record whose recorded `broker_pid` is dead does not read
as a live holder (`global_live_holder` scans the class holder
records and tests pid liveness with kill -0), and the
stale-state reaper (at most every 300 s, at broker invocation)
removes dead holder records and waiter intents (`reason=reap`)
and journals the crash (`holder-crash` — the line can lag the
crash by up to the 300 s reap interval; the lock state is never
wrong, only the line's timing).
The job's process group, if it survived, is unsupervised: the
6 GiB backstop and the teardown belong to the dead broker.

**Cure.** Establish ground truth from the process table, not the
records: if the job group is genuinely still running and wanted,
let it finish — admissions stay blocked only while a *live*
holder scan says so; if it is running and unwanted, killing it
is an operator act on the process group named in the holder
record, never a records edit. If the group is gone, the next
broker invocation reaps the records; verify with `queue-status`
+ an empty `holders/` before declaring the box clear.

## 3. Duplicate job-ids and the registration race

**Symptom.** Two drivers believe they run the same logical job;
or a job "lost its place" after a relaunch.

**Read.** The queue file for the job-id (one file — the store is
keyed by job-id); `queue/.seq`; the journal for the job-id (the
`register` / `reregister` / `admit` lines show exactly how many
registrations and admissions the id has had); the contention log
for both drivers' windows.

**Cause.** Registration is serialised under `.qlock` and
idempotent: two wrappers racing the same job-id produce ONE
registration with the FIRST arrival's `seq` — one entry, one
sequence at any instant; no duplicate position can exist. The
twist is execution: each driver still runs the job once. When
the first broker is admitted, admission consumes the entry; the
twin broker sees its entry gone and re-registers at the BACK
with a fresh sequence (or, if the consumption lands between its
register and its first gate check, exits 3 with
`reason=entry-consumed` and its wrapper retries into that
re-registration). The journal shows the whole story: two
`admit`s for one job-id, the second behind a new `register`. A
dead twin does not take the shared registration with it — the
survivor's broker leaves the entry intact
(`deregister reason=driver-dead-shared`). The place is lost only
by changing the job-id: a renamed relaunch is a NEW registration
at the back (the NeDO pattern — …-rerun, …-rerun2, …). With no
`--job-id`, identity derives from the script's real path, so the
same seat + same script keeps the id automatically.

**Cure.** One logical job, one job-id, one driver, forever:
relaunch the same driver. If two seats genuinely submitted the
same job, the second run is a duplicate execution, not a broker
defect — stop it and record why; do not expect the queue to have
prevented it, because position uniqueness is what the queue
guarantees, not execution uniqueness across twin drivers.

## 4. Torn or corrupt queue state

**Symptom.** `queue-status` shows a blank/garbled field, a
registration with an impossible sequence, entries vanish at a
gate pass, or `.seq` lower than a live registration's `seq`.

**Read.** The raw queue file; `queue/quarantine/` (corrupt
entries moved aside, named `<job_id>.<epoch>`); the journal
(`quarantine`, `queue-invalidated` lines name what was moved and
why); `.seq`; file mtimes.

**Cause.** All queue writes are tmp+mv (atomic), so a torn file
means something wrote outside the broker (a hand edit, a
restored backup, disk corruption) — not a broker crash mid-write.
The broker's dispositions are explicit, never silent: an entry
whose `seq` is missing/non-numeric is quarantined by the next
reap pass (moved to `queue/quarantine/`, journalled
`quarantine`, contention `reason=queue-quarantine`) — preserve
the quarantined file as the evidence. An entry with a valid seq
but a garbage `heartbeat` reads heartbeat=0 and takes the stale
path. An entry stamped with a foreign or missing `boot_id` is
invalidated at the next gate pass (`queue-invalidated`). The
OWN entry of a re-registering job is the exception: queue_register
rewrites it in place, and an unreadable `seq` there is re-issued
a fresh sequence (position forfeited). A corrupted `.seq` that
under-reads (a non-numeric `.seq` reads as 0) can issue a
sequence already held by a live file — the two then share a
sequence number and neither blocks the other (the ahead-test is
strictly lower-seq). Journal side: if `journal/.chain` is lost,
the journal restarts its chain from GENESIS at the next write —
a chain verification that fails at a segment seam is a `.chain`
incident (journal-and-records.md), not proof of forgery.

**Cure.** Let affected jobs re-register (their next slice does
it) and watch one full grant cycle. Quarantined and invalidated
entries do not come back by themselves — their drivers relaunch
under the same job-id and register fresh. If `.seq` is corrupt,
the safe repair is operator-set `.seq` to the max live `seq` via
the same tmp+mv shape, recorded in the lane record — never
while jobs are mid-registration if it can be avoided; a broker
invocation's `.qlock` makes a careful repair safe.

## 5. Full filesystem in the broker home

**Symptom.** Submissions fail at once with
`event=registration_failed reason=queue-store-unwritable` on
stderr and broker exit 2; the journal gains `registration-failed`
lines; or broker invocations fail to write summaries/traces.

**Read.** `df -h` on the broker home's filesystem (primo root —
the standing ≥100 GiB threshold watch covers it); `du` of
`runs/` (the trace archive grows unboundedly); primo root
threshold reports.

**Cause.** `queue_register` failing (mkdir/flock/write — a full
disk fails the same syscalls as a read-only store) returns 1 and
the gate FAILS the submission with the named error — exit 2, no
fallback, no half-registered job (the entry write is tmp+rename,
so a failed write leaves the old entry or none). Jobs submitted
in the window did not run at all; there is no never-queued run
to account for. Summaries/traces failing to write lose the
run's record, not the run. The wrapper does not retry exit 2 —
the failure is loud at the lane immediately, by design.

**Cure.** Free space by the standing rules (regenerable caches,
E-21-clean seats — never broker state), then prove the queue
path again with `broker-smoke.sh` plus one queued probe pair.
Relaunch the failed submissions under their SAME job-ids; the
journal's `registration-failed` lines are the list of what never
ran.

## 6. Split admission (two jobs running that both claim the slot)

**Symptom.** Two heavy jobs observably running at once under
global serialization.

**Read.** `holders/global` (ONE record — which job?),
both jobs' summaries (start, slot, admitted peaks), the global
lock's holder via the process table.

**Cause.** There is intentionally no single broker daemon, so
"split-brain" cannot mean two brokers-in-general — dozens of
broker processes waiting is the design. Grant-to-admission is
serialised by the single-instance **admit mutex** (`queue/.admit-lock`,
fd 4): a gated broker passes its gate only while holding it, and
releases it at the admission point, once the global lock and
holder records carry the invariant — so two gated brokers cannot
both be between grant and admission. Admission itself is then
serialised by the global flock, held by the admitting broker
for the run's life, plus the live-holder scan. Two concurrent
runs therefore mean one of: (a) one of them never went through
the broker (a lane ran heavy work unbrokered — a discipline
breach, not a broker bug); (b) one is a pre-amendment or
driver-bound mesh serve riding its driver's slot (named
exceptions — check class/mode in the holder record); (c) a
broker was started against a DIFFERENT broker home
(`BROKER_BIN` / a copied script tree — the copies share nothing,
including the mutex).

**Cure.** Identify which of (a)/(b)/(c) from the records before
touching anything; (b) is not a defect. For (a)/(c), the cure is
at the lane, not the broker: the run is unbrokered work on a
brokered box — stop it or let it finish as an operator call,
and record it. Never "fix" this by editing locks.

## 7. Reboot with a non-empty queue

**Symptom.** Primo rebooted while jobs waited; afterwards the
queue looks wrong, or jobs report odd positions.

**Read.** `queue/` (survived — it is on disk), `queue-status`
live column, the journal (`queue-invalidated` lines), `.seq`,
`holders/`.

**Cause / behaviour.** Registrations persist across reboot;
their processes do not — and every registration carries the
boot_id of the boot that wrote it. The first gate pass after a
reboot runs the boot check: every entry whose boot_id is foreign
(or missing — unknown provenance) is EXPLICITLY invalidated:
removed, journalled `queue-invalidated`, and named on a
contention line. Never silently trusted, never ambiguous — the
post-reboot queue is explicable from the journal alone. (The
lease/token reap still exists for same-boot deaths; it is no
longer the reboot mechanism.) `.seq` persists, so post-reboot
registrations continue the sequence — no position is ever
reissued while its file survives. Flock locks do not survive
reboot, so no lock state can wedge; stale holder records are
reaped as in entry 2, and a dead holder is journalled
`holder-crash`. A pre-reboot job's driver relaunches under the
same job-id and registers fresh — that is correct: a reboot ends
every wait.

**Cure.** None, beyond verifying the `queue-invalidated` lines
and an eventually-empty-or-live queue. If a pre-reboot job must
run, its driver relaunches under the same job-id.

## 8. Starvation — a job waits forever (standing symptom)

**Read.** The job's `queue-wait` lines: `queue_position` over
time; who is ahead (`queue-status` + their summaries).

**Causes, in order of likelihood.** (1) The job keeps being
relaunched under NEW job-ids (entry 3) — its position resets
each time; the queue files of its dead generations tell the
story. (2) A RAM-blocked head (entry 9) — the whole line is
stopped, by design. (3) A dead, corrupt, or foreign-boot
registration ahead that has not been swept yet (entries 1, 4,
7) — bounded by the next gate pass (boot check + reap), check
the journal lines. (4) The job's own peak + 12 GiB exceeds what
the box ever has free while others run — its field-clear test
only passes on an empty box; that is the feasibility/margin
arithmetic working, and the fix is scheduling, not the broker.

## 9. RAM-blocked head (standing symptom)

**Symptom.** Nothing admits although the box looks idle-ish;
the head job's peak is large.

**Cause.** STRICT FIFO: no overtaking, including past a
RAM-blocked head (user's design call in the 2026-12-21
commission). The head waits for MemAvailable ≥ its peak + 12;
every job behind waits for the head. Metric 4 alerts at
≥ 3600 s waited name the head and the holder — that alert is
the escalation path, not an error.

**Cure.** Operator choices only: free memory (finish/park what
holds it), wait, or withdraw the head job (its driver stops;
its deregistration unblocks the line). Reordering the queue by
hand is not an available act — there is no tool for it, by
design.

## 10. A job ran but has no queue history (standing symptom)

Under v2 this is a small, closed set — there is no fallback
admission any more, so a gated submission that cannot register
does not run (entry 5). A run with no journal lines for its
job-id was: (a) a driver-bound mesh serve — it never queues, by
design, and its records are the mesh ledger + its summary; or
(b) pre-v2 history (the v1 build's registration-failure fallback
could run a job never-queued; those runs are dated before the
v2 cutover journal line, `jseq=1 event=cutover`, 2026-12-21
08:52 PT); or (c) not this job-id at all — a renamed relaunch
registered under a different id, and the journal holds the
story under THAT id (entry 3). Treat any claim about the
"position" of a run in class (a) or (b) as unfounded.
