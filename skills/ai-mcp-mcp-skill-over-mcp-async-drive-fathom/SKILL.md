---
name: ai-mcp-mcp-skill-over-mcp-async-drive-fathom
description: >-
  Drive fathom, the project's reverse-engineering MCP server, from
  its /opt install: profile-based tool surfaces (core 17 tools by
  default; apple/art/games/ghidra/js/managed/media/observe/web
  packs; full = 322 tools), the folded-in model-intake gates
  (scan_gguf_artifact, scan_model_artifact), and the handshake
  discipline for its modern-era-only rmcp face. Use when a task
  needs fathom's census, extraction, disassembly, or intake-scan
  tools, or needs to know which profile a surface lives in.
  Trigger keywords: fathom, fathom serve, --profile,
  scan_gguf_artifact, scan_model_artifact, tools/list census.
---

# Fathom — the RE MCP server (installed)

## Install  (/opt) — 2026-12-10

- Binary: `/opt/fathom/bin/fathom` (sha256 `e7a398a0…`),
  version 0.2.0 (server.json pair: Fathom /
  [fold-back note 2026-12-19: this is the 2026-12-10 install
  record, NOT the current pin — the live binary is fathom
  0.9.10, sha256 `71b80772…`, 322 tools full profile, per the
  2026-12-19 FR-01 + FR-05 deployment refresh section below;
  verified firsthand against /opt at that deployment. The
  0.9.9 pin (`cf42b1cb…`) it supersedes is kept as
  `records/`.]
  ai.qompass/fathom), built from main `4d03fbaa`
  (the serve-verdict composition landing, refreshed
  2026-12-10; prior install was main `fe3712b`,
  sha `9207c953…`, the corpus-screen intake fold
  landing of the same day). The MANIFEST §7.2 install
  record (main `d2205af`, 8 core tools, sha `5aa9918a…`)
  is superseded by these landings — do not cite it.
- Companion: `/opt/fathom/tools/fathom-tui` (sha256 `f5c1c2fc…`).
- Config: none shipped. The server reads an operator-local
  fathom.toml; `/opt/fathom/config/` stands empty by design.
- Card: `/opt/fathom/specs/agent-card.json` (sha256
  `c6180e3a…`; regenerated from the installed binary,
  2026-12-10: 272 total tools full profile / 15 default;
  joins the server.json pair; carries the per-profile
  skill census).

## Surface — verified 2026-12-08 from the /opt binary

Default (core) profile: **14 tools** — the eight core
RE tools plus the folded-in intake gates
`scan_gguf_artifact` and `scan_model_artifact` (the
standalone /opt gguf-radar and model-gate installs are
the same gates in CLI form; see models-gguf-radar-scan and
models-gate-run) plus the four corpus-screen intake
tools on the core spine — `intake_declare` and
`intake_verify_declaration` (read-class),
`intake_preflight` and `intake_screen` (execute-class,
default-deny) — landed with the intake fold,
2026-12-10. Full profile: **271 tools** (verified
2026-12-10 from the /opt binary: doctor reports total 271,
available 270, 1 not_implemented; the 262nd and 263rd tools are census_uasset,
landed with the loose-.uasset rung, and census_zen_package,
landed with the Zen/IoStore front-end — READINESS rows 9 and 2;
the 264th–267th are the C-12 MV conversion rung —
convert_mv_desktop, verify_mv_desktop, transcode_mv_audio,
convert_mv_android — execute-class and default-deny;
the 268th–271st are the four intake tools above).
Per-pack totals (core + pack): apple 16, art 19,
games 105, ghidra 138, js 20, managed 15, media 23,
observe 27, web 20 (per-pack totals re-measured
2026-12-10 from the refreshed binary; every pack moved
+4 with the intake fold's core-spine tools, on top of
the earlier games moves across the .uasset, PCK, Zen,
and MV landings).

## Surface — refreshed 2026-12-10 (supersedes the counts above)

