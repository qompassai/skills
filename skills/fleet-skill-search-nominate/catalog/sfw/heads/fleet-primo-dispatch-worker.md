---
name: fleet-primo-dispatch-worker
description: Dispatch primo workers at maximum useful parallelism inside one consolidated worktree per task in persistent mode, primo-only with hatch held to records and coordination and its space guard proven against planted stale caches, with shared-target staging and an aggregate disk budget, plus preflight uptake, phase signalling, drift checks, checkpoint handover, and authorization carriage naming the whole content set a lane will read so execution-risk stops are discharged once instead of re-asked per lane or per file. Use when seating lanes, widening a fan-out, replacing a stopped worker, choosing clone versus worktree seats, sharing a cargo target, retiring seats, migrating hatch-resident work to primo, or dispatching under a standing authorization window.
metadata:
  content_label: sfw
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


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-primo-dispatch-worker/SKILL.md (~8243 est. tokens)
