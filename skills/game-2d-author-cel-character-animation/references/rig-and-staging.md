# Rig and staging — parameter sheet

Companion to `game-2d-author-cel-character-animation`.

## Cel rule parameters (per shape)

- Light: per-shot vector toward the light (screen space) or a
  time-of-day preset (day / morning / evening / night — sky, cloud,
  light direction, and character tint move together).
- Shadow depth `d`: the base-pass shift toward the light, in px at
  render scale; larger `d` = thinner shadow crescent. The intake proof
  used d = 16 px on a 92 px-wide limb and produced a 1,202 px crescent
  with zero gradient values.
- Rim width `r`: thin (proof used 6 px strokes on the light edge).

## Sizes (1080p frame, u = head height)

| Framing | u |
|---------|---|
| Full body | 110–150 |
| Knees-up | 180–260 |
| Bust / close-up | 380–600 |
| Face carrying a read | ≥ 150 minimum |

## Character proportions (head units, from rig practice)

- Hina-class (female, ~5.6 u tall): upper arm 1.02, forearm 0.90,
  hand 0.54.
- Ren-class (male, ~5.9 u tall): upper arm 1.12, forearm 0.97,
  hand 0.60.
- Hand ≈ face length; hanging fingertips reach mid-thigh.
- Relaxed-knee inward turn: ~0.6 reads girlish, ~0.2 boyish (a spec
  value, set per character, not per scene).

## Timing numbers

- On twos: character drawings at 12/s (pose time quantised to
  floor(t·24)/2 at a 24 fps base — the intake proof verified exactly
  12 unique pose values per second).
- Anticipation 4–8 frames; action 2–4 frames; impact frame held
  2–3 frames; reaction inserts 0.5–1 s.

## Staging checklist (per shot)

1. What are the shot's reads, in order, and how long does each need?
2. Which staging carries each read (establishing pan, cut on action,
   focus-line beat, impact frame, reaction close-up)?
3. Light set (TOD or vector) before any character is placed.
4. Characters drawn in world space with the camera open; screen-space
   effects only after the camera closes.
5. Every seam: transition or deliberate cut on action.
