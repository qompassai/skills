---
name: fleet-primo-dispatch-worker
description: Dispatch primo workers at maximum useful parallelism inside one consolidated worktree per task in persistent mode, with shared-target staging and an aggregate disk budget, plus preflight uptake, phase signalling, drift checks, checkpoint handover, and authorization carriage naming the whole content set a lane will read so execution-risk stops are discharged once instead of re-asked per lane or per file. Use when seating lanes, widening a fan-out, replacing a stopped worker, choosing clone versus worktree seats, sharing a cargo target, retiring seats, or dispatching under a standing authorization window.
metadata:
  domain: infrastructure
  content_label: privileged-ops
---

# Primo Worker Dispatch

## Lane-killers of record (added 2026-12-01, U-DIVER; source: `~/AGENTS.md`)

Three rules proven by lanes that actually died. Check all three at
preflight, before the traps in "Run preflight" are reachable.

- **Turn budget — set `PAX_MAX_TURNS` explicitly on every dispatch
  path.** Proven 2026-11-25 ("integfix killed twice"): primo-dispatch's
  default was 25 and silently capped build lanes mid-work. The wrapper
  default is now **150**, and every dispatch path — manual, wave, and
  queue driver — sets the budget explicitly; never rely on the
  default. Diagnostic for a lane that "finished" suspiciously fast:
  check the tail of its output file (`/tmp/pax-<name>-out.txt`) for
  **"Reached max turns"** before any other diagnosis.
- **Heavy lanes need a bespoke settings profile at a literal path.**
  Proven 2026-11-25 ("two lanes lost to it"): the stock `worker`
  profile (worker-settings.json) is a narrow cargo/Lua profile and
  `orchestrator` is cargo + read/write + tmux-readonly — **NEITHER
  runs a Blender/Python/Unity lane**. Heavy lanes dispatch with
  `PAX_CLAUDE_SETTINGS` set to a **literal path** to a bespoke
  per-lane settings file (of record: factory-v3-settings.json for
  Blender/Python lanes, rig-smoke-settings.json for Unity lanes,
  vivienne-proof-settings.json for GPU-eval lanes). Check the profile
  against the brief's tools **before** dispatch; a heavy lane under a
  stock profile strands at pre-flight.
