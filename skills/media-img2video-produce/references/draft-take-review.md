# Draft economy + take review — the LTX route (R3)

Adopted 2026-12-27 (user ruling, scenario-skills census R3;
clean-room mechanism only). Two halves: how drafting pays, and how
takes are reviewed before any full-cost render.

## The caveat, first

The upstream form pairs a cheap draft take with a finalize step
that upgrades THE SAME TAKE to delivery resolution. **That
same-take finalize guarantee does NOT transfer to local models.**
On the project's local routes a draft and its final are two separate
renders; the picked take is re-rendered at full settings as a NEW
take, and motion/detail will differ. What transfers whole is the
economics discipline below and the review protocol. Never promise
a client or a record that a local final "is" its draft.

## Draft economics

1. **Drafting pays only through discarded takes.** A draft round is
   justified only if takes will be discarded. If every take would be
   kept, render at full settings directly — drafting then costs
   time and buys nothing.
2. **Draft profile.** Drafts run at reduced cost on the designated
   local route (Operating Rule 8): fewer steps and/or reduced
   resolution/frames against the route's standard job, same seed,
   same prompt, same still. Record the draft profile beside the
   take; a draft whose settings are unrecorded cannot be re-rendered
   as a final.
3. **Price the round before running it.** State the arithmetic in
   the production record: (draft cost × takes) + (full cost ×
   finalists) vs (full cost × takes). Run the draft round only when
   the first figure is smaller. On the local route "cost" is wall
   time and GPU occupancy — the fixed ~700 s CPU text-conditioning
   per run counts, so batch prompts where the driver allows.
4. **Finalists only.** Only takes that pass the review protocol are
   re-rendered at full settings. The full render is a new take
   (caveat above): it goes through the review protocol again before
   it is a keeper.

## Take-review protocol

1. **Contact-sheet sweep.** Assemble every take into one contact
   sheet (`assemble_clips.py --contact-sheet`) and sweep the sheet
   first. No take is judged from its thumbnail alone — the sheet
   selects candidates for close review, it does not pass them.
2. **Failure-point close-ups.** Close-review the places generators
   fail: hands, hair, faces, and counted props (objects the brief
   numbers). Extract full-size frames at those points; a take with
   a defect at a failure point is marked, not averaged away by
   clean frames elsewhere.
3. **Matched-timestamp comparisons.** Compare takes at the same
   timestamps (same frame indices), not at each take's best moment.
4. **Timestamped defects.** Every defect is recorded against its
   take as `take <id> @ <timestamp or frame> — <defect>` in the
   production record. An untimestamped "it looked off" is not a
   review finding.
5. **Finalists watched at speed.** Before any full-cost render,
   watch each finalist end to end at playback speed. Sampled frames
   and pixel-count tests both miss faults that motion reveals —
   the review is not complete on stills alone.
6. **Feed the refine loop.** A take whose defects route to a fix
   enters `references/refine-loop.md` at its critique step with
   these timestamped defects as the evidence; do not start a
   separate fix discipline here.
