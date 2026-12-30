# Queue discipline — the FIFO mechanics as built

Source of record: primo `~/.local/share/pax/heavy-broker/primo-heavy-broker.sh`
(FIFO amendment + addendum build "v2", 2026-12-21; sha256 at
re-grill time in the seat record
hatch `~/workspace/broker-fifo-verification-20261221/GRILL.md` —
broker `26a384c9…`, wrapper `dbd2f755…`, summariser `ada8d02e…`).
Where this file and the script disagree, the script governs and
this file is drift — fix the file.

## The store

`$BROKER_HOME/queue/` — one file per registration, named by job-id,
key=value lines:

```
job_id, class, kind, peak_gb, seq, registered, heartbeat, state,
broker_pid, broker_start, driver_pid, driver_start, boot_id
```

- `seq` — arrival sequence, issued from `queue/.seq` (last issued
  sequence) under `queue/.qlock` (flock -x). The sequence is the
  ONLY ordering input: no wall-clock field participates in order.
- `registered` / `heartbeat` — epoch seconds. `registered` never
  changes after first registration; `heartbeat` refreshes every
  gate cycle and at slice exit.
- `broker_pid`/`broker_start`, `driver_pid`/`driver_start` —
  liveness tokens: a pid plus its /proc start-time, so a recycled
  pid does not verify. A token of 0 or absent is UNVERIFIABLE and
  proves nothing either way.
- `boot_id` — the machine's boot id (`/proc/sys/kernel/random/boot_id`)
  at registration. An entry whose boot_id differs from the current
  boot (or has none) is explicitly invalidated at the next gate
  pass — removed, journalled `queue-invalidated`, and named on a
  contention line (`reason=queue-invalidated`). Never silently
  trusted, never silently dropped.
- Writes are tmp+mv (atomic rename): a reader never sees a torn
  file. Corruption is NOT sanitised away: an entry whose `seq` is
  missing or non-numeric is quarantined by the reap pass to
  `queue/quarantine/<job_id>.<epoch>` and journalled
  (`quarantine`, contention `reason=queue-quarantine`). The
  sanitisation that remains is narrow: at re-registration a
  non-numeric `registered` resets to now and an unreadable `seq`
  is re-issued fresh (position forfeited — it cannot be proven);
  a garbage `heartbeat` reads as 0 and takes the stale path. A
  corrupt `.seq` counter reads as 0, so it can under-issue — see
  the playbook's torn-state entry before trusting positions after
  any hand repair.

## Constants (env-overridable where named)

| constant | value | meaning |
|---|---|---|
| `PRIMO_HEAVY_QUEUE_POLL_S` | 30 s | in-queue check cadence; heartbeat refreshes each cycle (the cycle sleeps in 5 s increments) |
| `PRIMO_HEAVY_QUEUE_SLICE_S` | 1500 s | max wait per `run` invocation; on expiry exit 3, registration + position persist. Expiry is evaluated at cycle tops, so the actual wait can overshoot by up to one poll cycle (observed 2026-12-21: a 20 s slice expired at 31 s) |
| `PRIMO_HEAVY_QUEUE_LEASE_S` | 180 s | heartbeat age beyond which liveness must come from a token |
| `ADMIT_MARGIN_GB` | 12 GiB | admission requires MemAvailable ≥ declared peak + margin (user ruling 2026-12-19) |
| `CPU_MAX_HOLDERS` | 3 | cpu class slot locks (C-4, 2026-12-10 ruling): slots `/tmp/primo-heavy.cpu.lock`, `.cpu.2.lock`, `.cpu.3.lock` — under global serialization one holder runs at a time; slots remain the class-lock layer |
| `REAP_INTERVAL_S` | 300 s | stale-state reaper (waiter intents + holder records) runs at most once per this at broker invocation |

Declared peaks: cpu/cargo 12 GiB default; cpu/cold-compile 12 GiB
(the 2026-12-08 cold trial discharged the 2× placeholder);
cpu/extract — no default, `--peak-gb` mandatory from the job's own
history; GPU classes declare VRAM per card, one holder per card.

## The gate cycle (queue_gate)

0. **Boot check** (`queue_boot_check`): before registering, every
   entry stamped with a foreign (or no) boot_id is invalidated —
   removed and journalled `queue-invalidated` (see the store
   section). After a reboot the queue is therefore always
   explicable from the journal.