- **Lane-start traps — folder trust and the cold-agent pinentry.**
  (a) Folder trust (proven 2026-11-17): the Claude Code folder-trust
  prompt's default focus is "No, exit" — a bare Enter kills the lane
  instantly and looks like a crash. Confirm with **Down then Enter**,
  then verify the prompt shell is live before pasting the cue.
  (b) Cold-agent pinentry (proven 2026-11-17): a fresh tmux pane's
  shell startup runs `pass` lookups; with the GPG agent cold,
  pinentry-tty grabs the pane before Claude starts and **eats a pasted
  lane cue as a passphrase attempt**. Recovery: Ctrl+C the pinentry
  (never enter a passphrase for a lane; unlocking is the user's act), get a
  clean prompt, launch Claude manually, Down+Enter the trust prompt,
  verify the input shell is live, paste the cue only then. A second
  pinentry can spawn after Claude starts from the same startup call —
  kill that pinentry PID directly; its gpg call fails harmlessly.
  Post-exit variant (2026-11-21): a pinentry prompt on a dead lane's
  pane may be launcher debris (`exec bash` startup lookups), not the
  cause of death — diagnose from the lane's audit/output record
  before blaming the visible prompt; launching unattended harnesses
  with `PASSWORD_STORE_GPG_OPTS="--pinentry-mode error"` exported
  makes pass/gpg calls fail fast instead of prompting.

## Consolidated worktree, max agents, persistent mode (user, 2026-12-29)

The user's words: "dispatch max agents in single consolidated
worktrees in persistent mode per task to accelerate progress."
The standing dispatch shape is **maximum useful agents inside one
consolidated worktree per task, in persistent mode**: one worktree
per task (never a per-leg clone or worktree fan-out for slices of
the same task), the widest useful parallelism inside it under a
coordinator that gates the work, and the task runs until its full
scope closes ADOPT or NOT ADAPTED — never ending at a slice
boundary. A stopped or dead worker is **replaced in place inside
the same worktree**, from its record and checkpoint, not re-seated
elsewhere. This supersedes the older one-worker-per-seat reading
of single-focus: single-focus now binds the task and its worktree
(one holder of record, one gated scope), while agents inside the
task share the worktree under an explicit partition — named file
or module ownership per agent, no two agents writing the same
files, and a named integrator for anything both claim. An
unrelated second job never stacks into a live task's worktree; it
gets its own consolidated worktree, subject to the seat and disk
budget below, or queues behind the holder's checkpoint. The primo
heavy broker still admits one heavy job at a time across all
classes, so max agents accelerates preparation, verification and
everything off the heavy slot; it never licenses parallel heavy
builds past the broker, and the aggregate budget still gates how
many task worktrees exist at once.

## Run preflight before dispatch

- Verify primo state fresh before writing the brief, using `~/workspace/bin/primo-ssh` for every primo check and never plain ssh.

- Check the target repo HEAD, worktree path and dirty state on primo, and confirm the dispatch workdir is the primo path rather than a sandbox path.

- Provision a per job permission profile before dispatch that allowlists the exact commands the brief needs, because the shared worker profile stops cleanly at the first unlisted command such as python3 or a release tool.

- Stage the brief in a durable workspace file rather than in /tmp, which can be cleared between turns.

- Confirm the task's consolidated worktree and its holder in the focus record before dispatching: agents joining the task share that one worktree under a named file-ownership partition, and no unrelated job is live in it. Parallel tasks on their own worktrees under a gating coordinator are the fan-out case, budgeted below.

- Check the aggregate seat and disk budget below before creating any seat or widening a fan-out, and record the numbers in the focus record.

- Confirm the brief carries its authorization block verbatim, with scope, clock and exclusions, and names the whole content set the lane will read, as the next section requires.

## Carry the authorization in the brief; handle execution-risk stops in aggregate

On 2026-12-28 the same execution-risk check stopped lane after lane
on the same project content coming back from primo — seven child
lanes at seat creation on one torogao tree state, one item three
times across successive lanes — and each stop was brought back as
its own fresh decision until the user ruled blanket authorization
for all execution-risk instances, all models, through the window's
Friday deadline. The failure was not any lane stopping: a lane that
meets a fresh safeguard notice in its own session stops, always.
It was briefs carrying authorizations as paraphrase or not at all,
and identical stops escalated one by one instead of in aggregate.
The next day proved the finer mechanism: the flag follows content
per file, so an approval naming one record file cleared that file
and the next unnamed file in the same record stopped the next
lane — one programme took four successive go-aheads for its four
record files (grill record, programme file, baseline, build
report), each tap naming only what the last stop had revealed.

- **Every brief carries an authorization block, verbatim.** Quote
  the user's ruling in his words, with its scope (which content,
  which acts, which models or lanes), its clock (when it expires
  and what happens then), and its named exclusions. A paraphrase
  ("the user approved this work") is not carriage: the successor
  lane cannot tell what was actually granted, so it stops and the
  question returns. Never broaden the quote in the carrying, and
  never carry an expired ruling as if it still stood.

- **Name the whole content closure before asking or dispatching.**
  Census every file, record, tree and clone the lane will read or
  inspect to do the work — the full record set (programme, grill,
  baseline, build report and their siblings), the trees it will
  inspect, and the artefacts it will act on — and name that whole
  set in the one go-ahead question and in the brief's
  authorization block. When a stop reveals one flagged file, census
  its sibling files in the same record or tree before re-asking;
  never bring the user a sequence of per-file taps, each naming
  only the file the last lane tripped on. One discharge covering
  the whole closure is the aggregate rule applied at file grain,
  and persistent-mode replacement makes it load-bearing: every
  replacement lane re-reads the record, so an unnamed sibling file
  stops every replacement in turn.

