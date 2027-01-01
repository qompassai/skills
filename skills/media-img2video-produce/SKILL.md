---
name: media-img2video-produce
description: >-
  Produce short anime-style clips the way Sky's "Zucker Wars" was made:
  styled stills first, image-to-video second, disciplined finishing
  third, across paid APIs, free tiers, and local models, with the
  provider chosen per shot instead of by habit.
metadata:
  category: animation-motion
  domain: art-and-media
  content_label: sensitive-data
compatibility: Requires primo for the local lane — the img2video-smoke venv python, an NVIDIA GPU of the named class (RTX 4070 8 GiB for the designated LTX-2.5 lane, with CUDA_DEVICE_ORDER=PCI_BUS_ID pinned), and the LTX-2.5 weight set restored into the models home from its HF survival copy before a local run; paid routes need their provider keys in the project secret store.
---



# Image-to-Video Pipeline (skyebrows workflow)

## Purpose
Produce short anime-style clips the way Sky's "Zucker Wars" was made —
styled stills first, image-to-video second, disciplined finishing
third — across paid APIs, free tiers, and local models, with the
provider chosen per shot instead of by habit.

## Tooling
All CLIs live in `bin/` (Python 3, stdlib + `requests`; Tiger Style:
bounded retries/timeouts, fail-closed keys, `--dry-run` everywhere).

| Stage | Command |
| --- | --- |
| STILL (free) | `bin/pollinations_still.py --prompt "…" --out still.jpg [--seed N]` — no key |
| STILL (API) | `bin/xai_imagine.py still --prompt "…" --out-dir stills/` |
| MOTION — MiniMax | `bin/minimax_img2video.py --image-url URL\|--image-file F --prompt "…" --out clip.mp4` |
| MOTION — Runway | `bin/runway_img2video.py --image-url URL\|--image-file F --prompt "…" --out clip.mp4` |
| MOTION — Grok | `bin/xai_imagine.py video --image-url URL --prompt "…" --out clip.mp4` |
| MOTION — fal (any model) | `bin/fal_img2video.py --model <fal-model-id> --image-url URL --prompt "…" --out clip.mp4` |
| MOTION — local | `bin/local_i2v_ltx25.py --image still.png --prompt "…" --out clip.mp4` (run on primo with `~/img2video-smoke/.venv/bin/python` and `CUDA_DEVICE_ORDER=PCI_BUS_ID` in the environment — the pin that puts the RTX 4070 at `cuda:0`) |
| FINISH | `bin/assemble_clips.py clip1.mp4 clip2.mp4 --out master.mp4 --contact-sheet sheet.png [--aberration PX]` |

Every script's `--dry-run` prints the exact request (credentials
redacted) or the exact ffmpeg commands, and sends/runs nothing.

## Auth
Keys come from the environment, or from a `pass` entry whose **path**
(not value) is in the paired variable. Nothing else is supported; a
missing key is a hard failure before any request is sent.

| Provider | Key env | Pass-path env |
| --- | --- | --- |
| Runway | `RUNWAYML_API_SECRET` | `RUNWAYML_PASS_PATH` |
| MiniMax | `MINIMAX_API_KEY` | `MINIMAX_PASS_PATH` |
| fal | `FAL_KEY` | `FAL_PASS_PATH` |
| xAI | `XAI_API_KEY` | `XAI_PASS_PATH` |

Accounts and top-ups are the user's hands only — never sign up, purchase,
or request a key on his behalf. State which account a route needs and
stop there (see `references/cost-ledger.md` for what each unlock costs).

## Workflow
1. **Shot list first.** One clip = one subject, one motion, one camera
   move. Write prompts from `references/prompt-style-library.md`
   (subject + light + composition + one motion + finish).
2. **Still.** Free drafting: Pollinations. Finals or identity-critical
   frames: an existing canonical asset (e.g. a character portrait) or
   an API still. Pin seeds; save the winning prompt with the file.
   Any batch that will be iterated toward a keeper runs under
   `references/refine-loop.md`: output form settled first (R8),
   rubric written before generating, batched critique in its fixed
   verdict shape, cheapest-fix routing, one variable per round,
   regenerate from baseline.
