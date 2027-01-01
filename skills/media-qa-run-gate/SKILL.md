---
name: media-qa-run-gate
description: >-
  Run the project's deterministic media-QA gate over finished audio, video or
  still files before delivery: loudness against named presets
  (podcast/youtube/ebu/…), true peak, loudness range, dead air, clipping,
  truncation, missing/silent track, black frames, frozen frames, stream
  alignment, caption↔audio offset, narration pace, presenter-name check,
  format and audio-format conformance, blank-still detection, and a
  conservative lip-sync correlation check. Per-check PASS/FAIL/SKIP with
  measured values, fail-closed (an unprobable file fails; a run that measured
  nothing exits non-zero). Fully local: ffmpeg/ffprobe + stdlib Python, no
  network, no API keys. Use when a podcast episode, trailer, img2video clip,
  festival audio file or verdict-pack media is about to ship, or when asked to
  QA, check or validate a media file's levels, silence, captions, sync or
  format.
metadata:
  domain: research-and-evaluation
compatibility: Requires ffmpeg and ffprobe on PATH and python3 (standard library only) for scripts/media_qa.py; fully local — no network, no API keys, no GPU — and a host without ffmpeg/ffprobe cannot run the gate at all.
---

# Media QA Gate

## Purpose

One job: make the silent defects of finished media throw before the file
ships — the narration 18 dB under the footage, the render cached at 42%
length, the captions written against the wrong clock, the clip whose
audio track is zeroes. These defects are all *valid files*; no exception
ever fires. This gate measures them deterministically and reports each
one as a bug report with the measured value attached. It also proves a
file is finished and byte-stable before it is presented, because a gate
result binds only to the exact bytes it measured.