1. **Register** (`queue_register`): under `.qlock`, if the job-id's
   file exists with a readable `seq`, keep its `seq` + `registered`;
   else issue `seq = .seq + 1` and stamp both (a file whose `seq`
   is unreadable is re-issued in this branch — its `registered`
   resets too; it cannot prove its old position). Rewrite the file
   (tmp+mv) from the current invocation's fields with a fresh
   heartbeat + tokens + the current boot_id — so a re-registration
   under a changed declaration updates class/kind/peak in place,
   position intact. The outcome is journalled (`register` /
   `reregister`). **If the store is unusable (mkdir/flock/write
   failure), registration returns 1 and the gate FAILS the
   submission: stderr `event=registration_failed …
   reason=queue-store-unwritable`, journalled
   `registration-failed`, exit 2 — no fallback, no half-registered
   job.** If a twin driver's admission consumed the shared entry
   between register and the gate's first check, that is contention,
   not a store failure: journalled `wait reason=entry-consumed`,
   exit 3, and the wrapper retries.
2. **Signal traps**: HUP/INT/TERM while waiting → deregister, exit
   129/130/143. (This deregistration is a plain removal — it is
   the one queue exit that leaves no journal line.)
3. **Driver check**: the gate judges its OWN driver, by the driver
   start-ticks captured at gate entry — never by the entry's
   current tokens, which a twin driver may have overwritten. If
   the driver provably died: if a DIFFERENT live broker tends the
   shared entry, leave the registration intact and exit
   (journalled `deregister reason=driver-dead-shared`); otherwise
   drop the registration (journalled
   `deregister reason=driver-dead`), stderr `event=deregister`,
   exit 3.
4. **Windowed mesh check**: a windowed mesh serve whose window
   closed while waiting → deregister, refuse
   `reason=mesh-outside-window` (a declaration refusal, never a
   conformance strike).
5. **Reap** (`queue_reap`): quarantine bad-`seq` entries (above),
   and remove other registrations that are not live (below); each
   reap logs `reason=queue-reap` with `queue_seq` and
   `heartbeat_age_s` and is journalled `reap-stale`. Journal and
   contention lines are written only when the removal actually
   happened — two racing gates cannot double-journal one reap.
6. **Grant test**: no live registration with lower `seq` ahead
   (`queue_blocker_ahead`) AND field clear (`queue_field_clear`):
   no live holder record, global lock flock-able, class lock(s)
   flock-able, MemAvailable ≥ peak + margin (cpu: admitted holders'
   peaks + this peak + margin). Then the **admit mutex**: flock
   fd 4 on `queue/.admit-lock`; if a peer broker holds it, the
   cycle waits with `reason=admit-mutex`. On grant the journal
   gains a `grant` line (seq, position, peak, MemAvailable,
   margin). The admission path then re-verifies every field-clear
   condition under its own locks before running the job — the gate
   is an ordering probe, never the authority.
7. **Slice expiry**: waited ≥ 1500 s → final heartbeat, contention
   `reason=queue-wait` with `queue_waited_s` + `queue_position` +
   `queue_reason=<block reason>`, journalled `wait` with the same
   reason and inputs, stderr `event=queue-wait`, exit 3. Position
   persists.
8. Otherwise heartbeat and sleep to the next cycle. If the entry
   was consumed by a twin's admission mid-wait, the gate
   re-registers — the new sequence is the back of the queue, the
   honest position for a second run.

## Liveness and reaping

`queue_entry_live(file)` is true iff ANY of:

- heartbeat age ≤ 180 s, or
- the broker token (pid + start-time) verifies, or
- the driver token verifies.

Between slices a live driver's token is what holds the position:
the wrapper sleeps ~45 s between attempts, inside the lease, and
the heartbeat refreshes at re-registration. A registration is
reaped only when it is NOT live by all three tests — a slow but
living waiter is never reaped, and the reaper never reaps the
registration of the job whose gate is running.

## Admission (unchanged by the amendment, still authoritative)

