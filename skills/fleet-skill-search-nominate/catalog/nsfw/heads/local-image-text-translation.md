---
name: game-lang-translate-image-text
description: >
  Translate text baked into images and game textures: the staged
  pipeline detect → OCR → translate → inpaint → re-typeset →
  reinject-or-override, engine choices with their licences, the
  OCR hallucination gate, the vertical-text reading-order trap,
  re-typesetting rules, and the runtime-overlay residue route for
  text that cannot be baked. Drives ardor's loc_ocr_image and
  loc_image_pipeline_job. Use when a localization census finds
  image-carried text, when translating manga/comic pages or UI
  textures, or when deciding whether a texture gets the baked
  pipeline or an overlay. Trigger keywords: image text translation,
  translate text in images, OCR Japanese texture, manga-ocr,
  inpaint lettering, re-typeset, baked text, runtime overlay,
  LunaTranslator.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 2
    maturity: provisional
  origin_lane: ntranch
  content_label: nsfw
---


# Image-Text Translation — the baked-text pipeline

Text that lives inside pixels, not string tables. This is the
image half of game localization (the string half is
**game-lang-localize-shipped-title**); it also stands alone for manga,
comics, and standalone artwork. Evidence of record:
`~/workspace/research_notes/image-text-translation-research-20261212-0024/report.md`
— engine figures there are project/community claims, not project
measurements; re-verify at install time. Tool surface: ardor
group 21 — `loc_ocr_image` (single image), `loc_image_pipeline_job`
(batch, Tasks-augmented), `loc_artifact_register` (ledger) — per
`~/workspace/localization-tooling-20261211/RECORD.md` §1.2/§1.3.

## 1. Stage map

```
extract → triage → detect → OCR → translate → inpaint → re-typeset → reinject / override → QA
```

1. **Extract.** UnityPy (MIT, scripted) for the inventory +
   manifest; AssetRipper (GPL-3.0, script route only, never
   linked) for visual browsing. Record per texture: bundle →
   name/pathID → size/format (DXT/BC, ASTC, RGBA) → sprite-atlas
   membership. Census first, pipeline second — most textures in a
   real build carry no text at all (proven in the Papakatsu
   census: 1 text-bearing artwork in 2,005 textures).
2. **Triage (manual, unavoidable).** Classify each text-bearing
   texture: (a) flat UI/signage on solid or simple background,
   (b) text over illustration, (c) text *integrated* into the art
   (lettering that is the drawing, SFX), (d) atlases with many
   small labels. Only (a)+(b) automate well; (c) goes to §6.
3. **Detect.** Comic Text Detector (GPL-3.0 — external command
   only, never vendored/linked into ardor) gives boxes, text
   lines, and the per-pixel segmentation mask the inpaint and
   typeset stages consume. PaddleOCR detection is the alternative
   for clean print-like UI.
4. **OCR.** Per crop, §2. Via `loc_ocr_image` for singles (the
   image's sha256 is ledgered; the reading lands UNVERIFIED).
5. **Translate.** In context — whole texture / whole scene batch,
   glossary in hand — via the workspace's configured local engine
   (`loc_translate_job` class). Never line-by-line in isolation
   where avoidable.
6. **Inpaint.** §3. Flat fill before neural, always.
7. **Re-typeset.** §4. Horizontal English, auto-fit to the
   cleaned mask.
8. **Reinject or override.** §5. Override is the default for
   Unity builds; reinjection is the exception with rules.
9. **QA.** Every low-confidence OCR item and every texture with
   text over faces/hands/detailed art gets a human pass, plus a
   sample of the clean ones. The pipeline's per-image status
   stays `needs_review` until that pass clears it.

Batch shape: `loc_image_pipeline_job` runs detect → OCR →
translate → inpaint → re-typeset over a directory as a Tasks job
(handle before work, `loc_job_status` / `loc_job_result`
in-band), stages executed by operator-configured local commands.
The server bundles no engine and no font.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-lang-translate-image-text/SKILL.md (~3595 est. tokens)
