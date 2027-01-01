---
name: game-title-develop-desperado
description: >-
  Work on Desperado, the Godot 4.7 space-western arena-duel jam
  title for GitHub Game Off 2026: its headless gates
  (tests/selftest.gd full-loop playthrough, tools/smoke.gd
  scroller-slice smoke), the tools/*.py generation and gate
  toolchain (gen_art, gen_music, gen_sfx, grade_plates,
  flash_gate, build_records), the single Linux export preset,
  La Forma / Shift design law, and jam submission and
  AI-disclosure discipline. Use when building, testing,
  generating assets for, exporting, or submitting Desperado.
  Trigger keywords: desperado, La Forma, selftest.gd, smoke.gd,
  Game Off 2026, San Aurelia, grade_plates, flash_gate.
compatibility: Requires the NTRanch/desperado repo on Godot 4.7 (GDScript, GL Compatibility) with its headless gates, the tools/*.py generation toolchain, and ComfyUI on :8191 for the gen_art/gen_music routes; the single Linux export preset is the only export route.
metadata:
  domain: game-development
---

# Desperado — Godot jam title

Repo `~/app`. A space-western arena-duel game for
**GitHub Game Off 2026** (theme **SHIFT**, ruled as the design
itself, ): one town block (San Aurelia) visited at dusk /
midnight / dawn, four duels, four endings, NG+ "High Noon",
25–35 min jam cut. **Godot 4.7**, GDScript, GL Compatibility,
main scene `res://scenes/scroller/level.tscn`. Design :
`DESIGN.md` owns fiction/mechanic; `records/`
owns deltas. Version: **0.2.0** — `config/version` in `project.godot`,
stamped 2026-12-02 (development register); the git tag
`v0.1.0-dusk-slice` is the earlier jam-cut stamp.

## La Forma (the mechanic is the theme)

A last-instant dodge/parry earns a **Beat**; Beats are spent to
**Shift** — morph the gun Desperado mid-combo between
**Vengeance** (dual pistols → Gatling pressure), **Truth** (rifle:
exposes weak points and hidden caches), **Freedom** (burst
movement, route-opening). The town Shifts too: each duel's
climax triggers the next pass state on one geometry skeleton.
Six hidden Deseo caches; a no-kill boss route exists. Code style
for the GDScript itself: `dev-gdscript-tiger-style-apply-tiger-style` /
`dev-gdscript-godot-apply-tiger-style`.

## Headless gates — run these, cite their output

Both gates drive the **real game** (the only concession is
`Player.test_damage_mult` in selftest, scaling damage numbers so
duels resolve in bounded time); both print PASS/FAIL per check
and quit 0/1.

```sh
# Full-loop playthrough: title -> dialogue -> exploration ->
# testimony -> duels 1..3 -> flashbacks -> boss phases ->
# stance choice -> ending; asserts NG+ save exists
godot --headless --audio-driver Dummy res://tests/selftest.tscn

# Scroller-slice smoke: run, Vengeance fire, roll-through Beat,
# Shift in chain window, Truth shot, Freedom shot (5 pellets),
# boss duel through the real damage path, gates open, clear screen
godot --headless --path . --script res://tools/smoke.gd
```

A change is not gated until the relevant gate's own output says
so — `SELFTEST RESULT: N checks, 0 failures` / the SMOKE PASS
lines are the evidence, never a summary claim.

## tools/*.py — generation + gate toolchain

All generation is files-only (AUDIO SILENCE RULE: music/SFX are
written, never played). Every generated asset is born
`candidate`; keeper status is the user's eye/ear only.

| Tool | What it does |
| --- | --- |
| `gen_art.py` | Still art via the project ComfyUI (:8191), Illustrious-XL-v1.1, euler_ancestral/normal, 30 steps, CFG 6.0; prints one JSON provenance line per asset; prompts obey the art-bible wording laws (name structures concretely, no text anywhere) |
| `gen_music.py` | Tracks via ACE-Step 1.5 turbo on ComfyUI :8191; prints one JSON provenance line per track |
| `gen_sfx.py` | Procedural SFX (numpy synthesis, no samples), 22050 Hz mono 16-bit WAV, one seeded RNG — deterministic |
| `grade_plates.py` | Dawn/midnight are palette-and-light **re-grades of ONE plate**, never new paintings; pure PIL maths, byte-identical for same input + constants |
| `flash_gate.py` | Effect-record flash gate (lumen-fx/1 discipline): samples luminance at 120 Hz at worst-case repeat; a flash is ±0.10 rise/fall; cap **≤3.0 flashes/s** (OE-1b posture). Exit 1 is a refusal |
| `build_records.py` | Writes `assets/ASSET-RECORDS.json` — the  provenance record (Describe → Propose → Freeze → Emit → Prove): frozen prompts, named model + seed, per-file SHA-256 plus a frozen record hash |

Per-keeper record discipline (from DESIGN.md): record prompt /
model / kept / fixed for every keeper. Style :
`docs/art/STYLE.md`; descriptor packs: `docs/lessons/**`.

## Export and jam discipline

- **One export preset only:** Linux → `../build/desperado.x86_64`
  (`export_presets.cfg`, x86_64, embed_pck=false). Don't add
  presets speculatively; a new platform is a named decision.
- Jam obligations are deliverables, not paperwork: **public
  source** (the repo is the submission's source; licence in
  `LICENSE.md`, all rights reserved) and an **honest AI-use
  disclosure** at submission — AI tools are used in development
  with human direction, and the disclosure says so plainly.
- The iteration record is part of the deliverable: keep gate
  outputs and asset records with the build they describe.
- Submission itself (upload, disclosure filing, deadline acts
  against the Game Off window) is an user act; this skill
  prepares the gated build and the records.

## Engine capture recipes

For Godot headless capture recipes and silent-failure traps (owner
chain, pack validation, `SCRIPT ERROR` gating), use
`game-engine-capture-traps`.

## Guardrails

- Preconditions: DESIGN.md (fiction/mechanic) and DESIGN-ADDENDUM-20261109.md (deltas) are the design of record; a change is gated only when the relevant headless gate's own output says so.
- Forbidden: adding export presets speculatively (one Linux preset only); playing generated audio (AUDIO SILENCE RULE — music/SFX are written, never played); claiming keeper status for any generated asset (every asset is born candidate; keeper is the user's eye/ear only).
- Stop conditions: a selftest or smoke gate that does not print its PASS lines with zero failures, or a flash_gate refusal (exit 1) — stop and record; never summarise a gate as passed.
- user-escalation: jam submission itself — upload, the honest AI-use disclosure filing, and deadline acts against the Game Off window — is an user act; this skill prepares the gated build and records.

## Outputs

- Artefacts: the gated jam build (single Linux preset → ../build/desperado.x86_64), generated candidate assets with one JSON provenance line each, assets/ASSET-RECORDS.json (the D-865 record with per-file SHA-256 and frozen record hash), and the iteration record of gate outputs.
- Homes: the NTRanch/desperado repo; gate outputs and asset records stay with the build they describe.
- Formats: gate evidence as the gates' own printed lines (SELFTEST RESULT / SMOKE PASS); assets born candidate until the user's eye/ear grants keeper status.
- Verification: both headless gates run against the real game and cited by output; flash_gate at ≤3.0 flashes/s (OE-1b posture); dawn/midnight plates byte-identical re-grades of one plate.
- Failure output: the failing gate named with its output — never a summary claim of a pass, and never a submission package without its records.
