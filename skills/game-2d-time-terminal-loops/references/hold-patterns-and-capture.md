# Hold patterns and the capture protocol

## Hold-pattern table (60 Hz reference tick)

| Delivery fps | Ticks per frame | Pattern (repeating) | Period, 8 frames |
|---|---|---|---|
| 8 | 7.5 avg | 7,8,7,8,7,8,7,8 | 1.000 s |
| 10 | 6 | 6 | 0.800 s |
| 12 | 5 | 5 | 0.667 s |
| 6 | 10 | 10 | 1.333 s |
| 4 (jammed jitter) | 15 | 15 | 2 frames = 0.500 s |

Patterns are written into the timing record as integers. A
fractional average is always expanded to its pattern.

## Magnitude table (columns)

frame pair (incl. last->first) | changed opaque px | anchor
dx, dy | silhouette bbox changed? | face-region changed px |
posture flag (change / offset-only)

Bob-only verdict rule: posture flag offset-only on every pair
=> TL-2, whatever the period row says.

## Capture protocol

1. Play the loop on the named arm (ghostty kitty / foot sixel /
   cell fallback) at delivery size, on the delivery background.
2. Capture frame-exactly for at least two full periods.
3. Re-derive displayed holds from the capture's frame
   timestamps; compare to the spec pattern. Mismatch names the
   arm and the transition (TL-1 / TL-6).
4. File the capture with the timing table; a table without its
   capture is a claim, not a measurement.
