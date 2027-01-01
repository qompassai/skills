---
name: game-authoring-turn-video-to-rig-animation
description: >-
  Turn a reference video into a measured, code-authored animation
  on a project Blender rig: measure the reference first (HSV/blob
  tracking for a distinctive prop, MediaPipe pose for body points,
  visual grounding for anchors — each validated or rejected with
  numbers), freeze a hashed motion spec, synthesize joint targets,
  drive the rig with analytic two-bone IK through a workstation broker
  seat, verify driver FK against Blender's evaluated pose (0.0 m
  or the round does not count), calibrate composition from
  projection dumps (numbers govern, never camera intuition), and
  score the result with the fluidity instruments of record
  (seco_position position-form + velocity companion + HF share).
  Use when asked to match, replicate, or author an animation from
  a reference video or clip. Trigger keywords: match this video,
  reference video animation, video to rig, motion spec, pose
  estimation lane, two-bone IK driver, seco_position match.
compatibility: Requires workstation - the project Blender build for the rig and FK verification, a workstation broker seat for the IK driver round, and the Python measurement environment (opencv-python-headless plus MediaPipe) for the pose and tracking legs.
metadata:
  domain: art-and-media
---

# Video → rig animation — measure, freeze, drive, score

One principle: **the video is reference only; the spec is the
contract; the numbers decide.** Born in the Prima arm-animation
lane (the Prima arm-animation lane record, 2026-12-16),
where every shortcut this skill forbids was tried once and
measured wanting.

## The pipeline

1. **Extract frames into the lane, never /tmp** (the workstation /tmp is a
   512 MB tmpfs). 15 fps is enough for spec work; keep a 60 fps
   montage for cycle-phase checks.
2. **Measure with the cheapest instrument that can carry the
   claim, and validate it before trusting it:**
   - A distinctive-coloured prop: HSV segmentation + blob
     moments. Verify the tracker against the largest-blob
     centroid numerically on sample frames; report valid-sample
     counts, not vibes.
   - Body points: MediaPipe pose (see the workstation build below) —
     then VALIDATE each joint class against visual grounding on
     anchor frames. In the origin lane shoulders passed (1–18 px)
     while elbows failed (67 px on a 53 px segment) and wrists
     were jitter-dominated at cycle frequencies. A joint class
     that fails validation is excluded from the spec, by name.
   - Grounded anchors (visual grounding at sparse times) are the
     slow series of record whenever tracker bias is shown.
   - Cycle frequency: motion-energy autocorrelation (energy
     peaks TWICE per cycle for symmetric strokes — divide by
     two) cross-checked with a phase montage. Name the ambiguity
     in the spec if it survives.
3. **Freeze the spec**: canonical JSON (sorted keys, compact
   separators); freeze hash = sha256 of the canonical form. The
   spec is the match target; targets synthesized from it are
   authoring, and the mapping constants are documented as such.
4. **Drive the rig code-first**: analytic two-bone IK.
   - Compose world orientations top-down:
     Qd = R_inc ∘ Qd_parent ∘ Qlocal.
   - Body-relative increments MUST be conjugated into the
     parent's posed frame; world-frame increments throw limbs
     at the camera (round-1 bug of record).
   - IK elbow placement uses a pole POINT (elbow = point on the
     IK circle closest to an anchor point S + offset), not a
     direction pole: direction poles lose their down component
     when the arm plane runs near-horizontal.
   - CHECK REACH FIRST: if |S−W| > L1+L2 the elbow is locked to
     the S–W line and no pole can move it. Most "IK won't bend"
     bugs are reach bugs.
   - Express hand targets in a pelvis-tilt frame decoupled from
     torso recline; at deep recline the coupled frame's front
     axis points up and hands ride onto the belly.
   - Verify: driver FK vs Blender evaluated pose bones must be
     0.0 m at anchors. Anything else is a driver bug, full stop.
5. **Calibrate composition from projection dumps**
   (world_to_camera_view per joint at anchor times), compared
   numerically against the reference anchors scaled to the render
   frame. Camera intuition is unreliable at reclined angles —
   two of nine origin-lane rounds were spent un-learning it.
6. **Render QA on the route that works**: Eevee on the workstation WEDGED
   the NVIDIA driver on 2026-12-16 (SIGKILL-immune process,
   nvidia-smi hangs; project history has the same failure). The
   proven route is full-mesh Cycles CPU, 16 samples, no denoise,
   fixed seed (~3.1 s/frame at 512 px wide on the 1.6M-vert
   TRELLIS mesh). Decimate-at-apply does NOT finish on that mesh
   (12 min, zero meshes) — do not re-try it as a proxy route
   without a different reducer. Broker: cpu class takes
   --kind cargo, not blender (instant rc=2).
