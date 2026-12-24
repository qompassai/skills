# Census procedure — enumerating a dead pass's state

The enumeration Step 1 of `fleet-lane-recovery-run` runs. Order
matters: observe everything before touching anything, because the
census itself must not become a second misreading (a census that
checks out a branch or cleans a tree has already destroyed the
evidence it came for).

## Ground rules

- **Read-only until attribution is complete.** No checkout, no
  build, no cleanup, no process kill during the census. A live
  process is recorded, not stopped; stopping it is a recovery act,
  taken after attribution, on the record.
- **Machine .** The census runs on the machine the dead
  pass's brief named. Cite every path with its machine (the authoring machine vs
  the workstation): a bare `~/...` is ambiguous across machines
  and has misdirected recoveries before.
- **Reload, don't relay.** Artefact state is read from the files
  on disk (hashes, sizes, mtimes, `git log`/`git status` against
  the actual checkout), never from the dead pass's last message,
  a summary, or a board entry. Where a record claims a hash or a
  tip, the census re-derives it.

## The enumeration

1. **Identity of the dead pass.** Pass id, its brief (the brief
   file, not a paraphrase), its commission, its named seat, its
   target repo and branch, its record path. Everything below is
   scoped by these; a census of the wrong seat is worse than none.
2. **Reporting surfaces.** The record path: present or absent,
   sealed or draft, and where its content stops. The pass-status
   store / pass-beat board entry: last beat, last phase. Absence
   here is an observation to report, not a conclusion.
3. **Seat.** List the seat directory recursively (names, sizes,
   mtimes). Note staging files, scripts, logs, and worktrees by
   name. A seat created minutes before the task died, holding only
   a worktree, is the scaffold signature.
4. **Repo state.** For the target repo: `git worktree list`;
   for each worktree, its branch and `git log -1` tip; the
   branch's upstream state (pushed or not, by remote read where
   the claim matters); `git status --porcelain` per worktree,
   kept per-worktree — dirty paths are attributed in Step 2, and
   dirty paths in a *shared main checkout* are presumed another
   pass's until attributed otherwise.
5. **Target files.** Each file the commission named: present or
   absent; if present, size, mtime, and hash where a record or a
   gate pins one. Partial files (truncated writes, half-applied
   edit sets) are named partial with the evidence.
6. **Processes.** Processes matching the task's seat, repo, or
   known job names (builds, brokered jobs, watchers, servers).
   For each: pid, command line in substance, start time. A live
   brokered job means the task's work may still be advancing
   without it.
7. **Children.** A coordinator's children are tasks too: list
   them with their states. A wedged coordinator with eleven
   completed children and one errored child is a different
   recovery from a wedged coordinator with nothing.

## What the census proves

- Presence, tips, hashes, mtimes, process liveness: **proven**,
  citable in the recovery report.
- "Nothing was done": proven **only** when every surface above
  was enumerated and empty — no seat, no branch, no worktree, no
  target files, no processes, no children with artefacts. Any
  surface not enumerated is named as unenumerated in the report;
  the negative claim extends exactly as far as the enumeration
  and no further.
- Content behind an approval fence or any other access boundary:
  **not proven either way** — the census reports the boundary and
  the artefact's existence, and the content's attribution stays
  `unverified` until the fence lifts.
