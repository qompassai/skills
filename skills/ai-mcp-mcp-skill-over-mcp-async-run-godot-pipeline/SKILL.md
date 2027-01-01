---
name: ai-mcp-mcp-skill-over-mcp-async-run-godot-pipeline
description: >-
  Run a Godot title through the estate pipeline: re-home census
  and inventory gates, PCK extraction, GST2 texture transcode to
  PNG via fathom decode_godot_textures under a seat config, the
  res://-path remap index, the three-target skeleton battery
  (Linux + Windows PE32+ + Android aarch64) with the
  freshness-no-op trap named, and the callable form of every
  step via the gantry MCP tools (pipeline_census,
  pipeline_transcode_textures, pipeline_skeleton_build,
  pipeline_inventory_validate). Proven end-to-end on
  Modification App 0.12.3 (6,999/6,999 textures, battery 9/9,
  checker --full CLEAN). Use when a Godot title enters the
  one-game-at-a-time pipeline, when a rung needs re-running, or
  when wiring a title's extraction outputs into its clean-room
  build. Trigger keywords: godot pipeline, GST2, ctex,
  scaledtex, decode_godot_textures, re-home, skeleton battery,
  remap index, check_game_home.
compatibility: Requires the gantry MCP tools and fathom's decode_godot_textures under a seat config, with the title's re-home census available before any pipeline step runs.
metadata:
  origin_lane: modapp-skills-mcp-20261217
  domain: reverse-engineering
  aspect: protocol-and-format-recovery
---

# Godot pipeline — census, transcode, skeleton, inventory

## Shape of the run

One title at a time, in rung order: census → extraction →
texture transcode → game-logic reimplementation → scene
runtime → behavioural parity → removal (Owner-gated). This
skill covers the mechanical rungs; each rung's outputs land in
the title's re-home at primo `/mnt/bulk2/re-homes/<key>/` and
are validated by the inventory checker before the next rung
starts.

## Census before anything

- Two independent enumerations of every population you will
  quote (files, bytes), reconciled before the number is
  reported. A count from one walk is a draft, not a fact.
- The re-home's `game.toml` part pins are the inventory
  contract: parts, extent bytes, file counts. Sum them
  mechanically and compare against the walk.
- Gantry form: `pipeline_census {root}` returns totals, counts
  by extension, and the game.toml pin sums.

## Texture transcode (GST2 → PNG)

- Godot textures extract as GST2 containers (`.ctex`,
  `.scaledtex`). Census them from the header bytes (data/image
  format fields), never from the extension alone: on the proven
  title the population was 5,117 + 1,882 files, all WebP
  payloads (data_format 2), RGBA8 with an RGB8 minority.
- Decode with fathom's `decode_godot_textures`, driven through
  fathom's CLI tool mode under a **seat config**: the config
  names a state dir, the target roots the tool may touch, and
  an allow-list with exactly that one tool. No config, no run.
- The decode emits a manifest (per-file source → PNG, digests)
  and the lane derives a **remap index**: source `res://` path
  → container → PNG. The clean-room build consumes the remap,
  never the raw extraction tree.
- Sentinel discipline: before the full decode, run one known
  file and one engineered-refusal file through the same path;
  the pair must behave as engineered or the full run is void.
- Gate: decoded + refused = population, byte counts stated,
  manifest hash filed. Gantry form:
  `pipeline_transcode_textures {config, target, output_dir}`
  returns fathom's envelope verbatim plus the exit code.

## The three-target skeleton battery

- The skeleton is the title's clean-room crate compiling for
  Linux (host), Windows (PE32+ x86-64), and Android (aarch64),
  with an inventory step (`rc=0` on all three) — the minimum
  proof the build route is real before logic lands.
- **Freshness-no-op trap (proven 2026-12-17):** a cross-target
  cargo step that reports rc=0 may have compiled nothing —
  cargo freshness can no-op a step whose sources did not
  change, and a pinned toolchain may be missing the target's
  std entirely (found live: nightly-2026-09-25 with only the
  host target installed). A green cross step is a compile proof
  only when (a) the target std is verified installed
  (`rustup target list --installed`) and (b) the step's inputs
  changed or the build was forced. The consolidation step owns
  turning this into a tooling check; until then, verify by hand
  and say which kind of green you have.
- Run the battery as an explicit step file (name, argv, cwd per
  step; no shell). Gantry form: `pipeline_skeleton_build
  {steps_file}` reports every step's exit code and stops
  scheduling after the first failure.