Global lock (`/tmp/primo-heavy.global.lock`) taken before any class
lock; holder recorded in `holders/global`. Per-class locks
underneath. CPU RAM admission sums admitted holders' declared
peaks. The feasibility screen refuses declarations that can never
fit (`reason=infeasible-peak`). The 6 GiB SIGSTOP backstop guards
the run in-flight (MemAvailable-delta accounting) — separate from
the admission margin. Pre-amendment holders (no global lock) still
block new admissions via the live-holder scan until they drain.
Driver-bound mesh serves take no global lock and never queue —
they are the ONLY path with QUEUE_GATED=0, and the only path the
C-3/C-3b fairness machinery still governs. At the admission point
the broker deregisters the queue entry, journals `admit` (class,
peak, MemAvailable, required_kb), and releases the admit mutex —
the global lock + holder records now carry the invariant. At run
end it journals `release` (class, wall_s, exit).

## Named reasons and journal events

Queue-path block reasons (carried as `queue_reason=` on the
contention `queue-wait` line, as `reason=` on the journal `wait`
line, and on the gate's stderr `event=queue-wait` line):

| reason | meaning |
|---|---|
| `not-head` | a live lower-sequence registration is ahead; carries `blocker=<job_id>` |
| `global-held` | a live holder record exists or the global lock is held |
| `class-lock` | this job's class lock(s) are held |
| `ram-floor` | MemAvailable below declared peak + margin; carries `memavail_kb`, `required_kb` |
| `admit-mutex` | a peer gated broker holds `queue/.admit-lock` (grant-to-admission in progress) |
| `entry-consumed` | a twin driver's admission consumed the shared entry before this gate's first check (exit 3; contention, not failure) |
| `driver-dead` / `driver-dead-shared` | this broker's driver died in-queue: registration dropped / left to the live twin broker (journalled `deregister`) |

Contention-log reasons (`reason=`):

| reason | meaning |
|---|---|
| `queue-wait` | FIFO wait slice expired; carries `queue_waited_s`, `queue_position`, `queue_reason`. Excluded from the C-6 Metric 1 refusal count |
| `queue-reap` | a dead registration was reaped; carries `queue_seq`, `heartbeat_age_s` |
| `queue-quarantine` | a corrupt entry (bad `seq`) was moved to `queue/quarantine/` |
| `queue-invalidated` | an entry from a foreign/bootless stamp was invalidated at a gate pass |
| `global-lock` | the global lock / a live holder blocked admission (direct path) |
| `lock-held` | the class lock was held at the admission check |
| `memory` | MemAvailable below declared peak + margin at the admission check |
| `infeasible-peak` | the declaration can never fit the box (feasibility screen) |
| `fairness` | C-3/C-3b fairness refused (aged-waiter priority) — governs only the never-queued path (driver-bound mesh serves) |
| `priority-age-cap` / `priority-lapse` | fairness priority capped / lapsed by age rules |
| `mesh-outside-window` | windowed mesh serve's window closed while it waited in-queue |
| `reap` | the stale-state reaper removed a waiter intent or holder record |
| `driver-outlived` | mesh conformance: a driver-bound mesh serve outlived its driver job — noted in the mesh conformance ledger, serve marked NON-CONFORMING |
| `gpu-wedged` / `gpu-wedged-cleared` | a GPU class was wedged / the wedge cleared |

Journal events (`journal/queue-journal.log`, one line per event):
`register`, `reregister`, `grant`, `admit`, `release`, `wait`,
`deregister`, `reap-stale`, `quarantine`, `holder-crash`,
`queue-invalidated`, `registration-failed`, `cutover`. The
contention log is the authority for the full refusal vocabulary;
the journal is the authority for queue history. New reasons and
events appear in the artefacts first.

## Exit codes

Broker `run`: 0 = job ran (returns the job's own code); 2 = usage
error (before any state) OR registration failure
(`event=registration_failed reason=queue-store-unwritable`,
journalled — no fallback); 3 = never-admitted (declaration
refusal, slice expiry, entry consumed, or driver death in-queue);
4 = guard conformance (the admitted run was stopped by the memory
guard or torn down for mesh non-conformance; summary carries
`fail=`); 129/130/143 = signalled in-queue after deregistration.
Wrapper `run_brokered.sh`: 2 = submission refusal (contract
validation, logged to `refusals.log`) or the broker's 2 passed
straight through (the wrapper retries ONLY on 3); 3 = gave up
after `--max-attempts` (default 600) or a broker refusal on the
final attempt; anything else is the job's own code, passed
through.