The 2026-12-08 section above stands as its dated evidence
record; its counts are superseded by the refreshed /opt
build (main `4d03fbaa`, the serve-verdict composition
landing). Per §8 of
`records/` (fan-out
pass A, 2026-12-10): default profile **15 tools** / 0
not_implemented; full profile **272 total** — 271
available + 1 not_implemented. The +1 on both surfaces is
`scan_serve_verdict`, the serve-verdict surface that
landed with that composition.

## Handshake discipline

Modern era only. Open with initialize at protocolVersion
`2026-07-28` carrying the `_meta` protocol fields; the
server answers with the era-guard error object whose
data names the requested version as supported — the
session then proceeds, and every later request must
also carry `_meta` or it is refused. Re-probe the
installed binary before citing any count; a count from
memory is not evidence.

## Surface — refreshed 2026-12-16 (supersedes the counts above)

Re-probed firsthand from the /opt binary (modern-era
`server/discover` + `tools/list`, protocolVersion
`2026-07-28`): binary sha256 `c9e1bbbd…` (the 2026-12-10
install pin above is superseded), server version 0.2.0,
server.json generated-from sourceCommit `f9c1319`
(2026-12-16). **Full profile: 292 tools.** Explicit
`--profile core`: **17 tools** (the 2026-12-10 core set
plus `build_reconstruction_obligation_ledger`,
`census_combined_app`, `compare_artifacts`,
`delete_reconstruction_proof`, `export_evidence_bundle`,
`intake_cue_translation`, `session_info`, `spec_record`,
`verify_evidence_bundle`, `verify_reconstruction_proof`
— the core spine is no longer only the eight RE tools
plus intake/scan gates). Per-pack totals (core + pack),
re-measured the same day: apple 19, art 22, games 123,
ghidra 141, js 24, managed 18, media 28, observe 30,
web 23. Caveat: a bare `fathom serve` on the workstation currently
answers the full 292, because the operator XDG config
(`~/.config/fathom/fathom.toml`) sets
`tool_profile = "full"` — always name `--profile`
explicitly when a profile's count is the claim.

## Surface — refreshed 2026-12-18 (supersedes the counts above)

