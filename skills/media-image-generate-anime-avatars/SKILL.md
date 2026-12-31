---
name: media-image-generate-anime-avatars
description: >-
  Generate anime-style avatars and character portraits on project-local
  generation only: photo-to-anime restyle, original anime avatars, style
  families (manga ink, cyberpunk neon, chibi/SD, soft watercolour storybook),
  profile-picture crops, full-body avatar designs, and multi-angle character
  sheets for identity reference. Origination is wai (txt2img only); face/eyes
  unification is iris; photo restyle runs through the primo-local Qwen edit
  route. No hosted generation API is a route in this skill. Use when an
  anime avatar, portrait, profile picture, or character sheet is wanted and
  no full character-art production (keeper governance, expression sets) is
  in scope — that is game-character-produce-character-art. Trigger keywords:
  anime avatar, photo to anime, anime portrait, profile picture, character
  sheet, chibi avatar, anime pfp.
metadata:
  category: image-generation
compatibility: Requires the project local generation stack — wai txt2img for origination, iris for face and eye unification, the primo-local Qwen edit route for photo restyle, and local raster tools (Pillow or ImageMagick) for sheet assembly and crops; no hosted image API is a route.
---

# Anime avatars — project-local generation, identity locked

An avatar is an identity artefact: one face, held stable, in a named style
family. This skill produces avatars and small character sheets through the
project's local generation routes and gates them on identity stability. The
capability definition (photo-to-anime, style families, profile crops,
full-body designs, multi-angle sheets) comes from the intake noted in §0;
every route and procedure below is project-authored and project-local.

## 0. Lane and provenance

- `content_label = sfw`. SFW tree and repos only (Bloch lane law).
  Adult-character avatar work lives in the NSFW sibling
  `game-nsfw-image-generate-anime-avatars` (NTRanch tree only).
- Adapted from the capability scope of eachlabs/skills
  `anime-avatar-generation` (MIT per the repo's package.json declaration;
  intake 2026-12-23, hatch
  `~/workspace/anime-intake-batch2-20261223/RECORD.md` chapter 1). The
  source skill routed every operation through the vendor's paid hosted
  predictions API. Per the user's rule of 2026-12-23 ("adjust these
  skills to use free /local models/apps in lieu of paid api"), the hosted
  route is **removed, not demoted**: the working routes below are the
  project's local generation stack, and no API key, endpoint, or hosted
  model slug appears in this procedure. The source's procedural substance
  was a feature list; the procedures, parameters, and gates here are
  project-authored.

## 1. Routes of record (the only routes)

| Operation | Route | Notes |
|-----------|-------|-------|
| Original avatar / portrait from text | **wai** txt2img | wai originates all image work; txt2img only |
| Face / eye unification across a set | **iris** | iris only unifies face/eyes; it does not originate |
| Photo → anime restyle | primo-local **Qwen edit** (img2img) | Internal route of record for canvas edits; the photo is the subject's own or a consented reference |
| Sheet assembly / crops | Local raster tools (PIL/ImageMagick) | Deterministic; no generation |

