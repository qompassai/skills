# Cel Shader Setup — node-by-node procedure (Eevee, Blender 5.3)

Companion to `game-3d-blender-cel-shading` §2–§4. Every step names the
UI field or the `bpy` property so the hand route and the code route land
on the same material.

## 0. Scene preconditions

- Render engine: Eevee (`scene.render.engine = 'BLENDER_EEVEE'` —
  in Blender 5.3 the RNA enum kept the pre-rename value; `BLENDER_EEVEE_NEXT`
  is not an accepted enum and raises TypeError. Proven at the intake proof).
- Colour management: View Transform `Standard`, Look `None`
  (`scene.view_settings.view_transform = 'Standard'`,
  `look = 'None'`). If the production mandates AgX, stop and re-derive
  thresholds (§8 of the skill) — do not mix.
- World: one World shader, Background colour = scene ambient hue,
  Strength 0.05–0.20.

## 1. Base banded material

Nodes, in build order:

1. **Principled BSDF** (`ShaderNodeBsdfPrincipled`)
   - Base Color = the material's lit-band colour (sRGB)
   - Roughness = 1.0 · Metallic = 0.0 · Specular IOR Level = 0.0
     (`inputs['Specular IOR Level']` = 0.0) · Subsurface Weight = 0.0
2. **Shader to RGB** (`ShaderNodeShaderToRGB`)
   - Principled `BSDF` out → Shader-to-RGB `Shader` in
3. **Math — rig gain** (`ShaderNodeMath`, `operation = 'MULTIPLY'`)
   - Shader-to-RGB `Color` out → Math input 0; input 1 = **G**
   - G calibrates the ramp input (skill §2): G = 0.85 / (measured
     sub-light maximum of Shader-to-RGB under the shipping rig).
     Reference rig (Sun 2.5, angle 0.01 rad, world 0.1): measured
     maximum 0.231 → **G = 3.7**. Measured at intake with the probe
     sphere (white Principled, linear pass-through ramp): output
     range 0.008 floor → 0.231 max. Without this gain every pixel
     lands in the ramp's lowest band.
4. **ColorRamp** (`ShaderNodeValToRGB`)
   - `color_ramp.interpolation = 'CONSTANT'`
   - Elements per the step table (normalised post-gain positions;
     positions are terminator thresholds):
     - 2-step: (0.00, shadow) (0.18, lit)
     - 3-step: (0.00, deep) (0.12, shadow) (0.30, lit) — default
     - 4-step: (0.00, deep) (0.12, shadow) (0.22, mid) (0.38, lit)
   - Element colours: lit = base; mid = base × 0.78 value; shadow =
     base × 0.58; deep = base × 0.36. Multiply in HSV value, hue held
     or rotated ≤ 10° toward blue/violet for shadow/deep only.
   - Math `Value` out → ColorRamp `Fac` in
5. **Emission** (`ShaderNodeEmission`)
   - ColorRamp `Color` out → Emission `Color` in · Strength = 1.0
6. **Material Output** — Emission `Emission` out → Output `Surface` in

Skin, cloth, hair, and prop materials all use this shape; only the base
colour, step count, and (for hair) the specular band differ.

## 2. Specular band (hair and hard surfaces)

Add before the Emission node:

1. Second **Principled BSDF**: Base Color = specular tint (usually the
   base colour at value × 1.15), Roughness = 0.35, Specular IOR
   Level = 0.5.
2. Second **Shader to RGB** ← its `BSDF` out, through the same rig
   gain (its own Math node, same G).
3. Second **ColorRamp**, CONSTANT: (0.00, black) (threshold, white) —
   threshold starts at 0.50 in normalised space; the output is a mask,
   not a colour. Tune the threshold on the §6 proof sphere.
4. **MixRGB** (Multiply) or an **Add Shader**: combine mask × specular
   tint over the diffuse ramp output. In shader space: diffuse ramp →
   Emission A; mask-driven Emission B (colour = tint, strength = mask);
   Add Shader(A, B) → Output.

The highlight is now a hard shape whose edge is the threshold.
Moving the threshold ±0.03 (normalised) is the size control; never
soften it with Smooth/interpolation.

## 3. Rim band

1. **Layer Weight** (`ShaderNodeLayerWeight`), Blend = 0.5; use the
   `Facing` output.
2. **ColorRamp** CONSTANT: (0.00, rim colour) (0.62, black). Facing is
   1 at silhouette edges after the ramp's inversion through the stops
   as ordered — verify on the proof sphere (§6) and flip the stop
   order if the band lands centre-face instead of at the rim.
3. Drive an **Emission** (Strength 1.0) with the ramp output and Add
   it over the banded result, same as §2 step 4.

Rim colour: the key light's colour at value ratio 1.1–1.25 × lit band.
One rim, from the key's side. A second rim from a practical is a
lighting decision, recorded as such — not a material default.

## 4. Inverted-hull outline

1. Material slot 2 on the object: outline material —
   Principled (or Emission) with colour = near-black or the base hue
   at value × 0.18; `material.use_backface_culling = True`
   (`surface_render_method` default). In the UI: Material Properties →
   Settings → Backface Culling.
   **And `material.use_backface_culling_shadow = True` — load-bearing.**
   Eevee's shadow pass ignores backface culling by default, so the
   flipped shell rasterises into the shadow map as a solid blob and
   the object shadows *itself* completely: the ramp input collapses
   to ~0 and the whole asset renders in its deepest band, light
   apparently "off". Proven at intake by bisection (hulls on: Fac ≈
   0.001–0.004 across the figure; hulls off: full range; this flag
   on: full range with hulls). Symptom to recognise: an asset that
   goes uniformly deep-band the moment the hull is added.
2. **Solidify modifier** (`OBJECT_OT_SOLIDIFY` / `modifiers.new(type='SOLIDIFY')`):
   - `thickness` = 0.006 × character height in metres to start
     (0.4–1.0 % band), `offset = -1.0`
   - `use_flip_normals = True`
   - `material_offset = 1` (the outline slot)
   - `use_rim = True` default; set crease values only where the hull
     pinches into concavities.
3. The hull is part of the asset: it exports, it animates, it appears
   in every render route. Freestyle (below) does not.

Freestyle alternative (stills): View Layer → Freestyle ON; Line Set 1:
Silhouette ✓, Contour ✓, External Contour ✓; Line Style thickness
1.0–1.5 px (relative mode). Expect per-frame render cost and no
viewport truth.

## 5. Key light rig

- Sun (`LIGHT` type `SUN`): Strength 2.0–3.0, Angle ≈ 0.01 rad
  (the API property is radians; the UI shows degrees — 0.5–2.0°),
  placed high-side ≈ 45° azimuth from camera-subject axis,
  elevation ≈ 50°. A wide sun angle softens the terminator at the
  source; the hard edge starts here, not in the ramp.
- No fill, no bounce cards. Ambient comes from the World floor only.
- If a form reads flat-dark on the shadow side, the cure is a ramp
  ratio change (§1 band ratios), never a second light.

## 6. Proof sphere check (30 seconds, catches most errors)

Before applying a new material family to a character: one UV sphere
(1 m) with the material, the §5 sun, grey world at 0.1. Read the
render against four checks — (a) exactly the table's band count on the
sphere, (b) terminator is a step, not a gradient (zoom: adjacent-pixel
value jump, no ramp of intermediates), (c) outline ring uniform,
(d) specular band (if any) is one hard shape. The assembled-scene
version of this check is the skill's §9 value-census gate.