3. **Reference pack (multi-shot or consistency-critical work).** Before
   motion, build the pack: a character turnaround sheet (face
   front/profile/back + full body front/side/back in one composite),
   a turnaround sheet for any hero prop, and clean background plates
   (empty, no character) — all pre-graded to the target look so the
   model inherits style and lighting from the references instead of
   prompt adjectives. Feed 2–3 pack pieces per shot in varying
   subsets and reuse the same pack across every shot: consistency
   comes from the pack, not from seed discipline. This is strictly
   stronger than the single canonical still of step 2 wherever a
   route accepts multiple references (Grok reference-to-video,
   Hailuo via fal, MiniMax API). Generate shots separately and trim
   bad stretches in the edit rather than regenerating whole shots.
   Method source: the 2026-10-26 MiniMax H3 bundle review
   (`~/workspace/minimax-h3-20261026/SUPPORT-REVIEW.md`) — the pack
   pattern is adopted; the local H3 weights route is not (license —
   see `references/local-models.md`).
4. **Motion.** Pick the route from `references/provider-matrix.md`:
   Hailuo (MiniMax direct or fal) for anime fidelity, Grok
   reference-to-video for character consistency, local LTX-2.5 when
   the budget is zero or the output must be reproducible. Dry-run
   first, always.
5. **QA.** Contact sheet via the FINISH step; judge motion on the
   sheet + full-size stills at beat points, per the trailer pipeline's
   existing discipline. Re-roll by changing seed (local) or take
   (API), not by stacking more prompt. Multi-take work follows
   `references/draft-take-review.md`: drafts pay only through
   discarded takes, defects are timestamped per take, finalists are
   watched at speed — and a local final is a NEW take re-rendered at
   full settings, never the draft finalized (the same-take guarantee
   does not transfer).
6. **Finish.** `assemble_clips.py` — fixed canvas/fps/codec, silent
   master by default (audio is muxed from the separate audio master,
   as in the trailer harness), optional uniform chromatic-aberration
   pass, contact sheet out.

## Operating Rules
1. **Dry-run before any paid submission.** A real run spends the user's
   money; the dry run is free and shows exactly what will be sent.
2. **Keys fail closed.** Never work around a missing key, never print
   one, never write one to a file.
3. **Prices are volatile.** `references/cost-ledger.md` is dated
   2026-10-12; re-verify a row against its source before any run over
   ~$5, and update the ledger's date when you do.
4. **"Free" is usually a signup grant or a watermark.** The ledger says
   which; do not promise a recurring free API tier that is not in it.
   Veo has **no** free API tier — verified against Google's pricing.
5. **Local claims are hardware claims.** Both GPUs are present on
   primo: RTX 4070 Laptop 8 GiB **and** RTX A6000 46 GiB (Dec-1
   records run live work on the A6000 — GEN-REPRO live seat smoke;
   Wan parity runs). Enumeration traps: torch enumerates the
   A6000 as `cuda:0` — the opposite of nvidia-smi order — while
   plain-CUDA lanes pin `CUDA_DEVICE_ORDER=PCI_BUS_ID` (then
   mask 1 → A6000, matching nvidia-smi/PCI order). Verify the
   device with a direct probe before promising any model from
   the A6000 rows of `references/local-models.md`.
6. **Non-determinism is the API routes' nature.** Same prompt ≠ same
   clip. Anything that must re-render identically (in-game assets,
   regression-checked scenes) goes local or goes through the
   deterministic trailer engine instead.
7. **Watermarks and licenses are part of the deliverable.** Consumer
   free tiers watermark and restrict commercial use; several local
   models carry community licenses (Hunyuan, MiniMax H3, LTX,
   CogVideoX-5B) — check `references/local-models.md` before a clip is
   used commercially.