Re-probed firsthand from the /opt binary after the CE
programme L1 landing (main `f8daeed`, source stamp
`1837403`): binary sha256 `0e2332d0…`, server version
**0.3.0** (0.2.0 → 0.3.0 for this landing). **Full
profile: 301 tools** (297 + 4). Explicit `--profile core`:
**17 tools** (unchanged). Per-pack totals moved only in
observe: **34** (30 + 4); all other packs as in the
2026-12-16 section. The +4 are the memory-scan family —
`scan_new`, `scan_next`, `scan_results`, `scan_aob`
(provider `process`, observe-class, named in the live
config's allow_tools since 2026-12-18) — over the new
seat-session spine (`fathom_core::seat`; handles issued
by `fathom seat issue`, never a bare PID; design §5 of
the CE adaptation programme). The family's procedure
skill is `ai-mcp-mcp-skill-over-mcp-async-scan-fathom-memory`.

## Surface — refreshed 2026-12-18, L2 (supersedes the counts above)

Re-probed firsthand from the /opt binary after the CE
programme L2 landing (main `9cb3410`, source stamp
`fff403a`): binary sha256 `840d81b9…`, server version
**0.4.0** (0.3.0 → 0.4.0 for this landing). **Full
profile: 305 tools** (301 + 4). Explicit `--profile
core`: **17 tools** (unchanged). Per-pack totals moved
only in observe: **38** (34 + 4); all other packs as in
the 2026-12-16 section. The +4 are the pointer family —
`pointermap_snapshot`, `pointer_scan`, `pointer_rescan`,
`session_table` (provider `process`, observe-class,
named in the live config's allow_tools since 2026-12-18)
— over the same seat-session spine, plus the
`fathom-session-table/1` artefact format in
`fathom_core::session_table`. The family's procedure
skill is `ai-mcp-mcp-skill-over-mcp-async-trace-fathom-pointer-chains`.

## Surface — refreshed 2026-12-18, L4 (supersedes the counts above)

Re-probed firsthand from the /opt binary after the CE
programme L4 landing (main `b637780`, source stamp
`140ea34`): binary sha256 `0f9b3839…`, server version
**0.5.0** (0.4.0 → 0.5.0 for this landing). **Full
profile: 308 tools** (305 + 3). Explicit `--profile
core`: **17 tools** (unchanged). Per-pack totals moved
only in observe: **41** (38 + 3); all other packs as in
the 2026-12-16 section. The +3 are the watchpoint
family — `watch_set`, `watch_hits`, `watch_clear`
(provider `process`, observe-class, named in the live
config's allow_tools since 2026-12-18) — over the same
seat-session spine: hardware watchpoints (DR0–DR3)
programmed by a ptrace helper agent,
`/opt/fathom/bin/fathom_watch_agent` (sha256
`0e5a6d0f…`; the workspace forbids unsafe in library
code, so the ptrace surface lives in that bin), with
hits persisted as `fathom-watch-census/1` artefacts —
the shape the session table's `watchpoints` section
carries (`WATCH_CENSUS_FORMAT_TAG` in
`fathom_core::session_table`). The family's procedure
notes live in `ai-mcp-mcp-skill-over-mcp-async-run-fathom-dynamic-census` (the live-route
section).

## Surface — refreshed 2026-12-18, L3 (supersedes the counts above)

Re-probed firsthand from the /opt binary after the CE
programme L3 landing (main `f0ae83a`, source stamp
`e6aed5f`): binary sha256 `141d94e0…`, server version
**0.6.0** (0.5.0 → 0.6.0 for this landing). **Full
profile: 310 tools** (308 + 2). Explicit `--profile
core`: **17 tools** (unchanged). Per-pack totals moved
only in observe: **43** (41 + 2); all other packs as in
the 2026-12-16 section. The +2 are the dissect family —
`dissect_structure`, `dissect_compare` (provider
`process`, observe-class, named in the live config's
allow_tools since 2026-12-18) — over the same
seat-session spine: layout recovery from instance
buffers (type probing + cross-instance comparison,
caller hints outranking the heuristics), with recovered
structures carried as the typed `structures` section of
`fathom-session-table/1` (`DissectedStructure` /
`DissectedField` / `FieldType` in
`fathom_core::session_table`; content-derived ids
`struct-<16hex>`; an unnamed structure takes its
content id as its name). The family's procedure skill
is `ai-mcp-mcp-skill-over-mcp-async-dissect-fathom-structures`.

## Surface — refreshed 2026-12-18, L5 (supersedes the counts above)

Re-probed firsthand from the /opt binary after the CE
programme L5 landing (main `c159071`, source stamp
`81aa103`): binary sha256 `a63d4302…`, server version
**0.7.0** (0.6.0 → 0.7.0 for this landing). **Full
profile: 314 tools** (310 + 4). Explicit `--profile
core`: **17 tools** (unchanged). Per-pack totals moved
only in observe: **47** (43 + 4); all other packs as in
the L3 section. The +4 are the mono runtime family —
`mono_attach`, `mono_enum`, `mono_instances`,
`mono_resolve` (provider `process`, observe-class,
named in the live config's allow_tools since
2026-12-18) — over the same seat-session spine,
speaking the `fathom-mono-collector/1` protocol to the
seat-only collector (crate `fathom-mono-collector`,
installed at `/opt/fathom/lib/libfathom_mono_collector.so`,
sha256 `08f8c6ce…`) that the seat harness preloads into
the target: runtime census for Mono and IL2CPP targets
(content-derived census ids `mono-<16hex>`), live
instance search with its mechanism and bound named
(IL2CPP liveness-from-statics; Mono static-root walk
rooted in the class's own image), and member resolution
(method → native address, instance field → byte offset,
static field → value). The family's procedure skill is
`ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-mono-runtime`. The Unity-player gate variant
stands ready and waits on a licensed Editor build (the
user's account act); the IL2CPP backend is gated
meanwhile against a mock host exporting the real
`il2cpp_*` surface.

## Surface — refreshed 2026-12-18, L6 (supersedes the counts above)

Re-probed firsthand from the /opt binary after the CE
programme L6 landing (main `68c0752`, source stamp
`eb62da8`): binary sha256 `385c67d1…`, server version
**0.8.0** (0.7.0 → 0.8.0 for this landing). **Full
profile: 316 tools** (314 + 2). Explicit `--profile
core`: **17 tools** (unchanged). Per-pack totals moved
only in observe: **49** (47 + 2); all other packs as in
the L5 section. The +2 are the patch-script family —
`patch_check` (observe class) and `patch_apply`
(execute class; provider `process`, named in the live
config's allow_tools since 2026-12-18, 51 entries) —
the programme's only target-writing surface. A patch
script (`fathom-patch-script/1`) is inspectable data:
named byte patches bound to sites resolved by AOB
pattern (exactly-one-hit), module offset, or an L2
pointer chain, each with asserted original bytes and
an equal-length write. `patch_check` resolves and
verifies dry, writing nothing. `patch_apply` enable
is all-or-nothing (resolve + assert all, write all,
verify all, rollback from captured originals on any
failure) and appends a `fathom-patch-record/1` to the
named session table, carrying the seat session's
purpose as its authorisation; disable is record-exact
— it restores the open enable record's captured
originals only while the live bytes still equal the
recorded written bytes, and refuses by name
(RevisionConflict) when anything changed underneath.
The family's procedure skill is `ai-mcp-mcp-skill-over-mcp-async-apply-fathom-patchscripts`.
With L6 the CE programme's build tasks (L1–L6) are
complete; L7/L8 remain deferred on the user's word.

## Sprite-class surface — landed 2026-12-18, fathom 0.9.0 (recorded 2026-12-19)

Fathom 0.9.0 added the Sprite-class surface
(`parse_sprite`) — before it, fathom recovered **zero**
sprites and the class was oracle-only. Unity 6000
serializes one extra field, `m_ScriptableObjects` (a
counted PPtr array after `m_Bones`); `parse_sprite`
races the classic layout against the 6000-era tail
variant, and a variant wins only by closing the
payload exactly. Proof  (Maji_Iki, Unity
6000.2.8f1): **5,201/5,201 sprites**, field agreement
**434/434**, total extraction **6,649 → 11,850**. The
procedure lives in `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games`.

## Surface — refreshed 2026-12-18, Zen-schema recovery (supersedes the counts above)

Re-probed firsthand from the /opt binary after the
Zen-schema recovery landing (main `2a0b116`, source
stamp `d110fc8`): binary sha256 `5500b977…`, server
version **0.9.2** (0.9.1 → 0.9.2 for this landing).
**Full profile: 317 tools** (316 + 1). Explicit
`--profile core`: **17 tools** (unchanged). Per-pack
totals moved only in games: **128** (core + pack,
re-measured from the binary at this landing); all
other packs as in the L6 section. The +1 is
`recover_zen_schema` (fathom-native, provider
`unreal_pe_schema`, observe class): it recovers a
UE5 Zen/IoStore title's .usmap property schema from
the shipping executable's static registration data
alone — class/enum records, struct descriptors, and
the lazy-getter statics table whose +0x08 slot
carries the super struct's getter; the registration
helper is discovered mechanically and supers that
are statically unnameable fail closed (owner
excluded and named, never guessed). It emits .usmap
v4 (the writer is `serialize_usmap` in usmap.rs; v0
cannot carry explicit enum values).
`extract_unreal_cooked_values` gained an optional
`schema` argument on the same landing: per-export
CDO payloads decode through the schema, failures
are named `decode_refusal` values, and the
schema-less path is byte-identical (ikisaw baseline
digest `26589505…` reproduces; with the recovered
schema, 48,946 of 71,054 exports decode — the
refusal mass is the MovieScene family, whose
channel structs serialize natively).

## Surface — refreshed 2026-12-19, Zen walker native-struct cure (supersedes the counts above)

Re-probed firsthand from the /opt binary after the
native-struct landing (main `7515696`, source stamp
`fad6ec0`): binary sha256 `7589b3f7…`, server
version **0.9.5** (0.9.4 → 0.9.5 for this landing).
**Full profile: 318 tools** (unchanged count — no
new tools; the census pin in fathom-cli
composition.rs holds at 318, re-measured by its
test at this landing). The Zen walker
(`ZenWalker::read_struct` in usmap.rs) now decodes
the natively serialised struct family that appears
as slots inside unversioned streams: `FrameNumber`
(a bare i32), `MovieSceneFrameRange` (two
`FrameNumberRangeBound`s of {Type u8, Value i32},
Value carried even for Open bounds),
`MovieSceneFloatChannel` / `MovieSceneDoubleChannel`
(the full native channel frame — bulk Times and
per-key value arrays with the 24-byte tangent
block, DefaultValue, TickResolution, KeyHandles).
Each native reader validates its own framing
(element sizes, paired counts, enum bytes, the
default-value flag, a positive tick denominator)
and refuses by name rather than emit a partial
value; every other refusal is exactly as
fail-closed as before. The converter path also
resolves an export's schema class from the package
header's ScriptObjects-resolved class name (a hint
that can only name a class the schema carries),
which cures the `class_unresolved` family for
exports whose names cannot prefix-match (UMG
widget animations). On the ikisaw corpus with the
recovered schema (sha `b2a48142…`): decoded
14,356 → **61,434** of 71,054 (partial 726
unchanged, not_decoded 55,972 → 8,894); the
MovieScene family went 243 attempted / 0 decoded
(187 `schema_mismatch` + 56 `class_unresolved`) →
**243 / 243 decoded**. The schema-less converter
baseline reproduces exactly (42 curves / 130 keys,
twin runs byte-identical, same 4 curve refusals).
Converter-layer residuals, named in the task
record: 56 widget MovieScenes carry no
TickResolution in their streams (their channels
carry (60000, 1) natively), 186 sequences assemble
empty under the converter's binding-name tranche,
and 1 refuses a negative playback start by design.

## Known limits — recorded from title records (2026-12-19 fold-back)

- `census_addressables` refuses Addressables catalogs whose key data
  uses non-string (tag-1) keys: `artifact_integrity_mismatch`
  ("JSON catalog key 403 has type tag 1; the recovered layout covers
  string keys (tag 0) only"). First recorded on Heroin Battle Arena
  (Unity 2022.3.52f1 IL2CPP, catalog census recovered by independent
  parse: 810 IDs). Cure commissioned: Pass D Brief 1
  (records/).
- `UNITY_EXTRACT_BYTES_MAX` is a **cumulative per-call budget**,
  not a per-file cap (FR-01/FR-18 settlement, source-settled
  2026-12-19; full settlement the authoring machine
  `records/` §4, correction
  filed in `MAJI-CLOSURE.md` §1.6). The constant exists in
  `crates/fathom-core/src/limits.rs`:
  `UNITY_EXTRACT_BYTES_MAX = 4_294_967_296` (4 GiB). One
  `ExtractState` serves one `extract_unity_payloads` invocation,
  shared across all sources of that call; `write_budgeted`
  (`crates/fathom-native/src/unity.rs`) refuses a write that
  would push the call's written total past the bound, and that
  entry lands as `skipped_budget`. The arm classes write under
  a separate 16 GiB budget, `UNITY_ARM_EXTRACT_BYTES_MAX`
  (17,179,869,184), for the native-class documents. Consequences:
  (i) do not claim a file was budget-blocked without a
  `skipped_budget` record naming it — in the Maji_Iki instance
  no `skipped_budget` record named the 20 textures in question,
  and they decoded 20/20 (population 394/394) once the payloads
  rung was simply run over `resources.assets`; (ii) inlined
  constants do not survive into the installed binary's strings,
  so a binary strings check cannot rule a symbol out —
  `strings` on the installed 0.9.9 binary contains no
  `UNITY_EXTRACT_BYTES_MAX` string (Rust inlines the constant),
  and that absence proved nothing about the budget's existence.
  The wrong claim "4 GiB budget blocked 20 textures" stood in
  the Maji_Iki closure record until it was settled against the
  fathom source; neither bound was approached by those runs
  (`skipped_budget` 0 in both proof runs).
- `decode_unity_textures` stops mid-run when its global output
  budget is exhausted (`decode output budget exhausted`), keeping
  the partial output with no per-file accounting of where it
  stopped. First recorded on Magic Coin (2,878 files written;
  the media census over the same files was complete, so the census
  layer — not pixel decode — is the load-bearing surface when this
  fires). A budget parameter or a decoded-prefix manifest would
  close it; recorded as a note, not a commission (proportionality,
  per the title record).

## Adjacent skills

`ai-mcp-mcp-skill-over-mcp-async-run-fathom-dynamic-census` (the gdb dynamic-census pass)
and `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` (game extraction) are
procedure skills that run on top of this surface; this
skill is the install/surface record they share. Managed
(Mono) code recovery is not a fathom surface — it is
the `ilspycmd` route recorded in
`ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games`.

## Surface — refreshed 2026-12-19, converter surfaces landing (supersedes the counts above)

Re-probed firsthand from the /opt binary after the
converter-surfaces landing (main `048a806`, source stamp
`b6b60ad`): binary sha256 `287b1347…`, server version
**0.9.6** (0.9.5 → 0.9.6 for this landing). **Full
profile: 318 tools** (unchanged count — no new tools;
the census pin in fathom-cli composition.rs holds at
318, re-measured by its test at this landing). The
converter (`convert_unreal_cooked_spec`) gains cure
(b)'s header-class schema decode for all schema legs
plus per-surface `fathom-cooked-evidence/1` evidence
documents and a manifest `surfaces` census, and the
landing cures for the converter-layer debt cure (a)
exposed: the binding walk reads the schema decode's
emitted names (`ObjectBindings` / `BindingName` /
`ObjectGuid`; `CameraBindingID` resolves through its
nested `Guid`), a MovieScene with no TickResolution of
its own falls back to its channels' native rate (only
when every channel carrying one agrees, counted as
`tick_resolution_from_channels`), open section-range
bounds fold to the clip range, and 3D-transform
sections resolve their nine channels from the repeated
same-name rows the decode emits. On ikisaw with the
recovered schema (sha `b2a48142…`): sequences written
0 → **159** of 243 MovieScene exports (channels 2,005,
keys 29,423; 15 empty; the rest refused by name —
duplicate key frames across sections, 1 negative
playback start by design, 1 with no rate from any
source); per-surface evidence — mesh 416/438 (22
SkeletalMesh refused on PerPlatformFloat), texture
1,171/1,171, audio 628/628, anim 494/514 (20 refused:
PerPlatformFrameRate / AnimationAttributeIdentifier),
morph 3,915/3,915, blueprint Function 5,151/5,151
byte-level (script-end marker 5,151/5,151); project-
converted 0 per surface by design (no the engine mesh /
image / audio format  — the format ruling is
the user's). The schema-less baseline reproduces
exactly (42 curves / 130 keys, same 4 refusals) and
the wrong-schema (eriksholm) adversarial stays
fail-closed by name.

## Surface — refreshed 2026-12-19, .je XOR bundle landing (supersedes the counts above)

Re-probed firsthand from the /opt binary after the
.je-XOR landing (main `acf6daa`, source stamp
`b946517`): binary sha256 `7b9cef4d…`, server version
**0.9.7** (0.9.6 → 0.9.7 for this landing). **Full
profile: 319 tools** (+1 — the census pin in
fathom-cli composition.rs holds at 319, re-measured
by its test at this landing). The new tool is
`decrypt_xor_unityfs_set` (fathom-native): a
repeating-XOR UnityFS bundle rung for the `.je`
carrier class — known-plaintext key recovery from
the bundles alone, with the never-`env.container`
rule encoded. Gate : 7,608/7,608 bundles
across both Hypnosis Master holdings, hash-identical
to the extraction pass's Leg A output. Landing:
branch `main` fast-forwarded
to main (`b946517`), agent cards regenerated and
committed (`93f65ff`, gunsmith verify AGREE at 319 /
0.9.7), a two-lint clippy cure on the new file
(`acf6daa`, behaviour unchanged, crate tests green),
workspace gates on the merged tree 2,198 passed /
0 failed; pushed to origin/main and read back at
`acf6daa` (user word 2026-12-19 08:11 PT).

## Surface — refreshed 2026-12-19, animator/metadata census landing (supersedes the counts above)

Re-probed firsthand from the /opt binary after the
animator/metadata landing (main `48a6604`, source
stamp `c3511ff`): binary sha256 `14ec3e95…`, server
version **0.9.8** (0.9.7 → 0.9.8 for this landing).
**Full profile: 321 tools** (+2 — the census pin in
fathom-cli composition.rs holds at 321, re-measured
by its test at this landing). The new tools are
`census_animator_states` (fathom-native:
AnimatorController state-grain census — layers, state
machines, states with clip bindings resolved through
blend trees, transitions with conditions, parameters;
plus AnimatorOverrideController clip pairs) and
`census_il2cpp_metadata` (fathom-native: single-file
`global-metadata.dat` census — header/section census
for metadata versions 29–31 with consistency
cross-checks; transformed or unproven-version files
refused by name). Gate : the Hypnosis
Master fixture — controllers 104/104, overrides
12/12, clips 472/472 resolved, twin runs
byte-identical (document sha256 `e2615cdc…`); the
metadata census matched the extraction driver's
independent counts exactly (string pool 89,689,
type definitions 12,261). Landing: branch
`main` merged to
main (`327e413`), agent cards regenerated and
committed (`48a6604`, gunsmith verify AGREE at 321 /
0.9.8; /opt specs card regenerated, sha256
`c191fc7b…`), workspace gates on the merged tree
2,204 passed / 0 failed; /opt reinstalled from the
merged main (the branch-built binary it replaced is
kept as `records/`)
and the reinstalled binary's census output verified
byte-identical to the branch build's gate document
(`e2615cdc…`); pushed to origin/main and read back
at `48a6604` (user word 2026-12-19 08:46 PT).

## Surface — Hypnosis Master fold-back consolidation, 2026-12-19 (pin )

This section consolidates the three Hypnosis Master
rungs into the single current pin; it supersedes the
0.9.7 / 319 pin in the `.je` section above as the
current state (that section stands as its dated
landing record). Server **0.9.8**, full profile
**321 tools** (318 → 319 → 321), /opt reinstalled
from main `48a6604` and verified byte-identical
against the branch build's census gate document.
The three rungs, all YIELDED and LANDED to main:

1. `decrypt_xor_unityfs_set` (0.9.7, main `acf6daa`)
   — repeating-XOR UnityFS `.je` bundle-set decryption
   with known-plaintext key recovery, deterministic
   `xor-decryption-manifest.json` (period + recovered-key
   SHA-256 only, never key material), plain bundles
   passed through byte-identical, unrecoverable files
   refused by name; the never-`env.container` family
   rule is encoded in the tool (no container code path).
   Gate: 7,608/7,608 `.je` across both holdings,
   0 refused, period 17, 3,804/3,804 hash agreement
   with the independent driver pass.
2. `census_il2cpp_metadata` (HM-T1, 0.9.8, main
   `48a6604`) — single-file `global-metadata.dat`
   census: header/version, section table with sizes,
   string-pool count, image/assembly counts, file
   hash; transformed or unproven-version files refused
   by name. Gate: Hypnosis Master metadata matched the
   driver's independent counts exactly (string pool
   89,689; type definitions 12,261).
3. `census_animator_states` (HM-T2, 0.9.8, main
   `48a6604`) — AnimatorController state-grain census:
   layers, state machines, states with clip bindings
   resolved through blend trees, transitions with
   conditions, parameters, plus AnimatorOverrideController
   clip pairs. Gate: controllers 104/104, overrides
   12/12, clips 472/472 resolved, twin runs
   byte-identical. **Known limit:** controllers in
   typetree-stripped serialized files are refused by
   name (Hypnosis Master: MessageBox, SplashScreen,
   START) — the cure is an external typetree source
   for stripped files, filed as a scoped brief in the
   Hypnosis Master consolidation manifest, not yet built.

Catalogue pin for the `fleet_mcp_fathom` row settles
at **321** in the same act.

## Surface — refreshed 2026-12-19, FSB5 decode landing (supersedes the counts above)

Re-probed firsthand from the /opt binary after the
FSB5 decode landing (main `adae675`, source stamp
`931b7a4`): binary sha256 `cf42b1cb…`, server
version **0.9.9** (0.9.8 → 0.9.9 for this landing).
**Full profile: 322 tools** (+1 — the census pin in
fathom-cli composition.rs holds at 322, re-measured
by its test at this landing). The new tool is
`decode_fsb5` (fathom-native, the Maji_Iki T2 rung:
FSB5 bank decode — PCM-family streams (codecs 1–5)
rewrapped to WAV verbatim; codec-15 Vorbis streams
reconstructed into standard Ogg Vorbis and decoded
to 16-bit PCM WAV through lewton (T2-D2), the
bank-declared sample count enforced exactly). The
Vorbis setup packets come from a pinned data asset
(T2-D1): `crates/fathom-native/assets/fsb5_vorbis_setup_headers.bin`
(161 entries, sha256 `32aeaa6b…`; provenance file
beside it — community table lineage python-fsb5 /
Fmod5Sharp / vgmstream, derived project-side from
the project-provisioned vgmstream-cli r2168 binary
and validated by a bit-exact in-module setup
parser). A setup id the table does not carry is
refused by name (`setup_unknown:<crc>`), never
force-fit. Gates: 12/12 banked Maji_Iki smoke banks
decode end-to-end, sample counts exact, PCM within
1 LSB of the banked vgmstream/libvorbis oracle
WAVs, twin runs byte-identical; corpus coverage
census 81/81 distinct setup ids over 25,072 held
codec-15 subsounds; workspace suite 2,210 passed /
0 failed; theodolite verified-zero on the touched
files (planted-error control reported). Landing:
branch `main` merged to
main (`f54526a`), agent cards regenerated and
committed (`adae675`, gunsmith verify AGREE at 322 /
0.9.9; /opt specs card regenerated, sha256
`2ca47c56…`); /opt reinstalled from the merged main
(the 0.9.8 binary it replaced is kept as
`records/`) and the
reinstalled binary's decode of smoke bank
fsb5_04 verified byte-identical to the branch
build's gate output; pushed to origin/main and
read back at `adae675` (user word 2026-12-19
09:46 PT).

## Surface — refreshed 2026-12-19, FR-01 + FR-05 deployment (supersedes the version above; counts unchanged)

Deployed from origin/main `09b9c1a` (FR-01 merge:
MeshRenderer/MeshFilter/Material payload documents,
`e7f15a7`; FR-05 merge `375affa`: shared TaskStore so
task handles survive re-discover on the HTTP service)
under user commission 2026-12-19 16:24 PT. Server
version **0.9.10** (0.9.9 → 0.9.10, the repo's
patch-per-landing convention; version commit `7dc9185`,
cards commit `c981396` — both on the the workstation mirror's
local branch `main`, not
pushed under this commission). Binary sha256
`71b80772…`, built brokered on the workstation (release,
fathom-cli). Gunsmith verify AGREE at 322; /opt specs
card regenerated from the deployed source (stamp
`7dc9185`, sha256 `a0f55f41…`, byte-identical to the
committed repo card). Surface unchanged: tools/list
re-probed from the installed binary — **322 tools,
names byte-identical to the 0.9.9 baseline capture**.
Functional probes against the installed binary: FR-01
extraction over the Maji_Iki 0.551 targets emits
MeshRenderer 1854 / MeshFilter 1275 / Material 30
documents (the FR-01 record's counts exactly); FR-05
HTTP repro (the FR-05 pass's own harness) collects
4/4 scenarios (baseline 0.9.9: 0/4). Rollback artefact:
`records/`.
Record: the authoring machine `records/`.
