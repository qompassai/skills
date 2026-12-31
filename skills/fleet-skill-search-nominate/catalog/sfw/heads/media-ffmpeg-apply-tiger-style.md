---
name: media-ffmpeg-apply-tiger-style
description: >
  Drive ffmpeg/ffprobe media pipelines in the user's Tiger Style: safety-first
  standard where every conversion is a deterministic converter with declared
  contracts, ffprobe evidence before and after, explicit quality settings, and
  hashes recorded. Use when writing, regenerating, refactoring, or reviewing
  ffmpeg/ffprobe commands - especially study extractions (frame grids, contact
  sheets), GIF assembly from sprite strips, img2video finishing, and README
  media. Toolchain pairing: ffmpeg + ffprobe, wrapper scripts follow
  tiger-style-bash; no LSP, formatter, or DAP exists for ffmpeg command lines
  themselves. Covers converter contracts, determinism and its encoder limits,
  colour/range discipline, measurement honesty (scene/blackdetect thresholds
  stated with every claim), the audio silence rule, and half-adversarial
  testing. Trigger keywords: ffmpeg, ffprobe, transcode, frame extraction,
  contact sheet, palettegen, paletteuse, GIF assembly, loudnorm, blackdetect,
  stream copy, CRF, pix_fmt, converter contract.
license: Apache-2.0
compatibility: >
  Requires ffmpeg and ffprobe on PATH (verified 2026-12-22: hatch 9.1, primo n9.1, re-pinned
  from 8.1.2 after the section-18 golden suites passed in full; builds differ, so commands are
  probed on the machine that runs them). Wrapper scripts require Bash 4.4+ per tiger-style-bash.
  Built for the project's study, animation, and publishing pipelines; usable by any coding agent.
  Sections 22-26 and references/scripts/ adapt kajisho5/ffmpeg-skill (MIT;
  references/UPSTREAM.md).
metadata:
    language: ffmpeg-cli
    lsp: none (no LSP exists for ffmpeg command lines; wrapper scripts use bash-language-server via tiger-style-bash)
    formatter: none (argv discipline instead; wrapper scripts use shfmt via tiger-style-bash)
    dap: none catalogued
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style FFmpeg

> **Prerequisite:** `dev-bash-tiger-style-apply-tiger-style` (sibling skill) — apply it
> first to every shell script that carries ffmpeg invocations. ffmpeg
> work in this project is shell-driven pipeline discipline; the argv
> arrays, strict mode, traps, and bounds come from that guide.

## Purpose

Make the project's constant ffmpeg use a named, deterministic converter
library instead of a pile of one-off commands. The project runs ffmpeg
for study extractions (frame grids, contact sheets, audio pulls), GIF
assembly from sprite strips, img2video finishing, loop measurement
(frame-diff data), and README media. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_FFMPEG.md](references/TIGER_STYLE_FFMPEG.md);
this file is the operational core. When the two disagree, the full
guide wins.

Version basis (verified by run, 2026-12-22): **hatch** ffmpeg/ffprobe
**9.1** — re-pinned from 8.1.2 (pin of 2026-11-26) after the §18
golden suites passed 26/0 on this build (record: hatch
`~/workspace/ffmpeg-repin-20261222/RECORD.md`); **primo**
ffmpeg/ffprobe **n9.1**. Same major line, different builds — a
command verified on one is a hypothesis on the other until probed
there.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-ffmpeg-apply-tiger-style/SKILL.md (~2969 est. tokens)
