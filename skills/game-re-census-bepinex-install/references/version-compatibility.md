# Version compatibility — the Papakatsu pairing and its controls

Source: the authoring machine
`records/`
§1, citing `records/`
§"Failure diagnosis". Title: Papakatsu Pandemics (RJ01691692),
Unity 6000.3.7f1 Mono.

## The pairing

- **BepInEx 5.4.23.2 / Doorstop 4.3.0 crashes Unity 6000.3 Mono**
  before BepInEx can log. Crash stack runs via the winhttp proxy
  into UnityPlayer.
- **BepInEx 5.4.23.6 / Doorstop 4.6.0 loads cleanly** on the same
  title.

## Why the crash is attributed to the Doorstop/preloader layer

Two controls isolate it:

1. **Vanilla control** — the game without BepInEx runs.
2. **Zero-plugin control** — BepInEx installed with no plugins
   still crashes on the bad pairing.

With the game exonerated by (1) and plugins by (2), the fault sits
in the layer both runs share: Doorstop proxy + preloader. A
version-crash claim without these controls is a guess; run them
before attributing any "BepInEx didn't start" failure.

## Install order

BepInEx first, plugins second, and never wipe `core/` afterwards.
The Papakatsu core swap deleted `XUnity.Common.dll` and broke the
plugin load — the failure presented as a plugin problem and was a
core-inventory problem. After any BepInEx swap, re-run the static
route's core inventory (SKILL.md §1 step 2) and diff it against
the pre-swap census before debugging plugins.

## Version facts, kept separate

- Trial pin : **5.4.23.6** win_x64, sha256
  `6c57a714a892efb4e9e1fef63d608a3391f30ec984031c465404e4ee381a0755`
  (the authoring machine `records/`).
- Surviving corpus install censused: **5.4.23.3 / Doorstop 4.4.0**
  — a census fact about one install, not a pairing verdict.
- IL2CPP line: 6.0.0-be.733 package carries Doorstop **4.3.0**
  (SPEC.md §10) and the trial's be.793 arm ran on a metadata-v27.1
  title. The Mono pairing law above does not transfer to the
  IL2CPP line; that line is per-title spike status.
