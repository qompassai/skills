---
name: game-3d-blender-cel-shading
description: >-
  Cel / anime art direction for Blender characters and props in the estate:
  flat tonal regions (2–4 value steps), hard shadow terminators, the Eevee
  Shader-to-RGB + constant-ColorRamp toon stack, specular and rim as graphic
  bands, inverted-hull outlines (Freestyle / Line Art as named alternatives),
  a single-key lighting rig, head-unit proportion tables by genre, and palette
  discipline — with the value-census gate that proves a render actually broke
  into hard bands. Use when lookdev-ing an anime or cel-shaded character or
  prop in Blender, when a toon render comes back soft, gradient-washed, or
  PBR-looking, or when choosing between the Eevee ramp stack and the Cycles
  Toon BSDF route. Trigger keywords: cel shading, toon shader, anime style
  blender, Shader to RGB, ColorRamp constant, inverted hull, hard shadow
  terminator, anime proportions head units.
compatibility: >
  Requires the estate Blender build on primo at /opt/Blender/bin/blender (5.3.0) driven headlessly (--background --python <driver>) for the Blender route, or the deployed lumen cel route at primo /opt/lumen/bin/ for estate cel stills; the Shader-to-RGB stack is Eevee-only.
metadata:
  category: scene-3d
  content_label: sfw
---

# Blender Cel Shading — flat bands, hard terminators, clean silhouettes

The anime/cel look is a *quantisation* discipline: every surface resolves
into a small number of flat value bands separated by hard terminators, the
silhouette carries a graphic outline, and the proportions speak the anime
language (large simplified eyes, hair as masses, genre-set body ratios).
Anything that reintroduces continuous gradients — PBR noise, subsurface,
soft GI wash, a linear-interpolated ramp — melts the look. This skill is
the procedure, the parameters, and the gate.

## 0. Lane and provenance

- `content_label = sfw`. SFW tree and repos only (Bloch lane law).
  Adult-character application lives in the NSFW sibling
  `game-nsfw-3d-blender-cel-shading` (NTRanch tree only); the shading
  mechanism is the same, the proportion language and canon rules differ.
- Derived from the tenet skeleton of arjun988/blender-skills
  `anime-style` v1.0.0 (MIT, © blender-skills contributors) — intake
  2026-12-23, hatch `~/workspace/anime-style-intake-20261223/RECORD.md`.
  The source is a checklist of tenets with two thin references; every
  procedure, parameter, gate, and eval here is estate-authored. No source
  text is reproduced. One source claim is corrected at §8 (the
  Shader-to-RGB node is Eevee-only; it is not a Cycles route).

## 0.1 Route of record (fold-in, 2026-12-24)

- **Designated native route: lumen** (the SFW engine of record,
  qompassai side). ~~Lumen's cel capability is NOT yet built —
  the gap is recorded as the residual in hatch
  `~/workspace/cel-capability-torogao-ardor-20261223/RECORD.md`
  (fold-in chapter). Until it lands, **Blender remains this
  skill's route of record** and the procedure below is the
  working route.~~ **Struck 2026-12-24 — the lumen cel
  capability LANDED**: lumen 0.6.0 (qompassai/lumen main
  `30571d4`), cel core `vendor/lumen-cel` (workspace crate
  `crates/lumen-cel`), MCP tools `cel_render` / `cel_census`
  (Full profile), CLI faces `lumen cel render|census`, and the
  `lumen-cel-still` binary, all deployed at primo
  `/opt/lumen/bin/`. The §9 census gate passes on lumen's own
  committed fixture (exactly 10 distinct subject values —
  3 materials × 3 bands + outline ink; top-8 share 0.9793; all
  bands in every material; twin renders byte-identical), and
  the fold-in loop was probed end-to-end on the deployed
  server (render → census PASS, census over the written frame
  PASS). Build record: hatch
  `~/workspace/lumen-cel-capability-20261224/RECORD.md`. The
  Blender procedure below remains the working route for
  Blender-side work; lumen is the native route for estate cel
  stills.
- The NSFW sibling's native route (torogao cel mode, authored
  through ardor) sits on the other side of the engine-separation
  doctrine; it is not an SFW route and is not named here as one.
  The cel law itself (thresholds, ratios, gain discipline, §9
  gate) is the shared spec ~~the lumen build will implement
  when commissioned~~ the lumen build implemented on
  2026-12-24 (see the struck note above).

## 1. The five tenets (non-negotiable)

1. **Flat tonal regions** — 2–4 value steps per material, never a gradient.
2. **Hard shadow terminators** — the lit/shadow boundary is a graphic
   edge; specular is a drawn shape or absent, never a soft highlight.