Adapted 2026-11-27 from rogermsc/rendercheck (MIT; read in full via the
project's MCP-registry render review), with project hardening: fail-closed
probe semantics throughout, named per-deliverable presets, and a shipped
positive-control generator so the gate can be re-validated on demand.

**The refused check.** Upstream's 19th check, `looks_ok`, sends frames
to a hosted vision API. It is **refused by name and not implemented**:
the project runs local-only, and visual verdicts belong to the user's
eye in any case. If a lane proposes wiring it, the answer is no — file
the frames in a verdict pack instead.

## The honesty rules (the skill is these rules)

- **SKIP is not PASS.** A check that cannot measure (no audio stream, no
  timed cues, correlation too weak) says SKIP. A file where nothing
  measured exits non-zero.
- **Fail-closed on files.** A file ffprobe cannot read FAILs the run.
  A missing path exits 2. Silence is never mistaken for success.
- **Measured values or it didn't happen.** Every verdict carries the
  number it was decided on. When you report a gate run, quote the
  measured values, not just PASS/FAIL.
- **File-based only.** All analysis is ffmpeg filters/statistics over
  files. Nothing is ever played aloud (project audio-silence rule).

## Finished means stable: the presentation gate

A gate result binds only to the exact bytes it measured. A file a lane
is still writing or re-rendering is not finished, however clean a
momentary probe looks, and any later overwrite of the same path
invalidates every earlier verification of it — size, faststart, pulled
frames, gate PASS. Presenting from a live output path is how the user
receives a partial file with no `moov` atom while every check that ran
was honestly green on bytes that no longer exist.

- **Producer side, in every render lane's brief:** render to a temp
  name, verify the temp file, then rename it into the output directory
  only when finished. Never write in place to a path that has been
  presented or is about to be presented, and never let a later pass
  overwrite a presented path. The completion report carries the final
  size and SHA-256 of every deliverable.
- **Presenter side:** file appearance, a fresh timestamp, and a
  plausible size are not completion. Wait for the lane's completion
  report, verify each file's hash against it, and re-check hash, size
  and mtime immediately before presenting, so the bytes presented are
  the bytes verified. Decode video end to end (the gate, or
  `ffmpeg -v error -i FILE -f null -`) and, for phone-bound MP4,
  confirm the `moov` atom is present and faststart-shaped. If the hash
  differs from the report, do not present: the file is still moving,
  and saying so is the deliverable until it stops.
- **Present a snapshot, not the live path,** whenever any further pass
  could touch the output directory: a copy under a versioned or
  hash-bearing name that no lane will overwrite. A presented item the
  next render can silently replace is not the item that was verified,
  whatever its caption says.
- **When the user reports a presented file empty or unplayable,** do
  not re-send the same live path on a momentary probe. First establish
  that no writer is active on that path, then hash-stability, then a
  full decode, then present the verified snapshot. A re-send that
  races the next render pass repeats the failure with better
  intentions.

## Workflow

1. **Pick the preset for the destination**, not a magic LUFS number:
   `podcast` (−16 ±1, −1 dBTP), `youtube` (−14 ±1, −1 dBTP), `ebu`
   (−23 ±1), `web` (−16 ±2, no peak ceiling — the default), `sfx`
   (project preset for per-file SFX library items: −1 dBTP ceiling,
   no LUFS target, 48 kHz conformance).
   The preset *is* the decision a reviewer can read.
2. **Run the gate**, resolved relative to this SKILL.md. It runs where
   ffmpeg and the media are — on primo for project media:

   ```sh
   python3 <skill-dir>/scripts/media_qa.py check FILE_OR_DIR \
       --preset podcast --json
   ```

   Add `--script captions.vtt` for the pace/captions/speaker checks,
   `--expected-name`/`--known-names` for the speaker roster check, and
   `--expect-duration/--expect-width/--expect-height/--expect-fps/
   --expect-channels/--expect-rate` when a delivery spec exists.
   `--only`/`--skip` select check subsets for narrow questions.
3. **Read exit code first**: 0 clean-and-measured, 1 defect or nothing
   measured, 2 path missing. Then read the per-check lines.
4. **File the JSON report with the deliverable** (verdict pack, episode
   folder, festival submission dir), together with the SHA-256 of the
   exact bytes the gate ran on. A delivery claim without its gate
   report is an unverified claim, and a report whose hash no longer
   matches the file verifies nothing.
5. **A FAIL is a defect in the media, not in the gate** — until the
   positive controls say otherwise. If a result surprises you, re-run
   the control set (below) before touching thresholds.

## Re-validating the gate (positive controls)

The gate ships its own controls, upstream-demo style. On any machine
with ffmpeg:

```sh
python3 <skill-dir>/scripts/make_controls.py /tmp/media-qa-controls
python3 <skill-dir>/scripts/media_qa.py check /tmp/media-qa-controls/clean.mp4 \
    --script /tmp/media-qa-controls/narration.vtt \
    --expected-name Alex --known-names Alex,Jordan,Sam \
    --expect-duration 12 --expect-width 1280 --expect-height 720 \
    --expect-fps 30 --expect-channels 2 --expect-rate 48000
```

The clean control must PASS everything applicable; each `defect-*` file
must trip its named check (the manifest in the controls dir states the
expectation per file). The full validation table from the adaptation
lane — defect → assertion → measured trip value — is in the lane record
and summarised in the check inventory. Any check whose control cannot
be synthesised is recorded HELD-UNTESTED there, never claimed.

## Consumers

- **Podcast pipeline** — episode files against `--preset podcast` with
  the episode's `.vtt` as `--script`.
- **img2video / trailer finishing** — clips against `web` or `youtube`;
  black/freeze/dead-air are the generated-video failure modes.
- **Festival audio** — against the festival's stated preset, report
  filed beside the submission.
- **Verdict packs** — the gate report is the mechanical half of the
  pack; the user's eye remains the visual gate.
- **Sex SFX Library** — per-file library WAVs against
  `--preset sfx` (PLAN §4.4 QA step).

## References

- `references/CHECKS.md` — the check inventory, thresholds and their
  provenance, the `sfx` preset in full, known limits, and validation.
  Open with `muse.read` before changing a threshold, adding a check, or
  explaining what a check does and does not prove.
- `references/touch-map.md` — binaries, paths read and written, sibling
  skills, and provisioning for this bundle. Open with `muse.read` before
  moving the gate to another machine or changing what it touches.
- `scripts/media_qa.py` — the gate itself. Run it as the workflow shows;
  open it only when changing a check.
- `scripts/make_controls.py` — the positive-control generator. Run it to
  re-validate the gate; open it only when adding a control.
- `evals/evals.json` and `evals/files/` — the skill's eval cases
  (podcast episode gate, positive-control revalidation, SFX library
  WAV, YouTube clip checks). Open with `muse.read` when running or
  extending the evals.

## Guardrails

- Preconditions: the media file is finished and byte-stable (the presentation gate has passed) and ffmpeg/ffprobe are on PATH before the gate runs.
- Forbidden: delivering media on a FAIL, or on a run that measured nothing — an unprobable file fails and a no-measurement run exits non-zero; estimating a value the probe could not measure instead of recording it as not measured; loosening a named preset's thresholds to make a file pass.
- Stop conditions: any check FAILs — delivery stops and the failing measured values are the report; the positive controls stop validating — the gate itself is re-validated before any verdict on real media is trusted.
- user-escalation: a threshold or preset change is a change to the gate of record, made deliberately and recorded — never an in-run adjustment to pass a delivery.

## Outputs

- Artefacts: the per-check verdict table — PASS/FAIL/SKIP per named check with its measured values (loudness against the named preset, true peak, loudness range, dead air, clipping, truncation, track presence, black/frozen frames, stream alignment, caption offset, narration pace, presenter-name and format conformance) — and the gate's overall verdict.
- Homes: the verdict travels with the media's delivery record; the media files themselves are never modified by the gate.
- Formats: the structured per-check table (machine-consumed by delivery lanes) with the human-readable summary rendered from the same values.
- Verification: the positive controls of the 'Re-validating the gate' section — planted-defect files must return their planted verdicts before a run on real media is trusted.
- Failure output: the FAIL verdict with the failing checks' measured values — never a delivery on a failed or empty run.