- **A stopped lane is terminal; re-dispatch fresh, do not resume
  it.** When a lane stops at a safeguard notice in its own session,
  that session is done — do not steer it past the notice, do not
  ask it to proceed on the carried authorization, and do not treat
  the carried ruling as overriding a notice that fired fresh in
  that session. The coordinator re-dispatches a fresh lane whose
  brief carries the ruling verbatim, and the fresh lane works
  under it from its first step. The stopped lane's report is filed
  as the record of where it stopped, not re-litigated. Fresh
  re-dispatch still obeys the consolidated-worktree shape and the
  seat and disk budget below: the replacement works in the task's
  same worktree under the same partition, and a class of stopped
  lanes is never re-dispatched as a whole queue at once.

- **Aggregate identical stops; escalate once, by class.** When
  several lanes stop on the same content class and the same check,
  that is one decision, not one per lane. Batch them: name the
  class, the lanes it holds, and the exact step a ruling would
  cover, and put that single question to the user. Bringing the
  same check back lane by lane, session by session, burns the
  user's attention on a decision he has already made in substance
  and is the failure this section exists to prevent.

- **Escalate only what the standing ruling does not cover.** Inside
  a live authorization window, a stop on content and acts the
  ruling names is handled by fresh re-dispatch, not by a new ask.
  A new ask is owed when the content class is new, the act is
  outside the ruling's scope, the ruling has expired, or the step
  is one the user reserved to himself (physical acts only he can
  do, purchases, submissions, eye and ear verdicts). Name which of
  those makes it a new decision; "a check fired" alone, inside the
  window and inside scope, does not.

- **Prefer finishing small mechanical steps where the approval
  sits.** When the remaining steps are small, fully specified and
  inside the approved scope (a named file move with its hash
  cited, a drafted ledger entry written verbatim), the coordinator
  who holds the user's go-ahead does them directly and verifies,
  instead of dispatching a fresh lane that must re-read the
  flagged record and stops on it again. Dispatch fresh when the
  work is large, staged, or needs its own worktree; do not use direct
  finishing to widen scope past what was approved.

- **Record the stop class in the focus record.** Each execution-risk
  stop is logged with its content class, the exact file or tree
  that flagged, the rest of the closure census, the lane, and its
  disposition (fresh re-dispatch under the ruling, batched into a
  class decision, or parked as outside scope), so the next
  coordinator inherits the pattern instead of rediscovering it one
  stopped lane at a time.

## Seat the fan-out inside a disk budget (added 2026-12-26, the 414 GB clone seats)

On 2026-12-26 primo's root disk hit 100% (about 2 GB free): the
seat tree alone measured about 414 GB of fresh full clones,
fifty-plus seats at 6 to 8 GB each once built. Sources were
truncated mid-transfer, gates died on no-space, and three
emergency retirement passes followed. Each seat's isolation reason
was sound; the aggregate was unmanaged, because retirement was
batched and nobody tracked the running total. The user ruled the
cure the same day: worktree seats plus one shared target per repo.
The shared target then produced its own defect that evening
(below), so both halves bind together.

- **Budget the aggregate before widening any fan-out.** State the
  live seat count, the measured seat-tree size, free space on the
  target filesystem from a fresh `df`, the projected cost of the
  new seats at built-seat size, and the standing free-space floor
  (100 GiB on primo root at this writing; verify the current floor
  rather than remembering it). Per-seat isolation being sound does
  not make the total safe. If the projection breaches the floor,
  do not seat the new lanes: retire landed seats, seat on a
  filesystem with room, or narrow the fan-out first. Check `df`
  before any new seat, never after the disk fills.

