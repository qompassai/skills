# Skill Card: game-2d-author-cel-character-animation

## Description: The project discipline for drawn, code-specified 2D cel characters: a parametric design spec (proportions, hair locks, clothes branches, draw order) instead of per-scene drawing; the geometric cel rule (shadow pass, base shifted toward the light, rim band, tapered line) with a value-census proof; expressions as data swapped on a drawing; poses as angle data; on-twos snap-and-hold timing; and anime staging with a render-based review loop. Every frame is a pure function of the shot spec.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT (adaptation of edenfunf/reelmimic anime-cel, © 2026 ReelMimic contributors)

## Use Case: Building, extending, and animating 2D cel characters and staging drawn-anime shots in project renderers.

## Requirements / Dependencies:

- An project 2D renderer under the frozen-spec law (torogao/lumen paths)
- The shared cel shading law: game-3d-blender-cel-shading
- No external engine, no hosted service, no API key

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Ad-hoc scene drawing and expression crossfades quietly breaking the rig discipline

**Mitigation:** Spec-only character extension and on-a-drawing expression swaps are named rules with eval coverage; the review loop judges renders, not code

**Risk:** Gradient sources melting the cel model in 2D renders

**Mitigation:** The value-census gate — a correct cel frame censuses at a handful of distinct values with zero intermediates (proven in the intake)

## Signature

Signature: unsigned — slot reserved for the root ceremony.