3. **Line / silhouette clarity** — every hero asset carries an outline
   route (inverted hull by default) so the silhouette reads at thumbnail
   size.
4. **Proportion language** — eyes, hair masses, and simplified anatomy
   per the genre table (§6); realistic anatomy with a toon shader on top
   reads as neither.
5. **Palette discipline** — limited hues, shadow colours derived from the
   base by rule (§7), one accent hue used sparingly.

## 2. The cel material (Eevee, primary route)

Engine: **Eevee** (API enum `BLENDER_EEVEE` in 5.3 — the "Next" rename
is UI-only). The node that makes the look —
**Shader to RGB** — exists only in Eevee; see §8 for the Cycles route.

Per material, build this chain (full node-by-node procedure with socket
names in `references/cel-shader-setup.md`):

```
Principled BSDF (flat base colour, Roughness 1.0, Specular IOR Level 0)
  → Shader to RGB
  → Math (MULTIPLY by the rig gain G — §2 calibration)
  → ColorRamp (Interpolation: CONSTANT)
  → Emission (Strength 1.0)
  → Material Output (Surface)
```

The Emission tail makes the banded result the final colour, immune to
further light response — that is what keeps the bands flat under any rig.
For large environment props that must sit in scene light, the ramp output
may instead feed a Principled Base Color; character and hero materials
always take the Emission tail.

### Calibration — the gain G (measure, never assume)

Shader to RGB does **not** return a 0–1 lighting factor. Measured on
the reference rig (§4: Sun 2.5, angle 0.01 rad, world 0.1) with a white
probe sphere, its output over the visible sphere runs from a 0.008
ambient floor to a **0.231 maximum** at the sub-light point — a naive
0–1 ramp puts every pixel in the lowest band (proven at intake; the
probe and its census are in the intake record). So the chain carries a
gain: multiply the Shader-to-RGB output by **G = 0.85 / (measured
sub-light maximum)** for the shipping rig — **G = 3.7** on the
reference rig — and set ramp thresholds in the normalised space that
gain creates. Re-measure G whenever the key's strength changes
(thresholds then hold; G scales inversely with sun energy). The probe
is a 30-second render: white Principled sphere, ramp replaced by a
linear black→white pass-through, read the subject maximum.

### Ramp tables (stop position → band, normalised post-gain space)

With CONSTANT interpolation the ramp returns the colour of the rightmost
stop at or below the input value, so stop positions *are* the terminator
thresholds.

| Steps | Stops (position) | Use |
|-------|------------------|-----|
| 2 | 0.00 shadow · 0.18 lit | Graphic / posterised, props, distant characters |
| 3 | 0.00 deep shadow · 0.12 shadow · 0.30 lit | **Default** for characters |
| 4 | 0.00 deep shadow · 0.12 shadow · 0.22 mid · 0.38 lit | Large faces, hero close-ups |

Band colours derive from the material's base colour `B` by value ratio,
hue held (shadow bands may rotate hue 5–10° toward blue/violet — §7):

| Band | Value ratio vs lit |
|------|--------------------|
| lit | 1.00 (base itself) |
| mid | 0.78 |
| shadow | 0.58 |
| deep shadow | 0.36 |

### Specular as a graphic band

Never leave a Principled specular lobe smooth. Either kill it
(Roughness 1.0, Specular IOR Level 0 — the default above) or draw it:
a second Principled (Roughness 0.35) → Shader to RGB → the same rig
gain (§2 calibration) → ColorRamp CONSTANT with stops at 0.00 (black)
and a threshold starting at 0.50 in normalised space (tune on the §6
proof sphere — the glossy response differs per material), added over
the diffuse result with an Add Shader before the Emission tail. The band
is a hard shape that moves with the light — a drawn highlight, not a
gloss.

### Rim as a flat band

Layer Weight (Facing) → ColorRamp CONSTANT, stops 0.00 (rim colour) and
0.62 (black) → Add Shader over the banded diffuse. The rim is one flat
band of fixed colour (usually the key's colour, value ratio 1.1–1.25×
the lit band), never a Fresnel gradient.

### Emission regions

Eyes' highlights, screens, magic accents, and any region that must read
as unlit graphic colour: a plain Emission material with the exact sRGB
colour, no ramp. Keep the count small — an emission region is an accent
(§7), not a shading strategy for whole surfaces.

## 3. Outlines

**Default: inverted hull.** Add a second material slot holding the
outline material (Principled or Emission, near-black or darkened base
hue, **Backface Culling ON — and Backface Culling for shadows ON**:
without the shadow flag, Eevee's shadow pass renders the flipped
shell as a solid blob and the asset shadows itself into its deepest
band everywhere; see the setup reference §4), then a Solidify
modifier:

- Thickness: 0.4–1.0 % of the character's height (start 0.006 × height,
  tune per asset; state the value in the asset's record)
- Offset: −1.000 (shell pushed fully outward)
- Flip Normals: ON
- Material Offset: the outline slot index
- Crease Inner/Outer: as needed to keep the hull off sharp concavities

The culled backface shell renders as a rim of the outline colour around
the silhouette. It previews in the viewport, costs almost nothing, and
survives animation — which is why it is the default.

**Freestyle** (View Layer properties) is the stills alternative:
Silhouette + Contour + External Contour line set, thickness 1.0–1.5 px.
It draws interior feature lines the hull cannot, but it is a render-time
pass with no viewport truth and a real time cost per frame — stills and
poster work, not the animation default.

**Grease Pencil Line Art** is the middle route when interior lines must
animate: an object Line Art modifier per hero asset, thickness matched
to the hull weight. Heavier scene bookkeeping; adopt per production,
not per asset whim.

## 4. Lighting rig

- **One key.** A single Sun (Strength 2.0–3.0, Angle ≤ 2°) or one Spot
  from a graphic angle (high side, ~45°). The key's direction *is* the
  terminator design; place it before touching ramps.
- **World:** Strength 0.05–0.20, neutral or faintly keyed to the scene's
  ambient hue. The world is a floor, never a second light.
- **No GI wash.** Eevee raytracing / screen-space GI off or minimal for
  cel work; ambient occlusion, if used at all, is a multiply at ≤ 0.25
  in creases only — never the shadow mechanism.
- **Colour management:** View Transform **Standard**, Look **None** for
  graphic work. AgX/Filmic compress highlights and can pull a hard
  terminator into a shoulder; if a production mandates AgX, re-derive
  the ramp thresholds under it and record the change (the §9 census gate
  is run under the shipping transform either way).
- Test under the shipping key from the first material, not after
  modelling — a cel material is only meaningful under its rig.

## 5. Modelling notes that the shading depends on

- Hair as **masses**: 3–6 large interlocking volumes per hairstyle, each
  one material, each with a drawn shadow shape. Strands and alpha-card
  hair fight flat shading and lose.
- Simplify secondary forms; remove micro-detail that would alias inside
  a flat band.
- Put a crease (edge loop, crease weight, or a geometry split) wherever
  a colour break must hold still under animation — the ramp follows the
  light, the crease follows the form; breaks that matter are supported
  by both.
- Shade smooth with split normals under artist control; auto-smooth
  artefacts show up as wandering terminators.

## 6. Proportions (head units)

Total height in head-units (head = chin-to-crown). Full table with facial
placement in `references/anime-proportions.md`.

| Genre / register | Heads | Notes |
|------------------|-------|-------|
| Realistic adult (reference) | 7.5 | Not an anime register — the baseline the others push from |
| Seinen / adult anime | 6.5–7.0 | Smallest eye push; anatomy near-real |
| Shonen | 6.0–6.5 | Athletic builds, mid eye push |
| Shojo | 6.5–7.0 | Legs lengthened; torso shortened |
| Moe / bishojo | 5.0–5.5 | Largest eye push; head reads big at same body mass |
| Chibi / SD | 2.0–3.0 | Different grammar entirely; do not interpolate from moe |

Eyes: eye line at the head's vertical midpoint; eye height 1/4–1/5 of
face height (moe) down to 1/6–1/7 (seinen); lids simplified to 2–3
shapes; nose a shadow tick or a single small form; mouth one line or one
small open shape. Hands stylised but readable — mitten-merged fingers
only at SD scale.

## 7. Palette discipline

- ≤ 5 hues per character (skin, hair, main costume, secondary costume,
  accent). Props inherit the scene's palette, not their own.
- Shadow colours are **derived, never picked**: same hue family as the
  base, value by the §2 ratios, optional 5–10° rotation toward
  blue/violet for the two shadow bands. A shadow colour from a different
  hue family breaks the material's identity.
- The accent hue covers ≤ 10 % of the character's visible surface.
- Backgrounds sit a value step away from the character's nearest band,
  or the outline (§3) does the separation — never both by accident.

## 8. Cycles route — and a correction to the source

