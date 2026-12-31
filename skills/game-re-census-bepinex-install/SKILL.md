---
name: game-re-census-bepinex-install
description: >-
  Census a surviving BepInEx install or package on its own — the static
  route (sha256 inventory, monodis --assembly versions, Doorstop
  artefacts, config/cache/plugins/logs census, ilspycmd decompile of
  core and plugins), the version-compatibility law for pairing a
  BepInEx/Doorstop build with a Unity version, and the EstateCensusDump
  method for a live census of an install in the isolated trial seat
  (read-only by construction, proven by a planted control before its
  output is believed). Use when a title or package carries BepInEx, when
  a BepInEx version pairing must be chosen or diagnosed, or when a live
  runtime census of a modded install is commissioned. Trigger keywords:
  bepinex, doorstop, winhttp.dll, doorstop_config.ini, chainloader,
  preloader, monodis, ilspycmd, EstateCensusDump, census dump,
  bepinex version crash, 5.4.23. Not the fathom mod-layer census of a
  game tree (that is the extract/pipeline skills' surface) and not
  chainloader planning (chainloader-core, a separate tool).
compatibility: Requires monodis and ilspycmd on PATH for the static route, and the isolated trial seat on primo for the EstateCensusDump live census; corpus binaries run only in that seat, never on a held original.
---

# BepInEx census — static route, version law, live dump

A BepInEx install is three things at once: a bootstrap mechanism
(Doorstop proxy → preloader → patchers → chainloader → plugins), a
version pairing that either loads or crashes the game before it can
log, and — in the trial seat — a live runtime whose state a static
census cannot see. This skill carries the project's three procedures
for it, each proven once and recorded:

- the **static census route** over a surviving install (Leg 1 census,
  the authoring machine `records/`);
- the **version-compatibility law** (Papakatsu Pandemics, the authoring machine
  `records/` §1);
- the **EstateCensusDump method** for a live install (trial ,
  the authoring machine `records/`).

Everything is read statically or in the isolated seat. Corpus binaries
run only in the isolated seat, never on a held original — census work
is done on a copy, and the original's tree is hash-verified untouched
afterwards.

## 1. The static census route

Run against the install tree as found (a game root carrying BepInEx,
or a standalone package). Full detail and the worked example are in
`references/static-census-route.md`; the route is:

1. **Doorstop artefacts at the game root**: `winhttp.dll` (the proxy
   DLL), `doorstop_config.ini`, `.doorstop_version`. Hash all three
   with `sha256sum`; read the version out of `.doorstop_version`;
   summarise the ini — `[General] enabled`, `target_assembly` (the
   preloader entrypoint contract: `static void
   Doorstop.Entrypoint.Start()`), and the `[UnityMono]` block. For an
   IL2CPP package also record the `[Il2Cpp]` section
   (`coreclr_path`, `corlib_dir`) and the bundled `dotnet/` corlib set.
2. **Core inventory**: every file under `BepInEx/core/` — bytes,
   sha256, and for each managed assembly its name and version from
   `monodis --assembly`. The BepInEx version  comes from
   `BepInEx.dll` itself, never from a folder name or a README. XML API
   docs beside the assemblies are inventoried too (they are part of
   the shipped surface).
3. **Config / cache / plugins / logs census**: `BepInEx/config/`
   (the core `BepInEx.cfg` plus per-plugin `<guid>.cfg` files),
   `BepInEx/cache/` (the chainloader typeloader cache and the Harmony
   interop cache), `BepInEx/patchers/` (empty is a finding, record
   it), `BepInEx/plugins/` (plugin trees by name), and
   `BepInEx/LogOutput.log` — a surviving log is runtime evidence of
   an actual run: preloader start, patcher count, plugins loaded,
   chainloader completion. Quote it as evidence, dated to that run,
   not as current state.
4. **Decompile**: `ilspycmd` over the core assemblies
   (`BepInEx.dll`, `BepInEx.Preloader.dll`, `BepInEx.Harmony.dll`)
   and any plugin assemblies whose mechanism matters, into the task
   seat. The decompile is what the census output feeds: the
   mechanism spec (SPEC.md §§2, 4–7 for Mono; §10 for the IL2CPP
   addendum) and chainloader planning. Planning itself is
   `chainloader-core`'s surface — a separate tool, not this skill;
   this skill produces the census that planner consumes.

State what the census does **not** establish: a static census of a
5.x Mono install says nothing about the IL2CPP-6 mechanism (no
Il2CppInterop assembly survives in it), and a package census says
nothing about whether that build loads in a given game — that is §2.

## 2. The version-compatibility law

Versions are load-bearing at the Doorstop patch level. The pairing
 (Papakatsu Pandemics, Unity **6000.3 Mono**):

| BepInEx | Doorstop | Result |
|---|---|---|
| 5.4.23.2 | 4.3.0 | **CRASHES** Unity 6000.3 Mono before BepInEx can log — crash stack via the winhttp proxy into UnityPlayer; vanilla and zero-plugin controls isolate the fault to the Doorstop/preloader layer |
| 5.4.23.6 | 4.6.0 | **Loads clean** |

Rules that follow:

- **Never pair a title with 5.4.23.2 / Doorstop 4.3.0 on a Unity
  6000.3-class Mono build.** The crash happens before any log line,
  so "BepInEx didn't start" on that pairing is the known crash, not
  a plugin fault — diagnose by version first, plugin second.
- A crash claim about a pairing is only believed with the controls:
  vanilla game (no BepInEx) and BepInEx with zero plugins. Both ran
  clean in the Papakatsu diagnosis, which is what isolates the fault
  to the Doorstop/preloader layer rather than the game or a plugin.
- **Install order: BepInEx first, plugins second, and never wipe
  `core/` afterwards.** The Papakatsu swap wiped `core/` and deleted
  `XUnity.Common.dll`, which broke the plugin load — a plugin that
  "stopped working after an upgrade" is checked against the core
  inventory (§1 step 2) before anything else.
- Versions are read from the artefacts (`.doorstop_version`,
  `monodis --assembly` on `BepInEx.dll`), never assumed from the
  download page or the ZIP name. The trial pin  is
  **5.4.23.6** (win_x64, sha256 in the trial record); the surviving
  corpus install censused by the static route is 5.4.23.3 / Doorstop
  4.4.0 — a census fact, not a recommendation.

## 3. The live census — EstateCensusDump method

When a title's runtime state must be censused (what the static route
cannot see: live blendshape weights, runtime-created objects, the
loaded scene only), the route is the trial seat with the project
census plugin. Full method in `references/project-census-dump.md`;
the non-negotiables:

