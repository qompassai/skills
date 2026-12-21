# Freeze / thaw / register workflow — sprite-motion

The verb surface below is the CLI's own usage text, read
from `sprite-motion-cli` (the workstation mirror
`~/sprite-motion`, machine: the workstation) on
2026-12-20. Exit codes: 0 ok, 1 runtime error, 2 usage
error.

## Full verb surface

```
sprite-motion version
sprite-motion presets [--animals]
sprite-motion rig <art.png> [--layer <part>:<path.png>]...
sprite-motion rig-animal [--joints <joints.json>]
sprite-motion freeze <clips.json> [-o <out.json>]
sprite-motion thaw <frozen.json>
sprite-motion freeze-spec <clips.json> [-o <out.json>]
sprite-motion thaw-spec <frozen-spec.json>
sprite-motion import-partrig <joined-values.json> <out-dir>
sprite-motion register <frozen-spec.json> --character <id> --rig-hash <hex> --label sfw|nsfw [--art-hash <hex>]... [--provenance <text>] [--meister-bin <path> --project <id> [--store-root <path>] [--record-id <id>]]
sprite-motion sample (<clips.json> | --preset <name>) --frame <i> --progress <f> [--no-loop]
sprite-motion dump-preset <name> [-o <out.json>]
sprite-motion guide-eval <guide.json> --channel <id> --t <seconds>
sprite-motion guide-check <guide.json>
sprite-motion guide-apply <art.png> <clips.json> <guide.json> [-o <out.json>]
sprite-motion reanchor <frozen-spec.json> <art.png> [-o <out.json>]
sprite-motion track <art.png> <landmarks.json> [track options]
sprite-motion export <art.png> <clips.json> <out-dir> [options]
```

`import-partrig` belongs to the sibling PartRig family
(skill `an external guide`); it is listed here only
because it shares the binary.

Track options: `--fps <n>` (default 30), `--name <name>`
(default `"tracked"`), `--aspect <f>`, `--smooth <f>`
(default 0.55), `--threshold <f>` (default 0.5),
`-o <out.json>`.

Export options: `--preset <name>` (repeatable),
`--size <W>x<H>` (default 128x128, 8..=2048),
`--padding <n>` (default 0, 0..=128), `--columns <n>`
(default 8), `--layout rows|grid`, `--type
all|sheet|frames`, `--project <name>`, `--character
<name>`, `--expect-hash <hex>` (sha256 of the frozen clip
set; refuse on mismatch).

The MCP surface (`sprite-motion-mcp`) mirrors the core
operations as ten tools: `sprite_motion_presets`,
`sprite_motion_rig_inspect`, `sprite_motion_rig_animal`,
`sprite_motion_clip_freeze`, `sprite_motion_clip_thaw`,
`sprite_motion_guide_check`, `sprite_motion_clip_reanchor`,
`sprite_motion_guide_apply`, `sprite_motion_track`,
`sprite_motion_export_pack`.

## The workflow, step by step

1. **Candidate.** Clips JSON: one clip object or an array.
   On input, `start`/`end`/`blend` may be omitted and
   default to the full range with no blend; everything
   the CLI writes is the strict frozen form.
2. **Freeze** — `freeze-spec <clips.json> [-o <out.json>]`
   produces the `sprite-motion/1` document: canonical
   sorted form plus a freeze block whose SHA-256 covers
   the canonical form **without** the block. Refusal by
   name, never a silent clamp; cure at the source data or
   name the refusal in the record. The frozen form is
   re-validated on read and its hash reproduced; tamper
   refuses.
3. **Thaw** — `thaw-spec <frozen-spec.json>` re-parses,
   re-validates, and returns the clip. Host adapters
   enforce the same discipline: lumen's `admit`
   round-trips a frozen clip through its canonical
   document and refuses one that does not survive, and
   refuses a duplicate spec hash.
4. **Sample** — `sample ... --frame <i> --progress <f>`
   exercises fractional `between` sampling; include the
   loop seam (last frame, progress 0.5) for looping
   clips — that is the wrap path.
5. **Differential-check** — SKILL.md §7 /
   `references/differential-check.md`. Required before
   the clip is called landed.
6. **Register** — `register` builds a `Registration`
   (core `registration` module): kind `sprite-motion`,
   character id, rig hash, art hashes, frozen-clip
   hashes, content label, provenance. Validation refuses
   by name: a hash that is not a 64-char lowercase
   SHA-256 hex digest, an empty character id, and an
   entry with no art and no frozen clips (an entry
   registering nothing refuses; a rig-only entry — art
   hashes present, no frozen clips yet — is permitted).
   With `--meister-bin` + `--project`, the entry is
   filed into meister's registry store (record family
   `sprites`; `meister_sprite_register` /
   `meister_sprite_get` on the meister side). The
   rebuild-from-manifest proof is : frozen
   clips rebuild from the manifest byte-exact; tampered
   or missing pool artefacts refuse by hash; a
   cross-label entry refuses `lane_mismatch`.

## Gates  (Leg 4, 2026-12-19)

Workspace tests 146 passed / 0 failed on the authoring machine and on
the workstation (`cargo test --workspace`); clippy `all` deny clean;
`cargo fmt --check` clean; theodolite bridge diagnostics
0 for the five subject files with a planted-E0308 positive
control reported and then restored byte-identical. The
§10 tool-form run is recorded in
`references/differential-check.md`.
