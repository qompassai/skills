# Lane traps — incident records

Source of record: hatch `~/TOOLS.md`, "Primo new-lane pinentry trap
(proven 2026-11-17)" and "POST-EXIT DEBRIS VARIANT (corrected
2026-11-21)", plus the primo dispatch rules in hatch `~/AGENTS.md`
(turn-budget rule and dispatch profile rule, both proven 2026-11-25)
and the agent-ID addressing rule (2026-12-20).

## Trap 1 — cold-agent pinentry eats the cue (2026-11-17)

- Symptom: freshly launched lane pane shows `Passphrase:` or
  `Passphrase too long, try 2 of 3`; the program never received its cue;
  the launch looks like a hang or a program fault.
- Cause: pane shell startup runs `pass` lookups; cold GPG agent;
  pinentry-tty (the project's default pinentry since 2026-11-26) takes
  the pane and consumes whatever is typed next as a passphrase attempt.
  Input typed before pinentry's prompt settles is also discarded by its
  termios switch — timing alone cannot save a blind paste.
- Recovery: Ctrl+C the pinentry (never satisfy it — unlocking is the
  user's act) → clean prompt → launch manually → Down+Enter the trust
  prompt → verify the program's live input → send the cue. A second
  pinentry spawned after program start is killed by PID; its gpg call
  fails harmlessly.

## Trap 2 — post-exit pinentry debris (2026-11-21)

- Symptom: a dead harness's pane sits at a `Passphrase:` prompt; the
  prompt gets written up as why the harness died.
- Cause: the launcher ended in `exec bash`; the fresh shell's startup
  `pass` lookups met the cold agent *after* the harness had already
  exited. The prompt post-dates the death and is evidence about shell
  startup, not about the harness.
- Rule: cause of death comes from the lane output file
  (`/tmp/pax-<name>-out.txt`) and the lane's own records. Debris is
  cleared, not diagnosed.

## Trap 3 — trust prompt default and turn-budget deaths

- Folder-trust prompt: focus defaults to "No, exit" (2026-11-17); a
  bare Enter at launch kills the lane. Down+Enter is the confirmation.
- Turn budget: lanes that ended suspiciously fast are checked for
  `Reached max turns` in the output tail before any other theory
  (2026-11-25; the old default of 25 capped lanes mid-work, the
  standing default is now 150 and every dispatch path sets it).
- Profile mismatch: a lane stranded at pre-flight under the default
  `worker` or `orchestrator` profile is a dispatch error — heavy lanes
  need their bespoke `PAX_CLAUDE_SETTINGS` file passed as a literal
  path (2026-11-25).