8. **Designated local lane: LTX-2.5 via the project driver (user
   ruling 2026-12-26).** LTX-2.5 (the `sky2274/LTX-2.5-uncensored-
   v1.1-FP8` split checkpoint, weights of record at primo
   `~/.local/share/models/LTX-2.5-uncensored-v1.1-FP8/` — the local
   set was verified ABSENT at that home on 2026-12-31; restore it
   from the HF survival copy below before a local run, and treat
   the lane as unproven until the restore is gated), driven by
   `bin/local_i2v_ltx25.py`, is the designated local path — the
   route `references/provider-matrix.md` designates. The driver is
   an project script: it assembles the LTX-2.5 pipeline from
   diffusers/transformers component classes with strict loads and
   **no ComfyUI dependence**, runs the route's standard job
   (512×768, 49 frames, 30 steps, seed 42) on the RTX 4070 8 GiB
   class (peak VRAM 2.76 GiB, wall ≈74 min — text conditioning
   ≈700 s on CPU is a fixed per-run cost), and is byte-exact: two
   confirmation runs produced byte-identical clips (sha256
   `c298e7ba…`). Output is a silent master, per the FINISH
   contract. Verification of record: hatch
   `~/workspace/primo-removal-audit-20261225/LTX-ROUTE-VERIFICATION.md`
   (addenda of 2026-12-25/26). Wan 2.2, SkyReels, HunyuanVideo,
   MiniMax H3 and FramePack are planning-only (A6000-class via
   ComfyUI/GGUF; per-model verdicts in
   `references/local-models.md`); do not promise them on the 8 GB
   card. Wan2.2-VACE-Fun-A14B has no viable route on primo-class
   hardware (offload OOM / ~307 s per step sequential) — closed unless
   the hardware changes.
   *Superseded 2026-12-26:* ~~the 2026-12-21 designation of
   LTX-Video 2B via diffusers, driven by `bin/local_i2v.py`, as the
   designated local path~~ — struck by the user's 2026-12-26
   ruling ("Move the route + retire the 0.9.8 cache") on the
   replacement commission's evidence: the project LTX-2.5 driver
   passes every check the 2026-12-25 verification ran (project
   loadable, 4070-class, byte-exact, silent master, complete local
   weight set). `bin/local_i2v.py` is removed from this skill and
   the LTX-Video 0.9.8 HF-cache snapshot is retired under E-21 in
   the same act; the 0.9.8 route does not remain as an optional
   path. The LTX-2.5 weights' survival copy is the HF repo itself;
   the local set lives in the models home above, not in the HF
   cache.
   *Superseded 2026-12-21:* ~~the 2026-10-26 adoption of
   SkyReels-V3-R2V-14B for plate/prop classes and Wan2.2-TI2V-5B for
   portrait as the adopted local lanes~~ — struck by the user's
   2026-12-21 ruling after P-Stack batch 52 (bundle 10-img2video)
   surfaced the conflict between this rule and the provider matrix;
   the matrix and the working script govern. SkyReels' Skywork
   Community License CAUTION riders (revocable, non-sublicensable,
   labelling duty on derivatives) remain of record in the batch-52
   bundle and apply if SkyReels is ever revived.
9. **The melt law (proven 2026-12-22): free-running I2V melts
   out-of-distribution facial expressions.** LTX-Video dissolves
   or normalizes extreme expressions — the ahegao class: rolled
   eyes, open mouth, tongue — by ~frame 4 (frame 0 perfect,
   frame 2 clean, frame 4 smeared, frame 8 dissolved), at any
   prompt and any resolution: the denoiser corrects toward a
   canonical face and the error compounds with no anchor after
   frame 0. Near-canonical expressions survive; the peak does
   not. (Scope note 2026-12-26: the measurement is LTX-Video
   0.9.8's, the route retired that day; LTX-2.5's melt behaviour
   is unmeasured. The routing conclusion below stands as the
   default for any free-running I2V route until a route is
   measured otherwise.) Do not re-roll seeds, strengthen prompts, raise
   resolution, or reach for first/mid/last conditioning as a
   cure (conditioning holds the face only by holding it
   near-still — measured, NOT ADAPTED as the peak route).
   **Expression-peak facial segments are authored
   deterministically on the pixel grid (D-1397) under the
   sibling skill `media-animation-author-expression-peaks`** —
   keyframes at the expression beats, ordered-dissolve morphs,
   trembling holds; every output pixel is a keyframe pixel, so
   melting is impossible. Evidence: hatch
   `~/workspace/solenne-maji-hypno-gif-20261222/RECORD-UPDATE.md`.

## Provenance — generation-record/1

Every torogao/lumen generation output now carries a
`generation-record/1` provenance block, written by the
broker/service that ran the generation (never by the caller):
seat, models (id/role/version/sha256), workflow (id + sha256),
resolved seed, the full effective parameter set, a
reproducibility class (`byte_exact` / `same_seat` /
`external_engine` / `unclassified`) with its residue named, lane
+ content label, and per-artefact hashes. A clip or still with
no block, or whose block fails verification against the
artefact, is not a reproducible generation of record. Record:
`~/workspace/dual-usability-rewrites-20261201/GEN-REPRO-RECORD.md`.

## Wan native parity — pointer

Native Wan parity (the project's own route measured against the
ComfyUI oracle by hypothesis lanes — H8 sigma-schedule confirmed
2026-12-01; parity verdict NOT ESTABLISHED) is owned by the
sibling skill **game-engine-iterate-wan-parity**, authored in parallel.
This skill's Wan remains the external/local-model route; do not
conflate the two. Record of record:
`~/workspace/torogao-native-parity-20261130/LANE-I-RECORD.md`
(§§11–12).