- **Default seat model: one consolidated git worktree per task off
  the existing mirror, plus one shared cargo target per repo.**
  One clone per repo (the mirrors that already exist) and one
  worktree per task give the task its own files, index and HEAD
  over one shared object store, with max agents inside it under
  the partition above; slices of one task never fan out into
  per-leg worktrees or clones. That
  is git-native sharing, not a reflink, hardlink or copy, so the
  no-reflink copy rule is untouched; do not shrink clone seats with
  reflinks or hardlinked clones instead. A fresh worktree seat
  measured 13.5 MiB against 7.81 GiB for a built clone seat, and
  two proof worktrees built green into the one shared target with a
  planted divergence and no cross-contamination. A full clone per
  task is now the exception: the brief names why a worktree cannot
  serve (for example work that must not touch a shared object
  store) and the aggregate budget carries its built size. Git
  refusing to check out a branch already checked out in another
  worktree is a guardrail, not a defect to route around.

- **Seat through the seat tool, and verify its current modes on
  primo first.** Primo `~/.local/bin/pax-seat` carries the worktree
  mode and the stage step below; retirement was still a manual
  two-step at proof time, with a remove mode named as follow-on.
  Read its current help on primo before dispatch rather than
  assuming a mode exists, and keep every removal under the standing
  removal discipline: dirty, governed, banked or in-use seats are
  excluded by name, and freed space is reported as exclusive bytes.

- **Never gate or execute from the shared target's plain-named
  artefact path.** Cargo fingerprints keep compilation correct, but
  artefact identity in a shared target is last-writer-wins: on
  2026-12-26 a test binary linked a sibling lane's library, and the
  reproduced mechanism was a chained stage in a separate job that
  never re-ran cargo to restore the plain-named binary slot a
  sibling had overwritten. Build in the task's worktree, then stage
  the binary into an agent-private `bin/<agent>/` inside it with
  hash verification (the `pax-seat` stage step, proven 13/13 under
  concurrent sibling rebuilds) and run gates against the staged
  copy. Agents sharing one consolidated worktree never stage into
  a common `bin/`: that recreates last-writer-wins inside the
  worktree. Only the named integrator promotes a staged binary to
  a shared path, after its gate passes. The subtler
  in-build freshness mixing from the first incident was not
  reproduced and is not claimed cured: a gate that needs immunity
  from sibling builds uses a lane-private target, and its brief
  says so.

- **Retire seats as their landings verify, in passes.** Retirement
  batched behind a later cleanup is how fifty seats accumulated.
  A live lane's seat is not migrated mid-flight; seats created under
  an older model retire as their lanes land, and every new seat
  uses the consolidated-worktree model. Non-clone
  seats (extraction trees, play seats, evidence) are unique data,
  not copies, and were not the bulk of the 414 GB, but they still
  count in the aggregate budget.

## Toolchain-of-record clause (added 2026-12-08, Night Hardening T-B)

Every brief that commissions writing or editing code in a language with a
`local-tiger-style-<lang>` skill carries, beside the style-guide load line,
an explicit **toolchain clause** naming that language's tools of record —
LSP, formatter, linter, SCIP indexer where the skill names one — taken from
the matrix of record at
`~/workspace/night-hardening-20261208/T-B/MATRIX.md` (per-language rows:
tool, host, installed version, live-probe verdict, upstream latest, drift).
The clause names the exact gate commands the lane must run before its work
is called done, of the shape: formatter check on the touched files
(e.g. `rustfmt --check`, `shfmt -d`, `ruff format --check`), the linter at
the guide's severity (e.g. `cargo clippy -- -D warnings`, `shellcheck`,
`ruff check`), and LSP diagnostics clean for the touched files where an
LSP is named. The lane's record states **what it actually ran** — command,
host, and verdict per gate — not merely that the style guide was loaded.
A brief for a language whose matrix row shows the named tool
NOT-INSTALLED or BROKEN on the dispatch host names that gap in the brief
itself (the lane then works without that gate and the record says so);
silently omitting the clause is a brief defect of the same class as an
unnamed verifier.

