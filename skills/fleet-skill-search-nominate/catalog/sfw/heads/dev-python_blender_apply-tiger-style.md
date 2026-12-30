---
name: dev-python-blender-apply-tiger-style
description: "Drive Blender from the CLI and bpy in the user's Tiger Style: headless census, conversion, renders and rigging gates with explicit contracts, the two-build rule (Arch build segfaults on IK/Rigify; official build pinned for rigging), autoexec discipline (-Y always, -y never), named deterministic converters, static-only RE rules, and the FACIAL-RIGGING cross-reference for facial work. Use when working with .blend or GLB files, Blender scripts, rigs, shape keys, studied-game 3D assets, the custom.blender connector, or the diver games/blender module. See references/TIGER_STYLE_BLENDER.md for the full guide and references/blender-cli.md and references/bpy-scripting-api.md for the flag and API tables."
metadata:
  evidence:
    strength: independent
    supporting-families: 5
    maturity: corroborated
  content_label: sfw
license: Apache-2.0
compatibility: >
  Requires a pinned-by-path Blender build (official 5.3.0 pin for rigging-class work; see Binary choice for the current census) driven headless from the CLI and bpy scripts; usable by any coding agent that can invoke the binary under the canonical argv in this skill.
allowed-tools: Read Edit Bash
---


# Tiger Style Blender

> **Prerequisite:** `dev-python-tiger-style-apply-tiger-style` (sibling skill at
> `../dev-python-tiger-style-apply-tiger-style/SKILL.md`) — apply it first to every Python
> script this skill produces or reviews, including generated bpy
> scripts.
>
> **Terminology:** platform terms follow the project register at
> `~/workspace/engine-terminology-20261103/TERMINOLOGY.md` (D-655) —
> Blender's words in Blender text, crosswalks resolved there.

## Purpose

Automate Blender the way the project works: no window, a script, a
record. Use the connector for census and single frames, and bpy
scripts under the canonical argv for everything else. Safety order,
always: **Safety > Performance > Developer Experience.**

Version basis: **Blender 5.3.0** — the project full build at
`/opt/Blender` (source @ v5.3.0, commit `02f0899d78e3`), pinned
by absolute path. The qualified build, its build hash, and the
IK rule live in one place: `references/TOOLCHAIN-DESCRIPTOR.md`
(blender-toolchain/1, qualified 2026-12-16 under AN1); this
paragraph is the summary and the descriptor governs. History of
the pin: the official build of the same commit was adopted
2026-11-11 (D-1315) after the Vivienne textured-GLB gate passed
every item against 5.2.3 (census, shape keys incl. blink,
texture binding, pose drives, EEVEE render equivalence — gate
report: `~/workspace/blender53-gate-20261111/GATE-REPORT.md`).
The staged official tree was verified gone from primo on
2026-12-10, and the project full build — first built and
load-tested IK-clean on both Yanagi files under the 2026-11-26
full-build record (see Binary choice) — became the pin. It moved to
`/opt/Blender` on 2026-12-15 (user ruling) and its former
home-directory tree was removed. There is currently **no**
`blender` on PATH in a non-interactive primo shell and no
system-package Blender (`pacman -Q blender` returns nothing),
so the Arch build is **not** a currently installed rollback,
and no 5.2.3 rollback tree remains staged (the 2026-12-01
census's open **U** on that point is resolved: removed).
5.3.0's embedded Python version was not recorded by the
adoption gate — **U**. Every claim carries an evidence mark. **R** means
verified by run on primo (2026-11-02 leg; the adoption gate's runs
are **R** dated 2026-11-11 where cited). **S** means static read of an
installed file (2026-11-02). **H** means the binary's `--help` text
captured 2026-11-02. **A** means an Azoth draft claim, attributed and
not re-verified. **U** means UNVERIFIED. The full reasoning is in
[references/TIGER_STYLE_BLENDER.md](references/TIGER_STYLE_BLENDER.md);
the verified tables are in `references/blender-cli.md` and
`references/bpy-scripting-api.md`. This file is the operational core.
When it and the full guide disagree, the full guide wins. Project
stills practice (the NS02 template, the pass contract, the
NS40-ResolveFirst variant, the framing gate) lives in
`references/STILLS-LANE.md`. The render-lane verdict checklist
(NS35 series, D-1071) lives in
`references/CHECKLIST-RENDER-LANE.md`.

Official sources (alphabetical):

- Blender download + checksums: <https://www.blender.org/download/>
- Blender manual (5.3): <https://docs.blender.org/manual/en/5.3/>
- Command-line arguments: <https://docs.blender.org/manual/en/5.3/advanced/command_line/arguments.html>
- Python API (5.3): <https://docs.blender.org/api/5.3/>
- Rigify (manual add-ons chapter): <https://docs.blender.org/manual/en/5.3/addons/rigify/index.html>

(Doc links are **D**-class orientation only; every load-bearing claim
in this package rests on **R**/**S**/**H** evidence from the installed
tool, because Azoth's staged doc bundle no longer exists on primo.)


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-python-blender-apply-tiger-style/SKILL.md (~3522 est. tokens)
- references/CHECKLIST-RENDER-LANE.md — 9571 bytes
- references/FACIAL-CENSUS-SCRIPTS.md — 8061 bytes
- references/FACIAL-ENGINE-DETAIL.md — 14550 bytes
- references/FACIAL-RIGGING.md — 20103 bytes
- references/FACIAL-TOROGAO-DETAIL.md — 4980 bytes
- references/STILLS-LANE.md — 8363 bytes
- references/TIGER_STYLE_BLENDER.md — 34602 bytes
- references/TOOLCHAIN-DESCRIPTOR.md — 4085 bytes
- references/blender-cli.md — 12646 bytes
- references/bpy-scripting-api.md — 8787 bytes
- skill.yaml — 927 bytes
