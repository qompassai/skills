---
name: dev-glsl-studies-reference-techniques
description: >
  glsl-studies corpus (gokayfem/glsl-studies, MIT), project shader
  study library: 1,000 animated GLSL ES 3.00 studies (653 numbered, 44
  collections; 347 Shader Skills showcases) as technique references.
  Use when a lumen/torogao shader needs a
  material/surface/volume/optics/fur/fibre/terrain/water/game-VFX
  technique with proven procedural reference; re-authoring a study's
  mechanism for WebGL fallback (GLSL ES 3.00, near-native),
  WebGPU/WGSL, or torogao's Vulkan GLSL 460/SPIR-V surface; or
  authoring new project studies in corpus idiom (single self-contained
  fragment, procedural only, fixed uniform contract, preview-first
  review). Companion: dev-glsl-tiger-style-apply-tiger-style governs shipped shaders
  (contract headers, layout discipline, compile gates decide
  shipping); this skill finds/translates the technique. Trigger
  keywords: glsl-studies, shader study, shader corpus, procedural
  material study, raymarch study, SDF showcase, fur shader reference,
  volume fog study, thin film, terrain shader study.
license: Apache-2.0
compatibility: >
  Study corpus is external and read-only (a local seat clone or the public
  repo); project output requires the toolchain named in
  dev-glsl-tiger-style-apply-tiger-style (glslangValidator, glslc, spirv-val,
  glsl_analyzer). No corpus code is executed by this skill.
metadata:
    language: glsl
    content_label: sfw
    corpus: gokayfem/glsl-studies (MIT)
allowed-tools: Read Edit Bash
---


# GLSL Studies — the project shader study library

## Purpose

`glsl-studies` is a library of small, finished, single-purpose procedural
shaders: one fragment shader per study, no external textures, meshes, or
history buffers, each with a rendered preview. Its value to the project is
not the files — project surfaces mostly do not speak GLSL ES 3.00 — it is
the *mechanisms*, organised by what they depict, and the discipline of the
study form itself: a complete first frame at time zero, a fixed small
uniform contract, light/camera modes for inspection, and a preview that
must read at thumbnail size.

This skill is the index and the translation manual. The workflow is
always the same three moves: **find the study that isolates the
mechanism, read it statically, re-author the mechanism on the target
surface under Tiger Style GLSL.** Verbatim intake into a shipped product
is not a move.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-glsl-studies-reference-techniques/SKILL.md (~2891 est. tokens)
- references/COLLECTIONS.md — 7691 bytes
- references/TECHNIQUES.md — 8360 bytes
- references/TRANSLATION.md — 5649 bytes