Refused routes: any hosted image API (the source's included), any
face-swap service, any route that uploads a person's photo off-project.

## 2. Identity first (the avatar contract)

1. **Anchor before variants.** Generate or accept ONE anchor portrait
   first. Every later angle, expression, or crop conditions on the anchor.
   No anchor, no batch.
2. **Identity lock at intake.** The anchor is recorded with its prompt,
   seed/parameters, route, and SHA-256 in the character's record. A swap
   of the anchor is a re-approval act, not an edit.
3. **Face/eyes through iris.** When a batch drifts in the face, the cure
   is an iris unification pass over the set, not per-image regeneration
   roulette.
4. **Real-person rule.** Photo-to-anime of a real, identifiable person
   runs only on that person's own photo or with their consent on record,
   and never for deceptive use. Synthetic subjects carry no such gate.

## 3. Style families (genre descriptors, never studio names)

Name the family by its visual grammar, never by a living studio or
artist. The family's tag stack is re-asserted in every prompt in a batch.

| Family | Grammar tags | Typical use |
|--------|--------------|-------------|
| Manga ink | monochrome or duotone, screentone, bold contour, hatch shading | avatars with graphic punch, print |
| Cyberpunk neon | saturated neon accents on dark ground, hard rim light, tech detail | gaming/tech profiles |
| Chibi / SD | 2–3 head proportions, simplified features, oversized eyes | playful avatars, stickers |
| Soft storybook | watercolour edges, low contrast, warm palette, gentle line | friendly/brand avatars |
| Modern TV cel | flat cel colour, one hard shadow tone, clean weighted line | default avatar family; pairs with the cel skills |

## 4. Procedures

### 4.1 Original avatar (text → avatar)

1. Fix the family (§3) and the framing: bust (head + shoulders) is the
   default avatar framing; square 1:1 canvas.
2. Prompt stack: [subject description] + [family grammar tags] +
   [palette, named colours] + [framing]. Negative direction where the
   route supports it: photorealistic, 3d render, soft airbrush (unless
   the family is soft storybook).
3. Generate a small candidate set (4) at the working size; select the
   anchor by face clarity and family fidelity; record it (§2.2).
4. Produce deliverable crops from the anchor: 1:1 profile crop (face
   centred on the eye line, head occupying ~60–70 % of frame height),
   plus the full bust. Crops are raster operations, never regenerations.

### 4.2 Photo → anime

1. Confirm the §2.4 gate (own photo / consent).
2. Restyle through the primo-local Qwen edit route at moderate strength:
   the goal is the family's grammar over the photo's identity geometry —
   pose, face proportions, and distinguishing features survive; rendering
   changes. If identity geometry is lost, lower the strength and retry;
   a restyle that changes who the person is has failed, not succeeded.
3. Run the result through iris if the face/eyes need unification with an
   existing set.
4. Record source photo hash, route, strength, and output hash.

### 4.3 Character sheet (multi-angle reference)

For an avatar that will recur (episodes, scenes, games):

1. From the anchor, generate the sheet views: front, three-quarter,
   profile, back (costume), plus one expressive face. Each view
   conditions on the anchor; palette is stated in named/hex colours in
   every prompt.
2. Assemble the sheet on a neutral ground with the palette swatches and
   the anchor's record line.
3. Gate the sheet with §5 before it is used as a reference anywhere.
   A sheet that fails is regenerated view-by-view, never patched over.

## 5. Gates

- **Identity gate:** anchor and every sheet view read as the same
  character (face geometry, hair silhouette + colour, signature costume
  elements). Any view failing = regenerate that view.
- **Family gate:** the output carries the family's grammar (e.g. a
  manga-ink avatar with soft airbrush shading fails; a cel avatar with
  gradient-washed faces fails).
- **Provenance gate:** every delivered image has its route + hash record
  (§2.2). An image without a record is a candidate, not a deliverable.

## 6. Refusals — named failure modes

- **Hosted-API route** — any step that sends generation to a paid hosted
  API. Refused; §1 routes are the whole map.
- **Named living studio/artist as the style target** — refused as a
  prompt direction; use the §3 family grammar that reaches the same feel.
- **Unanchored batch generation** — variants before an anchor exists.
- **Regeneration roulette for face drift** — the cure is iris (§2.3).
- **Photo restyle without the §2.4 gate.**

## Outputs

- Artefacts: the anchor portrait with its identity record (prompt, parameters, route, SHA-256), the deliverable crops made from the anchor (1:1 profile crop with the face centred on the eye line, plus the full bust), and — for a recurring avatar — the gated character sheet (front, three-quarter, profile, back, one expressive face) assembled on a neutral ground with palette swatches and the anchor's record line.
- Homes: the task's own project home; every delivered image carries its route and hash record with it — an image without a record is a candidate, not a deliverable.
- Formats: square 1:1 canvas by default, bust framing unless another framing is named; crops are raster operations on the anchor, never regenerations; palette stated in named or hex colours in every prompt.
- Verification: the §5 gates — identity (every view reads as the same character), family (the output carries the family's grammar), provenance (route plus hash recorded) — applied before a sheet is used as a reference anywhere.
- Failure output: the named gate failure or refusal (hosted route, named living studio, unanchored batch, restyle without the §2.4 gate) — never a drifted face cured by regeneration roulette where iris is the named cure.