**Shader to RGB is an Eevee-only node.** In Cycles the chain above
renders unlit-wrong. The Cycles route is the **Toon BSDF** (Diffuse and
Glossy components): Size sets the terminator position (0.3–0.6 for the
§2 thresholds' equivalent), Smooth → 0.0 for hard breaks. Expect to
re-tune per material, expect noisier band edges at low samples, and
re-run the §9 census — a material proven in Eevee is not proven in
Cycles. Default productions to Eevee; Cycles is the exception with its
own proof.

## 9. Verification — the value-census gate

A render is cel only if it *measures* cel. Gate (instrument of record:
the intake proof driver, §10):

1. Render the asset under the §4 rig at proof size, with
   `dither_intensity = 0` — dither is ±1-LSB output noise that splits
   every flat band into phantom values; the census measures shading,
   not the ditherer.
2. Census the distinct RGB values of the delivered PNG over the
   subject region (subject = pixels differing from the background /
   field values, which are named in the census output).
3. PASS requires: ≤ 40 distinct values total in the subject, AND the
   top 8 values cover ≥ 95 % of subject pixels, AND every material on
   the subject shows ≥ 1 hard terminator (a band boundary — checked by
   the presence of ≥ 2 of its ramp band colours in the census).
4. A gradient melt shows up as hundreds of low-share values; the gate
   names it instead of arguing about taste.

Run the gate per material family at lookdev, and once on the assembled
character before animation.

## 10. Dual usability

- **By hand:** every parameter above is a named field in Blender's UI
  (node editor, Solidify panel, View Layer Freestyle panel, World and
  Render properties). The ramp tables and ratios are the hand-tuning
  contract — a human following §2–§4 in the GUI lands on the same look.
- **Through code:** the whole stack is `bpy`-scriptable headlessly.
  Route of record: primo `/opt/Blender/bin/blender` (5.3.0) with
  `--background --python <driver>`; estate driver discipline per
  `dev-python-blender-apply-tiger-style`; scene census/render helpers
  per the `custom.blender` connector; the authoring loop that consumes
  lookdev is `game-3d-drive-blender-authoring-loop`. The intake proof
  driver (seat copy + hash) is cited in `references/touch-map.md`.

## 11. Refusals — named failure modes

- **PBR noise as the primary look** — roughness/metalness texture detail
  under a ramp reads as dirt inside flat bands. Refused.
- **Over-subsurface** — SSS radius > 0 on skin (or any hero material)
  bleeds light across the terminator and melts the break. SSS = 0.
- **Gradient ramps** — Linear / B-Spline / Ease interpolation on a cel
  ramp. The interpolation field is CONSTANT or the material is not cel.
- **Soft GI / AO as the shadow mechanism** — shadows come from the key
  through the ramp, not from a wash.
- **Shader-to-RGB in Cycles** — §8; use Toon BSDF and re-prove.
- **Strand/card hair on a cel character** — §5; masses or the character
  is out of this skill's grammar.
- **Unlit-emission everything** — flat Emission with no ramp anywhere
  is a colouring-book fill, not cel shading; the terminator must exist.
- **Hull shadowing the asset** — an inverted hull whose outline
  material lacks Backface-Culling-for-Shadows renders the whole
  asset in its deepest band (the shell fills the shadow map). The
  symptom reads as "the light stopped working"; the cure is the
  shadow-culling flag (§3), never more light.

## Guardrails

- Preconditions: the shipping lighting rig (one key, world floor, Standard view transform) is in place before materials are judged — a cel material is only meaningful under its rig — and the gain G has been measured on the current rig, never assumed.
- Forbidden: subsurface weight above 0 on a hero material; a cel ramp with non-CONSTANT interpolation; soft GI/AO as the shadow mechanism; Shader to RGB in a Cycles chain; strand or card hair on a cel character; shadow colours picked from a different hue family instead of derived by the band ratios.
- Stop conditions: the value-census gate fails (over 40 distinct subject values, top-8 share under 95%, or a material with no hard terminator) — the look does not ship; the gradient source is found and killed, then the census re-runs.
- Owner-escalation acts: none by default; adopting Grease Pencil Line Art or a Cycles exception is a per-production decision recorded in the production's record, not an asset-level whim.

## Outputs

- Artefacts: the cel materials (the Eevee ramp stack per material, or the Cycles Toon BSDF route with its own proof), the outline route (inverted hull by default), the lighting rig settings, and the value-census gate result for the asset.
- Homes: materials and rig land in the character or prop's own scene home; the census result rides the asset's record; estate cel stills may take the native lumen route at /opt/lumen/bin/ where the job names it.
- Formats: 2–4 flat value steps per material with band colours derived from the base by the §2 ratios; ramp stops stated in normalised post-gain space with the measured G recorded.
- Verification: the §9 value-census gate on the delivered render — at most 40 distinct subject values, top 8 covering at least 95% of subject pixels, at least 2 band colours per material — run under the shipping transform.
- Failure output: the gradient source or census violation named with its numbers — never a render argued cel on taste while its census says gradient.

