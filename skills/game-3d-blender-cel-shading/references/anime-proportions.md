# Anime Proportions — head-unit tables

Companion to `game-3d-blender-cel-shading` §6. Head unit = chin-to-crown
length. All heights are total standing height in head units; segment
marks are cumulative from the crown (0) downward, in heads.

## Body by genre

| Register | Total heads | Chin at | Nipple line | Navel | Pubic bone | Knee | Notes |
|----------|------------|---------|-------------|-------|-----------|------|-------|
| Realistic adult (baseline) | 7.5 | 1.0 | 2.0 | 3.0 | 4.0 | 6.0 | Reference only |
| Seinen / adult anime | 6.5–7.0 | 1.0 | 2.0 | 2.9 | 3.7 | 5.4 | Near-real anatomy, mild stylisation |
| Shonen | 6.0–6.5 | 1.0 | 1.9 | 2.8 | 3.5 | 5.0 | Shoulders widen; legs athletic |
| Shojo | 6.5–7.0 | 1.0 | 1.9 | 2.7 | 3.6 | 5.5 | Extra length is all leg; torso shortens |
| Moe / bishojo | 5.0–5.5 | 1.0 | 1.8 | 2.5 | 3.1 | 4.3 | Head mass dominates; limbs soften |
| Chibi / SD | 2.0–3.0 | 0.8 | — | — | — | — | Segments collapse; do not interpolate |

Rules that travel with the table:

- Pick the register **before** modelling; mixing segment marks from
  two rows is the standard way anime proportions go wrong.
- The pubic bone sits at the total-height midpoint in every register —
  if a model's midpoint is elsewhere, the legs or the torso are off,
  and the table says which.
- Shoulder width: 2.0 head-widths (male seinen/shonen), 1.5–1.75
  (female registers), 1.25 (moe). Hip width follows the register, not
  the shoulder.

## Face

- Eye line at the head's vertical midpoint (crown-to-chin 0.5).
- Eye height as a fraction of face height (eye-line to chin):
  moe 1/4–1/5 · shonen/shojo 1/5–1/6 · seinen 1/6–1/7.
- Eye width ≈ 1/5 of head width; inter-eye gap ≈ one eye width
  (wider at moe, narrower at seinen).
- Brow line at 0.35–0.40 of crown-to-chin; brows are shapes, not hair
  cards, at every register.
- Nose: shadow tick, single small wedge, or omitted (moe). Never a
  realistic bridge-plus-tip construction — it fights the flat bands.
- Mouth: one line, one small open shape, or one shadow shape. Placed
  0.72–0.78 of crown-to-chin.
- Ears (when visible): eye-line to nose-bottom band, simplified shell.
- Hair: 3–6 masses (§5 of the skill). The hairline sits 0.15–0.25
  heads above the brow line; the masses must read as one silhouette
  from the front before any interior break is added.

## Hands and feet

- Hand length ≈ 0.75–0.9 of face height (eye-line to chin); fingers
  tapered, joints suggested by crease breaks only.
- Mitten-merged fingers are SD-only. At every other register the hand
  must read finger separation in silhouette at gesture distance.
- Feet simplify to the shoe/last form; toes are a costume decision
  (sandals, barefoot scenes), never default anatomy detail.