The matrix is kept honest by re-running the census harness at
`~/workspace/night-hardening-20261208/T-B/harness/` (`probe_versions.sh`
for presence/version on a host, `func_probe.sh` + `lsp_probe.py` for live
capability probes: formatter checks on the bundled samples and LSP
`initialize` handshakes) — fleet machinery verifying the fleet: skill-named
tools against live host surfaces, drift re-derived rather than remembered.
A lane that finds a matrix row wrong on the machine corrects its record
and flags the row for the coordinator; the matrix is amended from machine
evidence only, never from a tool's reputation.

## Missing-artefact clause (added 2026-12-08, Engram walk item 5)

Every brief that has a lane consume a frozen artefact — a statistics
table, a derived card or server.json, a corpus or census export, a
nano-freeze, a keeper/governing reference, any file another lane froze
and this lane treats as fixed — carries a **missing-artefact clause**
stating what the lane does when that artefact is missing, unreadable,
or replaced by a different version than the brief names: refuse and
stop, degrade along a named path (naming what quality or coverage is
lost), or proceed without it (naming what the work then cannot claim).
The behaviour is declared in the brief, never improvised mid-run; a
lane that meets a missing artefact its brief did not provide for stops
and reports it as a brief defect, of the same class as an unnamed
verifier. (Source: the channel-dropout lesson of the weights-as-code
preprint review, `~/workspace/engram-weights-as-code-review-20261208/REVIEW-AND-PLAN.md`
§B.3 — degradation designed and measured up front, not discovered.)

## Acquire the single focus

- Record one focus entry before dispatch that names the job, the holder, the declared phase and the next checkpoint, and append each change of holder or phase to a structured append only event log.

- Keep Pax on the cross cutting work the user kept in the split, namely deploys, fixes, verification and anything that depends on context only Pax holds, and give dispatched workers partitioned, self-contained slices of the task from written briefs, each slice naming the files that agent owns.

- Require the worker to signal back the HEAD, worktree and capabilities it actually observed at handover, and abort to preflight when any of them mismatch the brief.

- Never stack an unrelated job into a live task's worktree, and never re dispatch a whole queue at once after an interruption (partition and replacement rules above).

## Signal phases and watch for drift

- Require the worker to signal every declared phase change and checkpoint into the focus record as work proceeds.

- Check the focus record within minutes during a live rung rather than waiting for the worker to report, because silent deaths otherwise go undetected for hours.

- Investigate a missed signal as drift, and read the worker output file and the on machine state before concluding the rung failed or finished.

- Keep the file protocol authoritative for safety, and keep any experimental shared attention crate out of the dispatch path until staged offline and live trials earn a larger role on measured evidence.

## Confirm pickup, not just delivery

- Treat a cue, nudge or brief as undelivered until the lane itself proves pickup, with its status file, workdir or early output moving in a foreground check after the cue is sent.

- Verify pickup from the lane own surface rather than from a dispatch receipt, a sent message or a watcher run, and record the pickup evidence and its time in the focus record.

- Treat a successful burn watch, cron run or other monitor as evidence only that the monitor ran, never as evidence that the lane moved, and name the lane stalled when its own output has not moved.

- Re nudge once when pickup is not confirmed inside the declared checkpoint window, then escalate a second failed pickup as a stall rather than leaving the lane sitting at a prompt.

- Reroute the work or take it over personally on a confirmed stall, log how long the lane sat idle, and never report the lane as working or its allowance as burning on delivery alone.

## Detached processes

- Launch every long primo job detached on primo itself, with `setsid` and stdin redirected from `/dev/null`, and its output written to a log file in its workdir, so the job survives the launching channel closing and any agent side service restart instead of dying with the session that started it.

- Record the PID at launch and have the job write a done file when it finishes, then judge its state from the done file and the log output rather than from the launch receipt, because a detached start can report success after the payload has already failed.

- Verify the payload after any background launch, confirming the process exists and its first output or artifact is real before treating the launch as done.

