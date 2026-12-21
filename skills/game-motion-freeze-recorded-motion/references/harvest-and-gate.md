# Recorded-motion census  + gate evidence

## The corpus that motivated the tool (2026-12-07 audit §1b)

From `records/`
§1b "Recorded-motion never frozen" and register 
(`records/`):

- **#4 ACCORD** (Ren'Py, the workstation `~/data`, sha256 `8be412675a41d11d780c283369eddcdb63246402f538ac00019294a86929fdfc`): **106 webm** loose in the zip under `game/videos_optimized/`.
- **#8** of the HARVEST-AUDIT set: **257 webm** (title cited by number in the audit; not re-identified in this act).
- **#11 Agent Mirai** (Electron, the workstation `~/data`): **211 MP4** inside `resources/app.asar` under `data/video/…` — verified firsthand in this act by an asar header walk (1,767 files; exactly 211 `.mp4`, 0 `.webm`).
- **#7 AURA** (Unity + Spine, two holdings: `AURA-Hentai-Cards-DIVINE-EDITION` and `Aura` 1.6): **23 skeletons** per the audit; the skeleton data is binary Spine data sealed inside Unity `sharedassets*.resource` files in the zips. No loose `.skel` or Spine JSON exists in any project seat or archive searched in this act (the authoring machine workspace + `~/.local/share` + the workstation pax seats + bulk2 cleanroom archives) — the AURA harvest waits on the Unity-payload → Spine JSON export leg.

## Specimens harvested for the build gate (2026-12-20)

Staged at the workstation `~/app` (extraction route + sha256 recorded before freezing, per FC-3):

| Specimen | Route | sha256 | Frozen result |
|---|---|---|---|
| `Buffer.webm` (ACCORD) | `unzip` member `game/videos_optimized/Buffer.webm` | `4cd4c6d30d969cdf246c7d9ebe2781a76e5c1e08c13152e80555d67d397d5f4f` | 70 frames, VP9 2560×1440, tb 1/60; freeze `43aeaea1c973d940dc935964473428f6022cfefff9a734ca849bdd608b00c686`; fidelity 70/70 hashes, max Δpts 0 |
| `ValVid2.webm` (ACCORD) | same | `2c3b07c85a91ba25aee978aacfc45ba42c571d63760ed1aa4dc37f276748169c` | 240 frames, VP9 1920×1080; freeze `7a23188b80f19ce2905025f8d88d6d3f371bc15d334f92c7fbb3b0e5bd0c874b`; fidelity 240/240, max Δpts 0 |
| `mirai-result.mp4` (Agent Mirai) | asar member `data/video/turn/result.mp4` (offset walk) | `206511c686d7190630d4dcecdfce88756820d8c95ee97c763807b73efba3061a` | 84 frames, H.264 1280×720; freeze `56eef275816fa75fbd454820923dff73da7bf428fa27341da0cabc37a9d52a7c`; fidelity 84/84, max Δpts 0 |
| `spine-constructed.json` | **constructed specimen** (Spine 4.1.24 JSON grammar: 3 bones, 2 slots, mesh deform, IK, events, draw order; 2 animations) — labelled constructed because no harvestable project Spine JSON exists (see AURA above) | `12ab4b0f6ca96d845863ceb817c7aabcf6dd5024cc35bfc84a0510279ea21e63` | 12 tracks, 28 keys, duration 1.5 s; freeze `76cc67dc2664e58df7e43a6cefe9bc4dea941c1d2185e9537d63947934510a9f` — **identical on the authoring machine and the workstation** (cross-host determinism); fidelity 2,184 samples, max abs err 0.000518 ≤ 0.002, 0 text mismatches |

Twin freeze and twin render were byte-identical for every
specimen. Gate artefacts: the authoring machine
`records/ workstation/` (pulled back
hash-verified) and the the workstation seat's `gate/` directory.

## Quantisation law (as built)

- Times: microseconds (Spine) — round-half-even.
- Scalar values: milli-units (×1000) — round-half-even.
- Bezier control points: 1e-7 units (the extra precision
  keeps curve-shape error under the fidelity tolerance at
  the largest segment deltas).
- Video times: the stream's own timebase ticks, transcribed
  exactly (no quantisation — the source of the 0-tick
  tolerance).
- Stepped/text data (attachment names, event payloads, draw
  order): carried verbatim, never quantised, never
  interpolated.