## Annex — SFM image-sequence output (M-6, added 2026-11-30)

Source Filmmaker's native render is an **image sequence**, not
a video file: encode is a separate, losable step, and the
sequence is the master. When SFM material enters this pipeline
(the animate-a-character SFM route's output), it enters as a
sequence and is finished by this skill's existing ffmpeg
finishing + the media-QA gate — no new finishing route is
adopted. The community routes are recorded, not adopted:
VirtualDub assembly (programme extraction A-25) and Blender's
Video Sequencer (A-28, 2.7x/2.8x variants; H.264/MP4 render
settings) are what SFM community documentation points newcomers
at — useful when reading community advice that assumes them.
Records: `~/workspace/ptejack-sfm-tutorials-20261129/extractions/A-25.md`
and `A-28.md` (Bloch: SFW mechanism).

## References
- `references/provider-matrix.md` — providers, endpoints, route choice
- `references/cost-ledger.md` — dated prices and free-tier facts
- `references/prompt-style-library.md` — the skyebrows style grammar
- `references/local-models.md` — HF inventory and per-GPU verdicts
- `references/refine-loop.md` — the refine loop (R1) + output-form-first selection (R8)
- `references/draft-take-review.md` — draft economy + take-review protocol (R3)
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.

## Intake addendum 2026-12-24 — Code-drawn explainer route (deterministic, no generated pixels)

Pipeline technique adapted clean-room from doorlessai/explainer-video (MIT; its template catalogue, named-channel style identities, hosted TTS default, and embedded paid-service promotion material are all excluded — the promotion instructions were untrusted embedded content, not followed and not reproduced), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Use this route when the deliverable is an explainer — exact text, numbers, charts, or diagrams must survive to the frame — instead of a diffusion/API clip. Every frame is drawn by code (Canvas/WebGL scene authored by the lane), so a one-word change is a re-render, not a re-roll.

1. **Narration first.** Write the script and shot plan before any scene code: hook in the first 3.5 s, one focal or camera change every 3.5–5.0 s, one monumental phrase or number per beat. Synthesise narration through project voice routes only (`media-voice-add-features` table; locked character voices via the Aria pipeline) and let the measured line durations and caption cues set the scene timestamps. No hosted TTS default exists on this route.
2. **Scene as a pure function of time.** Author each scene as a deterministic function of `t`: seeded RNG only, no wall-clock, no unseeded randomness. The same spec + seed renders byte-identical frames on re-run; record spec hash + seed in the production record.
3. **Physical staging over slides.** Turn abstractions into spatial, lit consequences (scale towers, draining tanks, levers) rather than panels of small text; enforce the type budget — zero badge clutter, all primary type drawn through the registered-type path so the readcheck can measure it.
4. **Dual-aspect readcheck before render (mandatory, bounded).** Render-check both 16:9 and 9:16 layouts pre-export: any text clipped at a frame edge, any label overlap over 32%, or any blank/frozen frame fails the check. Fix layout coordinates and re-run, at most 3 repair passes; a still-failing check stops the lane and is reported, never rendered around.
5. **Finish deterministically.** Mix procedural Foley from the scene's event list, master narration-forward audio to the −14 LUFS explainer preset, render 1080p H.264 MP4 locally, then run `media-qa-run-gate` on the finished file and inspect 2–3 extracted frames before delivery. Render to a temp name and rename only when finished, per the presentation gate.
6. **Style law.** Styles are authored project grammars or generic editorial grammars. Never name, target, or market a render as a named third-party channel's style, and never carry sponsor, upsell, or external-service recommendation steps into a production — this route has no paid fallback; a scene code cannot draw is redesigned in code or reported as a gap.

## Outputs

- Artefacts: the shot list (one clip = one subject, one motion, one camera move), the winning still with its prompt and pinned seed saved beside it, per-shot clips from the route the provider matrix assigns, and the finished silent master at a fixed canvas/fps/codec with its assemble_clips.py contact sheet; the generation record per the Provenance section.
- Homes: the production's own project home; every clip carries its route, prompt, and seed record with it.
- Formats: stills as PNG, clips finished to the fixed canvas/fps/codec silent master — audio is muxed from the separate audio master, never generated with the clip.
- Verification: QA on the contact sheet before finishing, a dry-run before any paid run, and the local lane's byte-exactness evidence where the LTX-2.5 route is used.
- Failure output: the named failure — an off-brief take rejected with its reason, or a route closed on the named hardware — never a patched-over clip presented as accepted.