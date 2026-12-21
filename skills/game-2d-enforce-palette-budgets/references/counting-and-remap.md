# Counting and remap — the worked procedure

## Counting algorithm (exact, no tolerance by default)

```
for each frame (split by the assembly manifest):
  reload the frame bytes from disk
  for each pixel with alpha == 255:
     (h, s, v) = hsv(pixel)
     if rgb in spec.declared_neutral_tones: family = NEUTRAL
     elif s < 0.12 or v < 0.08: family = NEUTRAL
     else: family = sector(floor(h / 30deg))   # 12 families
     tones[family].add(rgb)
  semi_transparent = count(0 < alpha < 255)
report per family: len(tones[family]), sorted tone list,
pass/fail vs the spec ceiling; report semi_transparent always
```

Any deviation — a hue tolerance, a minimum-count threshold for
"real" tones — is named in the record with its value (PB-3).
Default is exact counting of distinct RGB values.

## Worked counts (construction proof )

- Refinery worker (32x48 ceiling 3): skin family 2,
  hair family 3, dress family 3, accent family 1, neutrals 2 —
  PASS. Whole-sheet distinct RGBA colours: 24 including
  transparency.
- Pass sprite (48x64, SoulQuest discipline): suit family 4,
  hair 3, skin 2, accent 1 — PASS (floor 4 met by the suit
  family, ceiling 6 respected). Whole-sheet distinct colours: 28.

## Planted-failure fixture (sentinel)

A 32x32 block filled with a 7-step single-hue gradient (seven
distinct tones, one family) must FAIL any budget in this project
(ceiling 6 or 3), and the failure line must name the family and
count 7. A gating run that passes it is void.

## Remap record (required fields)

input hash, target palette (from the spec's ramps, listed),
route (fathom remap_palette nearest / named local mapper),
output hash recomputed from disk, mapped/unmapped counts read
mode-aware, post-remap count table, twin-remap identity result.