7. **Score with the instruments of record**: seco_position
   (znorm, signed peak cross-correlation over ±0.5 s lags, min
   overlap 16) ported definition-for-definition from the project
   gate; velocity-form companion (can veto); HF share with its
   definition stated. Distinguish independent measurements from
   by-construction compliance (targets synthesized from the spec
   score 1.000 against it — that verifies the synthesis, nothing
   more) and say which is which in the record.

## Known limits (state them, don't hide them)

- Single-view 2D grounding cannot certify 3D elbow angles: the
  projected angle and the true angle disagree in both directions
  across anchors. Report the tables with the caveat, or bring a
  second view / depth model.
- Untextured clay-on-clay renders defeat pixel segmenters; match
  measurement lives on FK/target series and anchors until a
  clay-hand segmenter exists.
- A rig without finger bones cannot represent finger-led
  reference motion; that gap is replication debt, recorded, not
  smoothed over.

## Workstation pose-lane build (the gap this lane closed)

No cv2/mediapipe on the workstation by default. Lane venv:
opencv-python-headless + mediapipe; MediaPipe needs
libEGL/libGLESv2 — extract from Ubuntu libglvnd debs into the
lane and run with LD_LIBRARY_PATH pointed at them (apt-get
update is the slow path; the deb route won). Pose model:
pose_landmarker_full.task (sha256 4eaa5eb7…, 9,398,198 B).

## Intake addendum 2026-12-24 — Landmark→channel solving (pipeline step)

Technique adapted clean-room from KalidoKit (MIT; the solver mathematics — the package itself is deprecated upstream), link intake 2026-12-24. Record: link intake 2026-12-24.

**Landmark→channel solving.** Solve landmarks into named rig channels; never drive a rig from raw landmark coordinates. (1) Solve in three independent blocks — face, pose, hands — each emitting only its own channel set (head Euler, eye openness per side, mouth viseme weights, pupil offset, brow; body joint Eulers with hips world position; per-finger joint rotations, 1-DOF except wrist and thumb). A block that fails leaves its channels held, never interpolated from another block. (2) Stabilise blink against head yaw: when |head yaw| exceeds a named threshold, correct each eye's openness for the foreshortening of the turned side before thresholding blink/wink, and record the correction. An uncorrected blink channel is a known-defect channel. (3) Clamp and smooth at the solver, with the smoothing constants recorded in the frozen take; smoothing applied later, invisibly, voids the freeze. (4) Legs are a named weak block: if the source solver marks leg solving provisional, freeze legs from authored data and say so in the take record.

## Intake addendum 2026-12-24 — World-grounding leg (known limits + pipeline)

Technique adapted clean-room from WHAM (MIT; SMPL body models carry their own terms — see (4)), link intake 2026-12-24. Record: link intake 2026-12-24.

**World-grounding leg.** A take is not frozen until camera motion and root motion are separated. (1) Estimate the camera trajectory for the source clip (SLAM-class) alongside the pose solve; a take with no camera trajectory is labelled camera-local and may not be used where the character must travel. (2) Express the root trajectory in world space and re-derive foot contact there: during a labelled contact interval, the foot's world-space speed must fall under a named threshold; sliding contacts fail the take. (3) If a temporal refinement pass is run, it runs before the freeze and its settings are recorded in the take; refinement after freeze is a new take. (4) State the body-model dependency in the take record (model name, version, licence route) — a take whose body model cannot be named cannot be admitted.

## Guardrails

- Preconditions: the reference video exists and is measured first (tracking, pose, or grounding - each validated or rejected with numbers) before any motion spec is frozen.
- Forbidden: calibrating composition from camera intuition instead of projection dumps; counting a driver round whose FK does not match Blender's evaluated pose at 0.0 m; inventing motion for spans the measurement rejected.
- Stop conditions: a measurement leg is rejected by its own numbers, or the FK verification is non-zero - the round does not count and the pipeline stops at that leg with the number named.
- user-escalation acts: none by default; accepting a non-zero FK tolerance is an user act, never a lane judgement.

## Outputs

- Artefacts: the frozen hashed motion spec, the synthesised joint targets and driven rig animation, the FK verification result, and the fluidity scores (seco_position position-form, velocity companion, HF share).
- Homes: artefacts land in the job's work record beside the reference they were measured from; the frozen spec is the shipped artefact of record.
- Formats: motion spec frozen and hashed before driving; scores quoted from the instruments of record, never rprojectd as impressions.
- Verification: driver FK against Blender's evaluated pose at 0.0 m, and the fluidity instruments run on the result.
- Failure output: the leg and its measured number named (tracking rejection, FK delta, or score miss) - never a round counted on a failed verification.
