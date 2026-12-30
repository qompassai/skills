---
name: game-motion-extract-grammar-atlas
description: >-
  Extract an animation-grammar atlas from screened clips and score a
  recreation against it: Danbooru metadata route (full JSON, surrogate-only,
  paced), byte-exact download verification against post metadata, measure.py
  motion pipeline (frame-diff series, autocorrelation cycle, FFT
  phase-correlation camera class, stated limits as law), three-beat face-state
  reads in F-codes, per-clip atlas artifact, exact counts, and beat_eval.py
  E1-E8 CV battery gating a recreation, with self-test/calibration discipline.
  Lane: NTRanch RE; reference material Tier A ANALYSIS ONLY. Use when
  building/extending a reference atlas, measuring a clip's
  motion/camera/expression grammar, or scoring a recreation beat. Trigger
  keywords: grammar extraction, motion grammar, atlas, beat eval,
  autocorrelation cycle, phase correlation camera, recreation reference. Also:
  long-form limited-animation grammar from hentai corpus (§14: episode-scale
  holds, reaction-cut cycle, internal cutaway insert, state-change face arc).
metadata:
  category: animation-motion
  content_label: nsfw
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
---


<!-- SPLIT AT NEXT MATERIAL EDIT — this SKILL.md exceeds the Agent Skills 500-line recommendation (723 body lines at the 2026-12-12 census). At the next material edit, split the overflow into references/ rather than growing the body (user ruling 2026-12-12, conventions audit §11). -->

# Animation-Grammar Atlas — measurement, grammar, beat eval

Built 2026-11-02 from the D-555 atlas run (`~/workspace/danbooru-recreation-20261102/`: `ATLAS.md`,
`SCREEN.md`, `MANIFEST.md`, `measure.py`, `build/beat_eval.py` + `build/BUILD-REPORT.md`,
`pilot/PILOT-REPORT.md`). The atlas is the measurement contract a recreation is produced against:
grammar transfers, nothing else.

Terminology: when a beat's evidence names model structure, platform
terms follow the project register at
`~/workspace/engine-terminology-20261103/TERMINOLOGY.md` (D-655).

## 0. Lane, tier, and the screening gate

- **Lane: NTRanch RE.** All reference material is **Tier A ANALYSIS ONLY** — measurement and grammar
  extraction only; never training input, never shipped, and no reference frame is copied into any
  deliverable.
- **This skill starts AFTER screening clears a work.** Screening law is NOT here: it lives in
  `game-corpus-build-doujin` §3 — the project blocklist (`check_blocklist` / `BLOCKLIST_TERMS` imported
  verbatim from `~/workspace/legal-nsfw-scraper-20261025/legal_scraper.py`) run over the full tag
  string, plus cast-coding judgment, fail-closed. An EXCLUDED work is never downloaded and
  contributes no beat, grammar, or casting. If a work has not cleared, stop and screen it there
  first.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-motion-extract-grammar-atlas/SKILL.md (~10250 est. tokens)
- references/CHECKLIST-MULTI-CHARACTER-ANIMACT.md — 18648 bytes
- references/CHECKLIST-TWO-BODY-CONTACT.md — 12077 bytes