- Stop and wait on a detached job by its recorded PID or its done file only, never by a `pkill -f` or `pgrep -f` pattern that appears in the caller own command line, because the pattern matches the caller own shell and kills it.

- Stop every daemon the session spawned, the GradleDaemon class included, before the session ends, and when a gated queue starves, check own residue first, because a worker own leftover daemons can starve its own queue for hours before any external cause is suspected.

## Hand over by checkpoint and verify every rung

- Close a rung only when the predecessor releases the focus with a checkpoint that names what landed, what gate numbers passed and what remains.

- Accept a rung as complete only when its record exists at the brief-named path carrying its gate verdicts: run the record gate (`fleet-record-gate-check`) over the named record before accepting the checkpoint, because a lane can end with artefacts in its seat and no record anywhere — the TSYOFT schema hunt (2026-12-08) finished, was marked complete, and never wrote its record, so its gates are unclaimable. A verdict other than PRESENT leaves the rung INCOMPLETE: name it so in the accounting, never fold it in as done.

- Verify each rung personally before the next dispatch, running the repo gates and checking the pushed or deployed state rather than trusting the worker report.

- Start the successor from the released checkpoint, and let a rung schedule its successor only after the previous rung has landed and passed verification.

## Record-first, phase-sized rungs (added 2026-12-11, lane-completion integrity)

- **Record-first:** the worker's first act on a rung creates the rung's record skeleton (commission, success criteria, phase list) at the brief-named path; each phase appends to the record and re-seals before the next begins. A worker that dies mid-rung leaves a record naming exactly where it stopped — the takeover (below) starts from that record, not from artefact archaeology.
- **Phase-sized rungs:** no rung carries more than one phase or gate without reporting. Multi-phase commissions split into per-phase rungs gated by the coordinator, as checkpoints inside the task's one consolidated worktree — a rung boundary is a reporting gate, never a seat change or the end of the task, which runs in persistent mode to full-scope close; the two silent endings of 2026-12-11 (typed-plans corpus growth, the all-uncensored-ai build) were both multi-phase single-lane commissions, and neither lost work was in a per-phase programme.
- **Completion contract:** the worker's final message quotes the record path, its seal, and the gate numbers. A completion lacking any of the three is NO-RESULT, and the coordinator runs the record gate on **every** handoff before accepting it — on the handoff, not on memory.

## Take over when a worker dies

- Verify on the machine what a dead or session limited worker actually produced before deciding what remains, because artifacts can exist beyond its last report.

- Finish the remaining steps personally when Pax can do the work, run the gates, and deliver, rather than leaving the work stranded with the dead worker.

- Record the death, its cause and the takeover in the event log so later trial data can score whether signalling and drift checks predicted it.

- A lane stopped at a safeguard notice is not a dead worker to take over by resuming: it stays terminal, and its work continues only in a fresh replacement inside the same consolidated worktree, under the authorization rules above and carrying the whole named content closure. Persistent mode replaces the worker; it never resumes the stopped session, and the task still runs to full-scope close.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a long chain into smaller rungs with one verifiable gate each when a single brief keeps dying at the session limit.

- Trial shared attention tooling in stages, first as an offline shadow read of the event log, then live alongside the file protocol thresholds, and only as the registry if the measured evidence earns it.

- Do the work directly without a worker when the task is urgent, cross cutting or too small to survive a dispatch and verification cycle.

## References

- `references/touch-map.md` (hatch, beside this file) — binaries, paths read and written, seated paths, sibling skills, provisioning. Open with `muse.read` before changing a named path or binary.
- `evals/evals.json` (hatch, beside this file) — nine eval cases: lane-killers, pickup, consolidated-worktree scope, record-gated handover, fan-out disk budget, execution-risk stop aggregation and per-file content closure, with staged task files under `evals/files/`. Open with `muse.read` when editing these rules or grading a dispatch.
- `flake.nix` and `flake.lock` (hatch, beside this file) — provisioning for the touch map's binaries. Open with `muse.read` before changing a provisioned binary.
