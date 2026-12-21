# Static census route — detail and worked example

The route , from the Leg 1 census (the authoring machine
`records/`,
2026-12-19). Read statically only; nothing is executed. Hashes by
`sha256sum`; assembly name/version by `monodis --assembly`;
decompilation by `ilspycmd`.

## The route

1. **Doorstop artefacts (game root)** — `winhttp.dll`,
   `doorstop_config.ini`, `.doorstop_version`: bytes + sha256 for
   each; the version string out of `.doorstop_version`; an ini
   summary covering `[General] enabled`, `target_assembly`,
   `redirect_output_log`, `ignore_disable_switch`, and the
   `[UnityMono]` block (`dll_search_path_override`, `debug_enabled`,
   `debug_address`, `debug_suspend`). IL2CPP packages add the
   `[Il2Cpp]` section and the `dotnet/` corlib census.
2. **Core assemblies (`BepInEx/core/`)** — per file: bytes, sha256,
   `monodis --assembly` name/version. Include the XML API docs
   shipped beside the assemblies.
3. **Config / cache / plugins / logs**:
   - `config/BepInEx.cfg` (hash + section list) and every per-plugin
     config (`<guid>.cfg`, plugin-owned `.ini` files named as found);
   - `cache/chainloader_typeloader.dat`,
     `cache/harmony_interop_cache.dat`;
   - `patchers/` — enumerate; empty is recorded as empty;
   - `plugins/` — plugin trees by name (payloads belong to their own
     legs; identities corroborated by the log);
   - `LogOutput.log` — summarise the run it records (patcher count,
     plugins loaded by name/version, chainloader completion).
4. **Decompile** with `ilspycmd` into the task seat: the three core
   projects at minimum (`BepInEx.dll`, `BepInEx.Preloader.dll`,
   `BepInEx.Harmony.dll`); record file and line counts so a later
   census can tell whether a decompile was complete.

## Worked example — the surviving 5.x install ()

Artefact: the extracted BepInEx **5.4.23.3 (Mono)** install inside
the corpus game tree at the workstation
`~/data` (game
NTRLegendHiGaer, Unity 2020.3.45 per its own `LogOutput.log`).

Doorstop artefacts:

| File | Bytes | sha256 |
|---|---|---|
| `winhttp.dll` | 26,112 | `93406d0a02e7c164b89828cbfe3b289930a112d2eca50bd4a52e72ece169e6a8` |
| `doorstop_config.ini` | 1,460 | `4d5c6dfa0f771c6a5b1b0c559aca0bd0ece7d08b08fff894708dc3b73ce73cfc` |
| `.doorstop_version` | 5 | `84fa42545c0993edf8a5559d2a0772260f85f4a7ed29ec75e6590be64ed98067` |

`.doorstop_version` content: `4.4.0`. Ini: `enabled = true`,
`target_assembly = BepInEx\core\BepInEx.Preloader.dll`,
`debug_address = 127.0.0.1:10000`, debugger off.

Core assemblies (name/version by `monodis --assembly`): BepInEx
5.4.23.3, BepInEx.Preloader 5.4.23.3, BepInEx.Harmony 2.0.0.0,
0Harmony 2.9.0.0, 0Harmony20 2.0.0.0, HarmonyXInterop 1.0.0.0,
Mono.Cecil ×4 at 0.10.4.0, MonoMod.RuntimeDetour 22.1.29.1,
MonoMod.Utils 22.1.29.1, XUnity.Common 1.0.3.0 — full hashes in
CENSUS.md. Decompile: 82 .cs files, 8,285 lines across the three
core projects.

Config/cache/logs: `BepInEx.cfg` (5,564 B; sections Caching,
Chainloader, Harmony.Logger, Logging, Logging.Console,
Logging.Disk, Preloader, Preloader.Entrypoint); two plugin configs;
both cache files present; `patchers/` empty; `plugins/` carrying
the XUnity AutoTranslator + ResourceRedirector trees; the log
records an actual run — 1 patcher, 2 plugins (XUnity Auto
Translator 5.4.5, XUnity Resource Redirector 2.1.0), chainloader
startup complete.

## What the census feeds

The census output is the input to the mechanism spec (SPEC.md in
the same programme home: §§2, 4–7 Mono; §10 the IL2CPP addendum
from the be.733 package census — 231 entries reconciled whole) and
to `chainloader-core` planning. A census that will feed a spec
claim tags every claim's source (decompiled / config / xml-doc /
log), as SPEC.md does.