- **Work on a copy in the isolated seat.** The held original is never
  modified; integrity is proven by before/after sha256 manifests of
  the copy and a post-run hash of the original against the copy's
  before-manifest.
- **Read-only by construction, in three layers**: (1) the plugin
  source calls only getter APIs — its sole writes are to its own
  output directory; (2) a source audit greps for a fixed
  mutation-token list and must come back **0 hits**; (3) the
  after-run hash manifest of the copy shows **0 shipped files changed
  or removed** (added files are the BepInEx install and outputs,
  enumerated). All three layers are run; one alone is not the proof.
- **A planted control before any output is believed.** The separate
  PlantControl plugin (the seat's one deliberate mutator, never
  shipped in a census run's plugin set) sets a statically-pinned
  value to a distinctive one — : blendshape index 0 pinned
  at 100.0 set to **37.5**, found live **44/44**, 0 in the baseline
  run — and renames one object; the diff-of-diffs between plant and
  baseline runs must be exactly the planted set. A dump that has not
  passed its planted control is not evidence.
- **Differential against the static census.** The live dump is
  diffed mechanically against the project static census of the same
  copy, and every disagreement is enumerated into a named class
  (: runtime-generated meshes with no serialized
  counterpart; runtime zeroing of blendshape weights on inactive
  variants; groups in files the run never loaded). No unexplained
  residue is left standing.
- **Scope honesty**: outputs are evidence-class only, never gate
  input; per-title dumps stay on their title's side (SFW/NSFW). The
  IL2CPP arm is proven on metadata v27.1 only — newer metadata
  (v29/v31 class) is NOT RUN, and the be-line stays per-title spike
  status, never assumed infrastructure.

## 4. Boundary — what this skill is not

- **Fathom's mod-layer census**: the fathom extract/pipeline skills
  (`ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games`,
  `ai-mcp-mcp-skill-over-mcp-async-run-fathom-game-pipeline`) census
  a mod layer *inside a game tree* as part of a title's whole-tree
  extraction. This skill is the standalone procedure for an install
  or package *on its own* — a surviving install in a corpus tree, a
  downloaded BepInEx package, a trial-seat install. If the work is a
  title extraction, route there; if the artefact is the BepInEx
  install itself, route here.
- **Chainloader planning**: `chainloader-core` (the clean-room
  planner mirroring SPEC.md §4 semantics, incl. the IL2CPP package
  census) consumes this skill's census output. Planning a plugin
  load order is that tool's act; censusing the install is this
  skill's.
- **The runtime half** (Doorstop native proxy, preloader hosting,
  Il2CppInterop generation, class injection, detouring) is
  specified in SPEC.md §§2, 10.2–10.6 and is design-only in the
  project — accepted as record (), built only when a title
  commissions it. This skill does not claim it.

## Records 

- Static census: the authoring machine
  `records/`
  (surviving 5.4.23.3 Mono install, Domestic_Rhapsody tree);
  mechanism spec in the same home, `SPEC.md`.
- Version lesson: the authoring machine
  `records/`
  §1, from `records/`.
- Live method: the authoring machine `records/`
  (seat the workstation `~/app`).
- Gap : , the authoring machine
  `records/`.

## 

Content label: SFW. This skill carries engine-agnostic census and
version-compatibility procedure for a third-party mod loader — no
title content, no corpus material, and no per-title dump crosses
into it; per-title artefacts stay in their own title homes on their
own side.

## Guardrails

- Preconditions: the install or package is censused as found, on a copy; versions are read from the artefacts (.doorstop_version, monodis --assembly on BepInEx.dll), never from a folder name, README, or download page.
- Forbidden: running corpus binaries outside the isolated trial seat; modifying a held original; believing a live dump that has not passed its planted control; pairing 5.4.23.2 / Doorstop 4.3.0 with a Unity 6000.3-class Mono build.
- Stop conditions: the three read-only layers of the live census disagree, the planted control's diff-of-diffs is not exactly the planted set, or a version pairing lacks its vanilla and zero-plugin controls — the census is reported with the gap named, not smoothed over.
- user-escalation: building the design-only runtime half (Doorstop proxy, preloader hosting, Il2CppInterop) is commissioned per title, never assumed by this skill.

## Outputs

- The static census record: Doorstop artefact hashes and versions, the core/config/cache/plugins/logs inventory, and decompile output in the pass seat, feeding the mechanism spec and chainloader planning.
- The version-pairing verdict with its controls (vanilla, zero-plugin) stated beside the claim.
- The live EstateCensusDump output, evidence-class only, diffed against the static census with every disagreement enumerated into a named class.
- Verification: before/after sha256 manifests prove the original untouched; the planted control (of record: 37.5 found 44/44) proves the dump before any output is believed. Failure output: the named gap or disagreement class, recorded in the census record — never a silent pass.
