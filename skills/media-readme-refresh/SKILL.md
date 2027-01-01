---
name: media-readme-refresh
description: >-
  Regenerate light-show README companion media: animated GIFs from the
  sprite sheets, 64x64 profile PNGs, consistent sizing, transparency
  cleanup, blank-image detection, and table updates. Trigger when README
  companion art looks wrong, has blank images, or needs new GIFs.
compatibility: Requires python3 with Pillow (PIL) and a checkout of the light-show tree — the generation code reads the sprite sheets under game/assets/sprites and writes the companion set under assets/art/companions, so it runs in that tree, never against a bare sheet copy.
metadata:
  domain: art-and-media
---


# README Media Refresh

Regenerate the companion GIFs and profile images for the light-show README.
Covers the full pipeline: sheet → GIF, profile extraction, blank detection,
and table markup.

Plain-English version: turn the sprite sheets into clean, same-sized animated
GIFs and profile icons, catch the ones that come out blank, and update the
README table.

## 1. Sheet layout

- Base: `game/assets/sprites/<char>/<char>_sheet_fullbody.png` — 384×1152,
  frames 96×192, 4 cols × 6 rows.
- Mature: `game/assets/sprites/<char>/<char>_sheet_fullbody_mature.png` —
  1152×3456, frames 288×576, 4 cols × 6 rows.
- Output GIFs: **144×288**, all four companions identical.

## 2. Generate GIFs from sheets

**Output set  (verified against the light-show tree,
2026-12-01):** `assets/art/companions/` contains only the legacy
`*_animated.gif` files (plus `*_portrait.jpg` and
`*_profile_64.png`) — **no `_base` or `_mature` GIF exists**.
The earlier `_base`/`_mature` two-variant output set is
superseded; do not generate or reference those filenames.
Generate the legacy `*_animated.gif` directly:

```python
from PIL import Image
import os
SPR = "game/assets/sprites"
OUT = "assets/art/companions"
for comp in ["seraphine", "ondine", "linka", "lattice"]:
    # Source sheet/frame size per companion as on disk; the
    # generation parameters below are the proven ones
    # (row 0, 4 frames, 144×288, 180 ms — run verbatim
    # 2026-10-06).
    path, fw, fh = f"{SPR}/{comp}/{comp}_sheet_fullbody_mature.png", 288, 576
    sheet = Image.open(path).convert("RGBA")
    frames = []
    for i in range(4):  # row 0, 4 frames
        f = sheet.crop((i*fw, 0, (i+1)*fw, fh))
        d = list(f.getdata())
        f.putdata([(0,0,0,0) if px[3] < 16 else (*px[:3], 255) for px in d])
        frames.append(f.resize((144, 288), Image.LANCZOS))
    out = f"{OUT}/{comp}_animated.gif"
    frames[0].save(out, save_all=True, append_images=frames[1:],
                   duration=180, loop=0, disposal=2)
```

Note: for the 12-frame breathing idles, see the `companion-idle-animation`
skill — those are the superior idle versions and supersede
this refresh's GIFs where they land.

## 3. Profile images (64×64)

Extract the head from the mature sheet's first frame. The head is NOT at the
top of the frame — find it programmatically:

```python
sheet = Image.open(f"{SPR}/{comp}/{comp}_sheet_fullbody_mature.png")
frame = sheet.crop((0, 0, 288, 576))
top = frame.crop((0, 0, 288, 300))
bbox = top.getbbox()  # actual content bounds
# Crop a square around the head region, resize to 64x64
```

**Always verify**: count opaque pixels. A working profile has 1500+ opaque
pixels out of 4096. The 2026-10-02 incident: Séraphine and Linka shipped as
96-byte blank PNGs (58 and 82 opaque pixels) because of hardcoded crop
coordinates that missed the head.

```python
d = list(Image.open(out).convert("RGBA").getdata())
opaque = sum(1 for px in d if px[3] > 16)
assert opaque > 1000, f"{comp} profile is blank!"
```

## 4. README table

**One row** (verified against `README.md` in the light-show
tree, 2026-12-01), using the legacy GIFs, one-word tech labels:

```
| | | | |
|---|---|---|---|
| ![Séraphine](assets/art/companions/seraphine_animated.gif)<br>**Séraphine** — Fiber | ![Ondine](assets/art/companions/ondine_animated.gif)<br>**Ondine** — Coax | ![Linka](assets/art/companions/linka_animated.gif)<br>**Linka** — Mobile | ![Lattice](assets/art/companions/lattice_animated.gif)<br>**Lattice** — Ethernet |
```

Labels : Séraphine — Fiber, Ondine — Coax,
Linka — **Mobile**, Lattice — **Ethernet**. One word each.
(The earlier "locked 2026-10-02" labels Linka — Wireless /
Lattice — Wired and the two-row mature/base table are
superseded and contradicted by the README  — do
not restore them.)

## 5. Commit and push

Stage `README.md` + `assets/art/companions/`, show `git diff --cached --stat`,
commit, push, verify `git ls-remote origin main` matches local HEAD.
Push discipline (): there is **no pre-granted push
authorisation for this workflow** — a refresh request does not
itself authorise a push. Each push needs the user's per-push
confirmation naming the exact files/content in scope, given at
commit time; that authorisation is consumed on that scope
only.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.

## Guardrails

- Preconditions: the run is inside the light-show tree, the sprite sheets exist at the §1 paths, and the output set of record (the legacy *_animated.gif set) is the target — the superseded _base/_mature set is never regenerated.
- Forbidden: hardcoding crop coordinates for profile heads — the head is found programmatically and the opaque-pixel count is asserted (a working profile has 1500+ opaque pixels of 4096); restoring the superseded two-row table or the superseded one-word labels; referencing a GIF or profile filename the run did not produce.
- Stop conditions: a profile asserts blank (1000 opaque pixels or fewer) — the crop is re-derived, never shipped; a companion's sheet is missing — that companion is named as skipped, not silently dropped.
- user-escalation: none in the ordinary run — commit and push follow §5 and the standing push discipline of the commissioning task.

## Outputs

- Artefacts: the legacy companion set — one *_animated.gif per companion (144×288, 180 ms, looped), one *_profile_64.png per companion (64×64, opaque-pixel verified), and the updated README table using the labels of record.
- Homes: assets/art/companions/ in the light-show tree, with the README table updated in the same tree; commit and push per §5.
- Formats: animated GIF, 64×64 PNG, and the README's one-row Markdown table.
- Verification: every profile's opaque-pixel count is asserted over 1000 (working profiles 1500+ of 4096), every GIF is generated from the sheet of record at the proven parameters, and the table references only files the run produced.
- Failure output: the named companion and the failed assertion (blank profile, missing sheet) — never a blank image shipped into the table.
