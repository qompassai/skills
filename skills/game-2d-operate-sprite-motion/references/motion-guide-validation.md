# Motion-guide validation — sprite-motion

Verified in RE-2 §4 against `src/guide.ts:7-79`; enforced
in the project build by `sprite-motion-core::guide::
parse_guide`, the CLI verbs `guide-check` / `guide-eval` /
`guide-apply`, and the MCP tool `sprite_motion_guide_check`.

## The document

Format `curves-1`: a format tag, a `channels` object
(channel id → `{keys, allowance}`), and an optional
`ground` flag. Channels 0/1 are in fractions of character
height; channels 2..=19 and 21 are in degrees.

## Validation rules (all enforced, in order)

| Rule | Bound | Refusal |
|---|---|---|
| Document parses as JSON and format tag ∈ {`OpenSprite/curves-1`, `SpriteRig/curves-1`} (legacy alias accepted, identical channels) | — | `Choose an OpenSprite motion guide.` |
| Channel set non-empty | — | `Choose an OpenSprite motion guide.` |
| Channel id matches `/^([0-9]|1[0-9]|21)$/` — ids 0–19 and 21 only, canonical decimal form | ch 20 (cycle phase) never guidable; 22–24 refuse | `Invalid motion guide keyframes.` |
| Keys present and non-empty per channel | ≥1 key | `Invalid motion guide keyframes.` |
| Each key exactly `[finite, finite]` | both elements finite numbers | `Invalid motion guide keyframes.` |
| Key time | ∈ [0, 86400], **strictly increasing** across the channel's keys | `Invalid motion guide keyframes.` |
| Key value magnitude | \|value\| ≤ 1 for channels 0–1; ≤ 1080 otherwise | `Invalid motion guide keyframes.` |
| Allowance | finite, ∈ [0, 180]; 0 = hard pin | `Invalid motion guide keyframes.` |
| File size at load | ≤ 2 MB (`src/video.ts:124`) | load refusal |

Those two strings are the only error texts the validator
produces: the choose-a-guide message for an unparseable
document, a wrong format tag, or an empty channel set;
the invalid-keyframes message for any channel, key, or
allowance violation. A failing guide is refused whole —
never partially applied, never clamped into validity.

## Evaluation semantics

- `curve_value`: Fritsch–Butland Hermite over the keys
  (harmonic-mean tangents; endpoint tangents 0); outside
  the key range it clamps to the end values.
- `guided()`: `unit = id<2 ? 1 : π/180`;
  `out = center + (limit ? limit·tanh(error/limit) : 0)`,
  where `error` is linear for channels 0–1 and wrapped
  otherwise, and a missing channel is treated as on-curve
  (`p[id] ?? center`). `allowance = 0` hard-pins the
  channel to the curve.
- Ground mode re-derives `out[1]` from FK (offsets added
  before `solve`), exactly as RE-2 §4 records from
  `guide.ts:68-77`.

## By hand

```
sprite-motion guide-check <guide.json>
sprite-motion guide-eval <guide.json> --channel <id> --t <seconds>
sprite-motion guide-apply <art.png> <clips.json> <guide.json> [-o <out.json>]
```

`guide-check` is the gate: run it before any `guide-apply`
or freeze that consumes the guide, and record its verdict
with the clip's provenance.