## Inventory validation

- The checker of record is `check_game_home.py` in the
  re-homes `_meta/` (full mode: `--full`). It is the gate; no
  lane re-implements it, and a rung is not done until the
  checker says CLEAN in the mode the rung requires.
- Re-pins go through `tools/repin_game_home.py` (deployed
  beside the checker in `_meta/`): it computes both manifests
  with the checker's own `tree_manifests`, splices the four
  pin fields inside the one addressed part block, and appends
  the provenance sentence. Hand-splicing a pin is a defect —
  parity rung 4 corrupted a pin string on its first splice,
  caught only when the checker ran.
- Gantry form: `pipeline_inventory_validate {home, full}`
  returns the checker's exit code and output verbatim.

## Parity tooling (codified 2026-12-18)

The behavioural-parity rung's instruments, codified by the
between-games consolidation after Modification App closed
(45/45 resources, 16,764 lines, walks 43/44 with the sole
divergence Owner-tabled):

- **The differ is the harness of record, and it lives in
  the title's re-home** (`build/parity-harness/`), not in
  this skill. Promotion to a fleet tool is deferred until a
  second title exercises it — one title's evidence does not
  promote a harness. What this skill carries is the
  derivation and census instruments around it.
- **Derivation sheets and cards** (`tools/derive_sheet.py`,
  `tools/derive_card.py`, copied byte-identical from the
  parity-3 seat): a derivation sheet is a spec-first
  prediction of a walk's end state, derived from the shipped
  sources by a mechanical classifier and checked against the
  walk before the walk's verdict means anything. Calibration
  of record: intro_4's sheet predicted 7/7 seeded lines;
  AssExpansion-1's sheet derived 50 all-arms end-state lines
  against 49 walked. The differ's classifier and the
  derivation classifier are one rule living in two files —
  a construct-class change lands in both, in the same act,
  or the two routes silently diverge.
- **Construct-radius census** (`tools/census_constructs.py`,
  from the parity-4 seat): before designing any semantic
  cure, census the construct's radius — per-construct counts
  with resource/title/line provenance over every dialogue
  resource. Rung 4 ran it before each of D-13..D-18; a cure
  designed from the divergent walk alone under-measures its
  blast radius.
- **Annotation lifecycle:** a fixture's known-divergence
  annotation is retired in the same act that closes the
  divergence it declares. The sentinel set reads the declared
  set, so a stale annotation fails sentinel-pass until it is
  retired — that friction is the mechanism working, not a
  harness defect (closing-rung lesson, 2026-12-18).

## Failure classes (named in advance)

- FC-1 census disagreement: two enumerations differ → stop,
  find the walk that is wrong; never average.
- FC-2 decode refusal inside the population: count it, name
  the file and the reason from the envelope; a silent skip
  voids the rung.
- FC-3 cross-target green-but-no-op: see the trap above.
- FC-4 checker not CLEAN: the rung is open; downstream rungs
  do not start on an unclean home.

## Guardrails

- Preconditions: the title in hand entered through its re-home census and the census is read before anything runs — census before anything is this pipeline's first rule; the seat config for texture decode is the one the task names.
- Forbidden: running transcode, skeleton or inventory steps on an uncensused title; treating the skeleton battery's freshness no-op as a build result — the freshness trap is named in the body and a no-op is never reported as a pass; authoring estate product in Godot — Godot titles are pipeline inputs and study targets, and estate products are built in the estate engines.
- Stop conditions: a census, transcode, skeleton or inventory gate fails, or a battery target does not build — stop the pipeline at that step and name the verdict; later steps are not run on an unverified hand-off.
- Owner-escalation acts: admitting a title past its census gate, and any §3-class determination for a title, are Owner acts, never lane acts.

## Outputs

- Artefacts: the pipeline run of record — the re-home census and inventory gate results, transcoded PNG textures, the res://-path remap index, and the three-target skeleton battery results (Linux, Windows PE32+, Android aarch64).
- Homes: the calling lane's record home for the run record; transcoded and skeleton artefacts land in the destinations the gantry calls name.
- Formats: the gantry and fathom tools' own result shapes, with counts (textures, battery targets, checker verdicts) quoted exactly as returned.
- Verification: each step's artefact verifies before the next step starts; texture counts reconcile against the census, and the battery verdict reconciles per target, never as an aggregate alone.
- Failure output: the failing step's refusal or gate verdict verbatim, naming the step and the artefact it failed on.
