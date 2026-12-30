# Input models and the broker tap — the BLOCKED-INPUT mechanism

## The broker's key actuation (seahawk mirror src/gui.rs)

`press_keysym` (used by the `key` actuate action and by `type`):
sends XTest KeyPress and KeyRelease back-to-back, then flushes
once. The key is therefore down for zero wall-clock duration as
observed by any client that samples state: both events arrive in a
single event batch, and a client processing the batch ends in the
released state.

## Poll-based games never see it

A game that reads input by sampling key state per physics frame
(Godot: `Input.is_physical_key_pressed` in `_physics_process`;
equivalent state reads in other engines) observes the key only if
it is down at a sample instant. A zero-duration tap is down at no
sample instant. Tap RATE does not help: each tap's down-duration
stays ~0, so the per-sample hit probability stays ~0. This is a
mechanism, not a tuning problem.

## Pilot proof (Boragon Fighter, 2026-12-23)

The build polls `Input.is_physical_key_pressed` for all input
(project main.gd, banked source). Two independent negatives in one
session:

1. Fifteen attack taps (11 light + 4 heavy) at point-blank range
   during the FIGHT phase dealt zero damage (opponent HP bar full
   in the next observed frame); the player fighter was KO'd by the
   CPU without landing a hit.
2. In the done phase — where the build polls F5 every physics
   frame to reset the scene — an F5 tap followed by a 24-tap
   burst produced a post-burst frame byte-identical to the
   pre-burst frame (sha256 2ee5f1f4d8ac... twice). No tap of any
   kind registered.

Positive control for the rest of the surface: window resolution,
observe captures (frame digests cross-checked byte-identical
against files), actuation calls accepted and op-logged — only the
key-state path is dead.

## Event-driven and terminal paths are alive

- Event consumers (GUI toolkits, `_input` event handlers, ADV
  advance-on-key-event) receive the KeyPress as an event even in a
  batch; the tap is a real keystroke to them.
- Terminal emulators are event consumers: a broker `type`/`key`
  into an xterm window puts characters into the PTY. A game
  reading lines or single keys from its stdin is therefore played
  through the terminal window exactly as a person at that terminal
  would play it — this is why terminal-class builds are viable
  today while poll-based graphical builds are not.

## The named cure (seahawk lane; not part of this skill)

Add a bounded hold to the GUI actuate surface: the `key` action
gains an optional `hold_ms` (capped; press → flush → hold →
release → flush), or explicit `key_down` / `key_up` actions join
the vocabulary. Either keeps the class lattice, policy gate, and
bracketing screenshots unchanged. Until a cure lands and is
verified against a poll-based build, Gate 0 dispositions stand.
