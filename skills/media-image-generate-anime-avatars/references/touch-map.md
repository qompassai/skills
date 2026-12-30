# Touch map — media-image-generate-anime-avatars

Tools, models, processes, and paths this skill touches.

## Generation routes (project-local only)

- **wai** — txt2img origination for all new images (project generator of
  record). No other originator.
- **iris** — face/eye unification passes over a generated set.
- **primo-local Qwen edit** — img2img restyle for photo-to-anime
  (internal route; the same route `media-art-direction-run-loop` names
  as its default edit path).
- Raster assembly: PIL / ImageMagick on hatch or primo.

## Adjacent project skills

- `game-character-produce-character-art` — full character-art sets under
  keeper governance (portraits, face sets, expression portraits, idle
  strips). This skill defers to it when the ask grows past avatars and
  small sheets.
- `game-3d-blender-cel-shading` — the modern-TV-cel family rendered in
  Blender; shares the cel grammar, different medium.
- `media-art-direction-run-loop` — keeper-chain iteration discipline for
  generated art.
- NSFW sibling: `game-nsfw-image-generate-anime-avatars` (NTRanch tree).

## Records

- Intake of record: hatch
  `~/workspace/anime-intake-batch2-20261223/RECORD.md` chapter 1.
- Source (census only, never executed): skills.sh listing
  `eachlabs/skills/anime-avatar-generation`; source clone at hatch
  `~/workspace/anime-intake-batch2-20261223/sources/eachlabs-skills/`
  (the named skill is absent from the repo at HEAD; census rests on the
  listing text + the repo's sibling skills for the API pattern).
