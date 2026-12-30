---
name: game-playthrough-seahawk-end-to-end
description: >-
  Play a clean-room game build end to end through Seahawk's brokered computer
  use (observe -> ground -> act_verified, decide()-gated, op-logged) as
  closure-grade play evidence: seat the build on an isolated Xvfb display with
  an EWMH window manager, register it in a seahawk config, drive it with a
  driver harness, keep a run journal, and land the evidence package (op log
  hash, frame manifest, coverage statement, outcome class). Use when a game's
  closure needs its Seahawk playthrough under the 2026-12-23 ruling (every
  game's closure includes a Seahawk end-to-end playthrough; scripted
  transcript gates are mechanism evidence only), when planning an
  agent-plays-the-game session, or when a play gate is challenged as not real
  play. Hard gates: brokered surface only (no raw floor, no xdotool, no
  unbrokered input), isolated seat only (never the user's live session), and
  the input-model gate — poll-based keyboard builds are BLOCKED-INPUT until
  the broker grows a key-hold; do not burn a seat on them.
metadata:
---

# Seahawk end-to-end playthrough — brokered play as closure evidence

## When this applies

A clean-room build exists (native Linux build of record, hash-pinned
by its closure or bank) and the closure needs play evidence stronger
than a scripted deterministic session: an agent actually playing the
built game from start to an ending through the game's real input
path, inside Seahawk's gated broker surface. user ruling of record
(2026-12-23 06:40 PT): every game's closure includes this
playthrough; the scripted transcript gates stand as mechanism
evidence only.

Not this skill: scripted `--play`/replay gates (mechanism evidence),
engine-adapter scripting (`godot.run_script`, `unity.run_method` —
that is scripting the engine, not playing the game), or any session
on the user's live display/editor/terminal.

## The surface (of record)

Seahawk's S4 host-GUI provider + S5 vision tools, per the seahawk
skill (`ai-mcp-mcp-skill-over-mcp-async-operate-seahawk`):

- `gui.<app>.observe` (read) / `gui.<app>.actuate` (actuate) per app
  registered by the OPERATOR in the broker config (`[[gui.apps]]`,
  window_match on WM_CLASS/title). Registration is policy data; no
  agent-callable registration exists.
- `gui.observe` captures a registered window (frame stored by
  sha256); `gui.ground` turns a target description into coordinates
  (local vision model, or the agent answers the broker's ticket);
  `gui.act_verified` actuates through the actuate gate and verifies
  an `expect` against a fresh capture (max 2 re-ground/retry, then
  refuses — the refusal and both frame hashes are evidence).
- Actuate vocabulary: focus, click, double_click, key, type, scroll,
  drag — window-relative, validated against the window rectangle,
  every actuation bracketed by screenshots whose digests land in the
  append-only op log. Actuate class is default-deny: the app tool
  must be in `policy.actuate_enabled` AND each call carries the
  operator token.
- The generic-GUI floor is NOT a route. Brokered surfaces are the
  computer use; no xdotool/ydotool/raw X11 actuation at any point.

## Gate 0 — the input-model gate (run before any seat work)

Classify the build's input model from its source, and cite the
lines in the run plan:

- **Poll-based** (per-frame key-state sampling —
  `Input.is_physical_key_pressed`, `is_key_pressed`, state reads):
  broker key actuation CANNOT play it. The broker's key action is a
  zero-duration tap (XTest KeyPress+KeyRelease, single flush —
  seahawk `src/gui.rs` `press_keysym`); a state poll never samples
  it. Proven on boragon-fighter (pilot, 2026-12-23: 15 point-blank
  attack taps = zero damage; F5 polled every frame never fired).
  Disposition: **BLOCKED-INPUT**. The cure is a bounded key-hold on
  the broker surface (key action with capped `hold_ms`, or
  key_down/key_up actions) — a seahawk change, commissioned
  separately. Never route around the broker.
- **Event-driven** (discrete input events: GUI clicks, key events in
  callbacks, ADV/menu advance): taps and clicks are real input.
  Playable today.
- **Mouse-driven**: playable today (click/drag; button state spans
  the drag's separate requests).
- **Terminal-class builds**: playable today via the terminal-window
  adaptation (§ Procedure step 2b) — a terminal emulator consumes
  key EVENTS, so broker taps type real characters into the PTY
  regardless of how the game itself reads its stdin.

A poll-based title does not get a seat. Its closure carries the
BLOCKED-INPUT disposition and the named cure.

## Procedure

1. **Run plan first** (in the title's record, before the seat):
   build pin (path + sha256, from the closure/bank), input-model
   class + source evidence, the game's structure in its own terms
   (screens/levels/matches/chapters), the END definition (ending
   screen / full clear / slice end — a slice end is claimed as
   slice-complete, never game-complete), the recovery list, and the
   bounds (wall-clock cap, default 45 min; broker-call cap,
   default 600).
2. **Seat** (primo, per title+date:
   `~/.local/share/pax/seahawk-playthrough-<title>-<date>/`):
   a. Xvfb on a free seat-private display. Verify with `xrandr`:
      current size == framebuffer size, and the game's window will
      fit inside it (Xvfb's RANDR output mode can exceed the
      requested framebuffer; an off-frame window makes the
      broker's root-crop GetImage fail BadMatch).
   b. An EWMH window manager on that display (openbox on primo).
      Without one, `_NET_CLIENT_LIST` is empty and the broker
      reports `seahawk_gui_no_window` for a window that exists.
   c. Seat broker config (0600): fresh agent+operator tokens
      generated on primo (read by the driver from the config,
      never printed/logged), `[[gui.apps]]` registering exactly
      the build under play, `policy.actuate_enabled` naming
      exactly `gui.<app>.actuate` + `gui.act_verified`, op log
      path inside the seat. The deployed broker config is never
      edited for a playthrough.
   d. Driver harness (stdlib Python pattern in
      references/seat-recipe.md): spawns the broker on the seat
      config, performs the modern-era `server/discover` handshake,
      executes a command queue (one broker call per command),
      saves every returned frame under `frames/`, appends results
      to the run transcript. EVERY request's `params._meta`
      carries the era protocol fields — not just discover; the
      era guard refuses `tools/list` without them.
   e. Copy the build into the seat (bank copies are read-only;
      verify the hash after copying). Launch it on the seat
      display; first `gui.<app>.observe` confirms window match
      before any actuation.
3. **Play loop** (the only loop): observe → read the frame →
   decide → act → observe. Prefer `gui.act_verified` with an
   `expect` for UI transitions (menus, prompts, start buttons);
   use `gui.<app>.actuate` for gameplay input. Decide from the
   current frame, never from memory of an earlier one.
   2b. **Terminal-class adaptation**: run the build inside a
   terminal emulator window on the seat display (xterm), register
   the TERMINAL as the gui app, and play by `type`/`key` through
   the broker. Same evidence standard; the coverage statement
   names the presentation class (terminal) — the adaptation does
   not upgrade it.
4. **Journal as you go**: seat `journal.md`, one entry per beat —
   game state in the game's own terms, intent, action, observed
   result. Never reconstructed afterwards.
5. **Failure handling (bounded)**:
   - STUCK: 3 consecutive beats with an unchanged post-action
     frame digest and no journal progress (excluding known-animated
     screens named in the plan) → one recovery from the plan's
     list; if that also changes nothing, end as STUCK.
   - BLOCKED-UI: `gui.act_verified` refusing twice on one
     transition → re-plan from a fresh observe, max 2 re-plans,
     then end as BLOCKED-UI with the refusal evidence.
   - EXITED: game process/window gone → one confirming observe;
     end as EXITED with the game's own seat logs attached.
   - CAPPED: wall-clock or call cap hit → end as CAPPED; the
     journal stands as the coverage record.
   - BLOCKED-INPUT: discovered mid-run (taps demonstrably not
     registering — e.g. a polled reset key never fires) → stop,
     disposition per Gate 0. Do not thrash.
   Broker refusals are evidence, never routed around.
6. **Teardown**: stop the driver (the broker exits with it), stop
   the game, the WM, and Xvfb; verify no seat process remains.
   The user's session was never attached; nothing is left
   running in it or anywhere else.
7. **Evidence package** (banked with the title's closure):
   `journal.md`; `oplog.jsonl` + its sha256; `frames/` + a digest
   manifest (cross-check: frame files' sha256 == the broker's
   op-log frame digests); `run-summary.md` — build pin, seat/
   display, broker config hash (tokens excluded), start/stop,
   outcome class (ENDED / FULL-CLEAR / SLICE-COMPLETE / STUCK /
   BLOCKED-UI / BLOCKED-INPUT / EXITED / CAPPED), endings reached,
   and the coverage statement: content traversed vs the game's
   whole content in the closure's census terms, and what was NOT
   traversed. Evidence lives in records as logs/transcripts/
   hashes; frames are working evidence, not user-evaluation
   material (no construction-class visuals for the user —
   ruling 2026-12-23 03:53 PT).

## Per-engine notes

- **Godot (graphical)**: window title = project name
  (`application/config/name`); WM_CLASS matches it. Builds that
  poll `Input.is_physical_key_pressed` are Gate-0 BLOCKED-INPUT
  (pilot-proven); builds using `_input`/`_unhandled_input` events
  or Godot GUI are event-driven. F5-style debug resets are game
  input like any other key.
- **Godot/Unity terminal or text builds**: terminal adaptation.
- **RPG Maker MV/MZ interpreters (terminal)**: terminal adaptation;
  the coverage statement must name interpreter limits (e.g. no
  passability model) where the record states them.
- **Graphical RPGs (tile movement)**: dialogue/menus are
  event-like; held-key map movement is poll-class — classify per
  build at plan time; a mixed verdict plays the event-driven beats
  and dispositions traversal honestly.

## Pilot of record

Boragon Fighter (Baragon Doll clean-room build), 2026-12-23:
session machinery fully proven (hash-chained frames cross-checked
byte-identical), one match traversed to its WINS end state under
broker observation, play agency BLOCKED-INPUT (poll-based build;
see Gate 0). Record + evidence: hatch
`~/workspace/seahawk-playthrough-20261223/` (RECORD.md +
pilot-evidence/, op log sha256
bf884a4f83c607adbf76928fb475b6894225aebafbedbac3b2c3ef8cafbc629a).
