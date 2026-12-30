# Avatar procedure — parameters and checklists

Companion to `media-image-generate-anime-avatars`. All routes are
project-local (SKILL.md §1).

## Working sizes

- Generation canvas: square 1:1 for avatars (bust framing); full-body
  designs at 3:4 portrait.
- Profile crop: face centred on the eye line; head = 60–70 % of frame
  height; leave the hair silhouette inside the frame with margin.

## Prompt stack (order matters)

1. Subject: identity-bearing description (hair silhouette + colour,
   eye colour/shape, signature costume elements, distinguishing marks).
2. Family grammar tags (SKILL.md §3) — re-asserted verbatim in every
   prompt of a batch; scene context silently drifts them.
3. Palette: named or hex colours for hair, eyes, signature costume.
4. Framing: bust / full body / sheet view name.
5. Negatives (route permitting): photorealistic, 3d render, blurry
   gradients, soft airbrush, lineless — except in the soft-storybook
   family, where the line/edge negatives are dropped.

## Photo-restyle strength ladder (Qwen edit route)

- Start moderate. Identity geometry (face proportions, pose, marks)
  must survive; only rendering changes.
- Identity lost → step strength down, retry. Two failures at the floor
  of the ladder → report the photo as a poor restyle candidate rather
  than forcing it.

## Sheet assembly

- Views: front · three-quarter · profile · back · one expressive face.
- Neutral ground; palette swatches along the foot; the anchor's record
  line (route, parameters, SHA-256) printed in the sheet's record, not
  on the image.
- Each view conditioned on the anchor image, never on the previous
  view (drift chains).

## Batch discipline

- Anchor first (§2 of the SKILL), then variants.
- Short batches per character; a second character starts from its own
  anchor, never from a sibling's outputs.
- Face drift inside a set → one iris unification pass over the set.
