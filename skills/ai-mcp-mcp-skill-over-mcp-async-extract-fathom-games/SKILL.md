---
name: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games
description: >
  Call fathom's game-extract pass: the clean-room reverse-engineering MCP's census and
  extraction tools for shipped game trees — Unity bundles and SerializedFiles, Live2D
  Cubism moc3 models, Ren'Py RPA, RPG Maker RGSS and MV/MZ media, Unreal pak / uasset /
  IoStore, GameMaker data.win, KiriKiri XP3, cross-engine audio, meshes, rigs, dialogue,
  and UI structure — under default-deny allow_tools config, confined atomic outputs, and
  a manifest entry for every outcome. The tools exist server-side; this skill is the
  tool-calling reference: exact config, build and launch discipline, proof numbers, and
  the named gaps the reader declines to route around. Trigger keywords: fathom census,
  game tree census, extract unity bundle, census cubism model, moc3 census, engine
  fingerprint.
---

# Fathom Game Extract

## Purpose

Fathom is a clean-room reverse-engineering MCP — Tiger Style, enterprise-grade,
security-conscious, methodologically in the Ghidra/NSA RE discipline. This skill teaches
precisely how to call its game-extract tools, with what config, and what they cannot do.
It invents no tool, argument, or schema: argument shapes come from the server's live
registry at call time, never from this file or from memory.

**Pass note.** Fathom is a Qompass AI server used on adult-title study material.
Specs it emits are engine-neutral. Verbatim game text stays RE-side: a downstream spec
carries a hash plus a locator for dialogue or story text, never the text itself.

**Gate state (2026-11-02, as landed; push state superseded — see below).** The pass landed as 24 local commits on the workstation branch
`main`, base `c930fb5`, tip `9ad3340`, in the workstation `~/fathom` —
at that date LOCAL ONLY, not pushed. **That push state no longer stands:** fathom work
has since been pushed via the Git Data API route — the 2026-11-27 addendum below records
its branch landed @ `a5f8e88` "pushed byte-identical via the Git Data API" — so do not
cite this header as evidence fathom is unpushed. Programme gates at landing: workspace tests 589 passed / 0 failed; strict
clippy clean (`--all-targets -- -D warnings`, clippy 0.1.100) on the pinned
`nightly-2026-09-25`; Diver headless-nvim diagnostics 0 errors / 0 warnings on all 19 pass
files; `nix build` and `nix flake check` rc 0. Evidence: `GATE-REPORT.md` in
`records/` and the the workstation work dir below.

## The two proof-pass tools

`extract_unity_bundle` and `census_cubism_model` are the  proof pair. Both are
**observe-class** in the fathom registry and **default-deny until named in `allow_tools`** —
verified live: with a deny config both refuse with rc=1 and the house default-deny error
(proof outputs `out/deny-census.json`, `out/deny-extract.json` in the work dir). Never
assume a game-extract tool is callable because it appears in `tools/list`; loading is not
permission.

## Work config

The workstation work dir: `~/app`. The proof config
`fathom.toml` there carries `allow_tools` = `extract_unity_bundle` and
`census_cubism_model` (both named, or neither runs) and `target_roots` = the rips tree +
the work dir + `~/app`. `fathom-deny.toml` sits alongside it for
the refusal proof — run the deny config first on any new setup and confirm rc=1 before
trusting the allow config. Per-rung configs follow the same shape:
`fathom-{game,rpa,rgss,pak,uasset,gm,audio,mesh,dialogue,ui}.toml`.

## Build and launch discipline (the workstation)

- **Profile:** the CLI's default profile is `core` — the full
  game-extract surface loads only with `--profile full` on the `fathom tool`
  invocation. A game-extract tool that appears
  missing is a profile problem before it is a registry problem. (V3 validation
  2026-12-01; exercised end-to-end in the F12 fixture pass, 2026-12-01.)
  Counts refreshed 2026-12-16 (live probe of the /opt binary): core is
  **17 tools** and the `full` catalog is **292 tools** — the 8-tool core
  and 195-tool catalog figures in the original bullet are superseded.
  Counts refreshed again 2026-12-19: server **0.9.5**, `full` catalog
  **318 tools** (core still 17) — the 292 figure above is superseded
  as the current pin; it stands as its dated probe record.
  Counts refreshed again 2026-12-19 (Hypnosis Master fold-back):
  server **0.9.8**, `full` catalog **321 tools** (core still 17) —
  the 318 figure is superseded as the current pin; see
  `ai-mcp-mcp-skill-over-mcp-async-drive-fathom`'s fold-back consolidation section for the three
  rungs (`.je` XOR, `census_il2cpp_metadata`,
  `census_animator_states`) that carry the count.
  Note a bare `serve` on the workstation currently answers full, because the
  operator XDG config sets `tool_profile = "full"`; name the profile.
- The workstation tree: `~/fathom`. All cargo runs under `bash -lc` or via explicit
  `rustup run` with the pinned `nightly-2026-09-25` (clippy resolves 0.1.100); a verdict
  from a non-login the workstation shell is not evidence.
- Task-end cleanup deleted the repo `target/`, CLI binary included. The game-intake pass
  rebuilds it with `cargo build -p fathom-cli` (pinned nightly, `bash -lc`) and keeps
  `target/` as a named follow-on input. Rebuild before any further proof run.
- Long runs use the file-mediated detach pattern: output to a `<name>.log`, exit code to
  a `<name>.done`, read both with foreground calls. Background-exec handoffs are not
  evidence.

## The R2–R10 census / extraction surface

All tools are delivered default-deny; name each one in `allow_tools` for the rung you are
running. Read-class `inspect_*` tools census only; observe-class `extract_*` / `census_*`
tools write only under the confinement law in the next section.

| Rung | Surface as landed |
|---|---|
| R2 — game-tree census | `census_game_tree`: engine fingerprint + one unified manifest per tree. Corpus: 120 top-level entries — unity 49, rpgmaker 16, renpy 14, unreal 3, godot 3, gamemaker 3, electron 2, nwjs 2, unknown 28, each unknown evidenced, not guessed. |
| R3 — Ren'Py | `extract_renpy_archive` extracts `.rpa` on the census reader's own factored-out parse, so extraction cannot disagree with the census; `.rpyc` is censused as data. |
| R4 — RPG Maker | `inspect_rgss_archive` / `extract_rgss_archive` (RGSS archive census + extraction) over one factored parse; the MV/MZ loose-tree census reports encrypted media (`.rpgmvp` / `.rpgmvo` counts, header validity, System.json encryption flags) and never records the encryption key value. |
| R5 — Unreal | `extract_unreal_pak` (pak to v12; writes only after the census's full SHA-1 verification chain; encrypted never decrypted, Oodle recorded never written), `inspect_uasset_package` (package-summary census), `inspect_iostore_container` (`.utoc` header census). |
| R6 — GameMaker + KiriKiri | `inspect_gamemaker_datawin` (data.win census) + `extract_gamemaker_audio`; `inspect_xp3_archive` + `extract_xp3_archive` (XP3 census + extraction; protected entries recorded, never written). |
| R7 — audio header census | `census_audio_tree`: header-only census (codec, channels, sample rate, duration with its derivation basis), categorised from the game's own path vocabulary. Census only under the audio-silence rule: nothing is ever played. |
| R8 — meshes / rigs / expressions / physics as data | `inspect_gltf_model`, `inspect_fbx_binary`, `census_blend_file` (Execute-class; operator-configured Blender backend, headless, autoexec disabled), plus the Cubism content census: exp3 expressions carry parameter values, motion3 carries duration / fps / curve-target histograms, physics3 ships as per-setting summaries AND the raw document verbatim. |
| R9 — dialogue and story as data | `extract_rpgmaker_dialogue` (MV/MZ event dialogue to `dialogue.jsonl`) + `census_dialogue_tree` (Ren'Py labels / menus / graph edges, Tyrano, Naninovel, Yarn / Ink at container level, `.rpyc` at strings level only). Extraction stays RE-side; downstream specs reference it by hash + locator. |
| R10 — UI structure census | `census_ui_tree`: Ren'Py screens with widget structure, the RPG Maker plugin list plus Window_* / Sprite_* class census, and the Electron / NW.js HTML/CSS/JS census with framework fingerprints. |

Full delivered tool list (all default-deny): `census_audio_tree`, `census_bepinex_package`, `census_blend_file`,
`census_cubism_model`, `census_dialogue_tree`, `census_game_tree`, `census_ui_tree`,
`extract_gamemaker_audio`, `extract_renpy_archive`, `extract_rgss_archive`,
`extract_rpgmaker_dialogue`, `extract_unity_bundle`, `extract_unreal_pak`,
`extract_xp3_archive`, `inspect_fbx_binary`, `inspect_gamemaker_datawin`,
`inspect_gltf_model`, `inspect_iostore_container`, `inspect_rgss_archive`,
`inspect_uasset_package`, `inspect_xp3_archive`, `plan_bepinex_plugins`, `recover_cubism_models`.

## Sprite class — `parse_sprite` (landed fathom 0.9.0, 2026-12-18)

Fathom 0.9.0 added the Sprite-class surface. Before it,
fathom recovered **zero** sprites — every payload was
refused and the class was oracle-only (extraction
closeout T1, the highest-value gap of the Maji_Iki
extraction).

The Unity 6000 lesson: Unity 6000 serializes one extra
field, `m_ScriptableObjects` — a counted PPtr array
after `m_Bones`. `parse_sprite` races the classic
layout against the 6000-era tail variant, and a
variant wins only by closing the payload exactly; no
variant is preferred by version sniffing.

Proof  (Maji_Iki, Unity 6000.2.8f1):
**5,201/5,201 sprites** recovered, field agreement
**434/434** against the oracle, total extraction
**6,649 → 11,850** entries. A future Unity title's
sprites are a fathom-first surface now, not an
oracle route.

## Managed (Mono) code recovery — the ILSpy route 

For managed (Mono) Unity titles, code recovery is
`ilspycmd` on the workstation — **11.3.0.10298**, a project
prefix install (the workstation `~/.local/lib/ilspycmd/
11.3.0.10298/`, wrapper `~/.local/bin/ilspycmd`),
NOT a dotnet global tool: the global tool was
uninstalled 2026-12-20 (symlink-census Option A;
update via `~/.local/lib/ilspycmd/
update-ilspycmd.sh <version>`). Originally
installed during the Maji_Iki extraction
(closeout T4, closed in-pass) — run in
full project mode against the game's assemblies.
Fathom does not decompile managed code; this is the
route, not a workaround.

Proof  (Maji_Iki): `Assembly-CSharp.dll` →
**294 types / 5,807 methods / 145,706 lines**, zero
errors, no obfuscation, no failed methods.

## Hypnosis Master blocks (2026-12-19 fold-back)

**(a) XOR-obfuscated UnityFS bundles (`.je` family).**
Census asset paths from the title's FileLogs/DependLogs;
**never call `env.container`** on this family. Decrypt
with fathom's `decrypt_xor_unityfs_set` (known-plaintext
recovery; supply `key_hex` only when a key 
exists). Non-bundle files in the target tree are refused
by name — that refusal is the classifier working, not a
failure. Reconcile on two numbers and do not conflate
them: the rung's UnityFS declared-size verification per
file, and the parse-side object count from the extraction
driver (Hypnosis Master: 7,608/7,608 decrypted; 120,783
objects/holding by driver parse).

**(b) Typetree export naming.** Name typetree exports
(bundle + serialized-file index + path_id). A bundle may
carry multiple SerializedFiles whose path_id spaces
overlap; (bundle + path_id) filenames collide and
silently overwrite. Proven on Hypnosis Master: exactly 9
duplicate path_ids in 1 bundle cost 9 of 11,687 typetree
JSONs — files lost, objects and bundle grain intact.
Verify a shortfall's cause before re-running anything:
the count delta was filename collision, not parse loss.

**(c) Holdings re-census + archive-carrier rule.**
Re-census the holdings at stage start; an archive is a
source only after hash-equivalence. Holdings change
between screen and extraction. If a loose tree is gone
and an archive carrier survives, sift-list it and prove
it file-for-file hash-identical to a surviving holding
before extracting from it (Hypnosis Master A267: 3,835
common, 0 diffs vs B510). Files that existed only in the
lost tree are named shortfalls in the stage record —
never silently dropped, never reconstructed by guess.
(Hypnosis Master shortfall : the A267-only
player saves `Slot1.es3` / `BaseConf.es3`, in no surviving
carrier, unrecoverable; nil consequence for game data.)

**(d) Dependency-closure caution.** A dependency list
proves closure, not binding. Shared-pool controller
templates make dependency lists identical across
characters and inclusive of other characters' assets
(Hypnosis Master: the four Student controllers' closures
include other characters' SX animations). Participation,
binding, or §3-relevant claims require direct field/graph
evidence; a closure line is never that evidence.

**(e) TextAsset payloads are exported verbatim — never
through a text decode.** The extraction driver's `.txt`
export of `m_Script` as UTF-8 with replacement is lossy
for binary TextAssets and it bit twice on this title:
the `HotUpdateScripts` hot-update blob (1,518,096 B) had
to be re-dumped raw from the bundles before it could be
decrypted and decompiled, and the S5 Localization table
(1,371 rows) had to be rebuilt from raw bundle bytes
because the seat's `.txt` export was byte-corrupt. Cure
 for every future driver: export binary
`m_Script` / TextAsset payloads verbatim (raw bytes, or a
`.bin` beside any text rendering); a payload that is not
provably text is never written through a lossy decode.
This cure is also filed as a scoped brief in the
Hypnosis Master consolidation manifest.

## Cubism model recovery — `recover_cubism_models` (landed 2026-12-07)

Observe-class; name it in `allow_tools`. Recovers complete Live2D Cubism model
sets — moc3, textures decoded to PNG, model3/cdi3, motion3 clips — from Unity
bundles, loose trees, and ZIP archives, under the same output confinement law
below. Landed on fathom main `c698e32` (registry 252 → 253) as the composed
train's follow-up; gate record
`records/`, landing record
`records/`.

Proof : aria-succubism 57/57 models recovered from Unity bundles
(1,053 clips reconciled: 990 Cubism-bound + 24 not-bound + 39 parse-failed,
each listed); Yukie ZIP 5/5 models, 214/214 motion3; loose-path recoveries
sha256-identical to the source moc3s; determinism twin-run 2,524 files
byte-identical.

Named limits (from the gate report — limits of the tool, not defects to route
around):

- **F1 — mid-payload moc3 corruption is undetectable on the loose/ZIP path.**
  The moc3 is an opaque blob by design; the loose path checks magic + version +
  the bytes present, and with no external hash a flipped payload byte is
  indistinguishable from a valid model. The Unity path is unaffected (exact
  array consumption).
- **F3 — verdicts are manifest-status; files are still written.** A model
  demoted to `status:"review"` has its (partial) set written under the output
  dir. A consumer that ignores manifest `status` receives defective bytes —
  always read the manifest verdict, never treat file presence as recovery.
- **cdi3 Groups do not survive Unity import.** Recovered model3 Groups are
  empty for Unity-sourced models — a declared conversion loss in the manifest,
  matching the source data, not a recovery defect.
- **Structural validation is v5-scoped.** Truncation / dangling-offset
  detection (`cubism::check_moc3_structure`, the F2 cure) applies to moc3 v5;
  other versions proceed on magic+version with a manifest note that the
  structural check is unavailable — no false declines.
- **Census cross-check limit (G-B):** `census_cubism_model` reads moc3 v5
  only. Recovered v3 moc3s are valid recovery output, but the census refuses
  them (`unsupported_target`) — do not read a census refusal as a recovery
  failure.

## Output confinement law

Every extraction write obeys all four rules; a call that cannot is refused, not worked
around:

1. Outputs go through `paths::validate_output_dir` — no `..`, canonicalised ancestor plus
   root-prefix check against `target_roots`.
2. Writes are atomic: temp file, then rename.
3. Extraction is budgeted by `UNITY_EXTRACT_BYTES_MAX`; the pak reader additionally
   carries its documented `PAK_TARGET_BYTES_MAX` (64 GiB) because it streams bounded
   ranges only.
4. EVERY outcome is a manifest entry — extracted / carved / skipped-budget /
   not-extracted. `manifest.json` lands in the output dir and is retained as proof. No
   silent skips, ever.

## Proof numbers (the credibility anchors)

- **Census vs hand-made ground truth: 113/113 checks MATCH** across 9 Live2D models —
  moc3 sha256 / version / bytes, ordered parameter ids + ranges (min/max/default,
  cross-checked by an independent struct-level probe), drawables, parts, and model3
  groups, including honestly-empty EyeBlink/LipSync Ids.
- **Extraction vs UnityPy 1.25.2:** SerializedFile per-class object counts agree on all 8
  containers; **114/114 Texture2D metadata records agree on every field** (name, width,
  height, format, mip count, complete image size).
- **moc3 carving: 8/8 byte-identical.** The proof titles' moc3s are not TextAssets — they
  are byte arrays inside MonoBehaviour payloads, recovered by MOC3 magic scan + int32
  length-prefix carving, sha256-matching ground truth.
- Corpus-scale rung proofs exist per rung (RPA 88,394 entries / 0 refused; RGSS 15,726
  entries agreeing exactly with an independent Python walk; pak and dialogue counts in
  the gate report). Quote the gate report, not this summary, for those.

## UE5 Zen/IoStore titles — the Ikisaw procedure

For a packaged UE5 Zen title (Ikisaw / StoryFramework is the
worked instance): (1) `inspect_iostore_container` for the
TOC census; (2) `extract_iostore_chunks` — every chunk
BLAKE3-verified before write (Ikisaw: 9,673/9,673 main,
1/1 global, pak 1,639/1,639 via `extract_unreal_pak`);
(3) `extract_unreal_cooked_values` WITHOUT a schema first,
and record the export digest as the title's baseline
(Ikisaw: 5,661 packages / 71,054 exports / 130 FRichCurve
keys, digest `26589505…`). The schema-less path is the
control: any later schema or walker work must reproduce
that digest byte-identically before its own numbers are
believed (proven 2026-12-18, when the repro matched exactly
and the disposition could be re-filed as reproduced).

Property-level decode needs the title's .usmap schema,
which packaged builds do not ship. The schema is data, not
decoder: recover it with `recover_zen_schema` (fathom
0.9.2+, static registration data in the shipping executable;
no corpus binary is executed), then re-run cooked values
with the `schema` argument. Fail-closed refusals are named
(`decode_refusal`, `class_unresolved`, `schema_mismatch`) —
report the three counts separately; a refusal mass is a
named mechanism to cure, never a number to average away.

## Recorded format & route notes — clean-room programme trio (2026-12-19)

- **Mono IL census route.** For Mono-backend Unity titles, monodis
  typedef/field/method tables recover the whole state model in
  minutes (Magic Coin: 82 typedefs) and ilspycmd gives full source;
  take the census before any decompile decision.
- **NovelScr CSV.** A minimal VN scenario format exists outside
  Ren'Py: the whole TextAsset is concatenated, split on `#` into
  records, each record split on commas (image / text / SE /
  voice). `census_dialogue_tree` is Ren'Py-shaped and returns an
  empty graph on it — census from source + TextAsset extraction
  instead. Companion warning: `%P######` codes show stat effects
  can travel *inside* dialogue strings, parsed positionally;
  project formats keep effects out-of-band.
- **IL2CPP expansion refusal is correct behaviour.** On an IL2CPP
  holding, `expand_unity_monobehaviours` refusing every object
  ("class not found in Managed metadata" — Heroin's Battle Arena,
  2,295/2,295) is the rung working as designed; the layout source
  is the il2cpp-index slice, not Managed metadata. Do not file it
  as a tooling gap.
- **One-off proprietary archives: parse in-pass, with controls.**
  Where fathom has no rung for a one-off format family (Inmin
  `.pac`/`.idx` + `.dat`: UTF-16LE names, `0xFF00FF00` markers,
  `:DATA` i32 cell streams in `0xFFFF`-padded slots), a purpose-
  built in-pass parser closes the layer; its positive controls are
  per-entry bounds checks and sequence contiguity/gaplessness
  (772/772 entries, 9/9 non-empty archives). A general rung is a
  separate commission decision, not the default.

### Godot PCK format 4 — directory offsets are file_base-relative

For PCK format 4 (Godot 4.7.1, Modification App, proven
2026-12-12): directory entry offsets are relative to
`file_base` — absolute offset = entry offset + file_base
(112 in the title ). The naive absolute reading
MD5-mismatches every entry; under the corrected rule all
18,828 entries MD5-verify. Path lengths include NUL
padding to 4 B. Verify any new PCK title with a sampled
MD5 check under the corrected rule before trusting a
census built on the naive one.

## UnityPy and IL2CPP route notes (2026-12-19 fold-back)

> **UnityPy container trap (Hypnosis Master 2026-12-11; Hypnosis2 2026-12-01):**
> `env.container` can spin indefinitely on some titles' bundles while loads
> are instant. Route: `env.objects` + `read_typetree()`; take the asset-path
> census from the title's own logs/catalog where present. Never call
> `env.container` unguarded on an uncensused title.

> **Protected-metadata family (Hypnosis2, rung 2026-12-15):** a repacked
> v29.1 metadata (128 B inserted head block, per-section counter-XOR
> `ks[i]=(i+φ)&0xFF`, 36 B→32 B method repack, heap inserted byte) is fully
> invertible statically; reference implementation `assemble2.py` beside
> records/ A bad-magic metadata is a
> transform question, not a dead end — and Il2CppDumper/Cpp2IL fail at the
> same gate, so do not report the title unrecoverable from their failure.

> **Surrogate-mangled extractions (Hypnosis2 FATHOM §4.3):** UnityPy string
> round-trips can replace invalid bytes with U+DC80–DCFF surrogates; such
> `.bytes` copies are corrupt as bytes. De-mangle before any binary parse
> and mark mangled copies in the evidence tree.

## Named gaps — refusals, not workarounds

The reader DECLINES each of these. Do not route around a gap with an outside tool, a
guess, or a silent downgrade; record it as the gap it is and name it in the run's output.
(G1's entry records the project's texture route as it stands after the codec
landing and the 2026-12-02 adoption — a record of landed state, not a
route-around. No other gap carries one.)

- **G1 — Texture2D PIXELS never decoded by `extract_unity_bundle`.** Metadata
  always; its output still carries `pixel_data: "not_decoded"`. The pixel surface
  itself has **landed** (state as of 2026-12-02): fathom's clean-room texture codec
  is the separate tool `decode_unity_textures` on fathom main
  (`crates/fathom-native/src/texture_codec.rs`; rung 1 BC1/BC3, rung-1 commit
  `9bb2a08` ancestry-verified on main; rung 2 added uncompressed formats) —
  differential corpus 1,381 textures bit-exact against the AssetRipper oracle
  across 8 titles. Coverage is format-bounded, and the bounds moved on
  2026-12-02: rung 3 added BC7 (fathom main `0d79165`; 25/25 Nisekaiju BC7
  bit-exact) and rung 4 added the Crunched wrappers DXT1Crunched/DXT5Crunched
  (fathom main `1f616e6`; 67 real crunched streams bit-exact on every mip
  level against the compiled pre-chunk crnd reference + texture2ddecoder —
  the grammar is the pre-chunk crnd variant Unity's encoder emits, not the
  chunk-era grammar; record `records/`).
  Texture coverage in the programme's census terms: Nisekaiju 99.93%
  (5,559/5,563), HypnosisApp2 98.61% (1,347/1,366). Still open: the
  BC6H/BC4/BC5 family and the ETC/ASTC tail. Since the user adoption of
  2026-12-02 the default Unity extraction path overall is the bundle-native
  crate, with AssetRipper retained as differential oracle (see
  `an external guide` / `game-re-run-assetripper-rung`); the earlier
  / routing (pixels via AssetRipper, codec as a future successor
  track) is superseded by that landing + adoption. Currency caveat, verified
  2026-12-02: the deployed the workstation fathom binary predates the codec in its
  catalog (`--profile full` lists 193 tools and answers "unknown tool" for
  `decode_unity_textures`, while the tool is present in the the workstation source
  tree) — a deployment-currency gap, not a capability gap; rebuild from
  fathom main before calling the codec. Verified working invocation
  (2026-12-02, rung 4 pass): `cargo run -p fathom-cli -- --config <cfg>
  --profile full tool decode_unity_textures '{"target": "<.assets file or
  dir>", "output_dir": "<abs path under a target root>"}'` where the config
  names the target's root in `target_roots` and the tool in `allow_tools`
  (observe-class is default-deny without it); the run decoded HA2's
  `bootLoading` (DXT1Crunched) bit-exact on all 8 levels.
- **G2 — LZMA blocks-info bundles** are censused with `blocks_info_decoded=false` and not
  extracted. Untriggered by the proof titles (loose SerializedFiles); no extraction claim
  exists.
- **G3 — moc3 GEOMETRY + draw order (CLOSED on branch `main`,
  census v3).** The census now carries per-drawable geometry — vertex counts, UV pairs,
  position indices, clipping-mask indices, texture numbers, drawable flags, parent
  deformer/part indices, and per-keyform vertex positions / opacities / draw orders — and
  the draw-order group table, read from the moc3 offset table's geometry entries (the
  OpenL2D section map as layout-verified by the project's lumen moc3 parser; moc3 version 5
  only). Geometry publishes only when every count identity reconciles and the entry-39
  parent table agrees with the scan-attributed parent table; a file that fails validation
  records `drawable geometry` / `draw order` as unknowns instead. Corpus caveat: the
  extension is proven by real-layout fixtures plus an independent Python diff harness with
  planted controls (C2 record, `records/`);
  re-running the 9-model / 113-check ground-truth corpus against the new fields is
  HELD-UNTESTED: the corpus was genuinely unlocated on the workstation after an exhaustive search
  (2026-12-07) and this extension landed on main (`4bf0aa1`, composed trio landing) by
  user ruling without that gate — the gate stands as an open verification, not a pass,
  and closes in one run if the corpus is recovered. Lumen's importer remains the route for
  a full rig import; the census now supplies the assemblable part set (geometry + draw
  order) that G3 previously withheld.
- **G4 — pre-blob type-tree skip is unverified.** Retained as previously modelled, with a
  code comment that no real pre-blob file has been verified against it.
- **G5 — MonoBehaviour typetree semantics are out of scope for fathom's own
  reader** (raw bytes + carves only). That scoping is fathom-local, not
  project-wide: MonoBehaviour serialized values are proven project-side by the
  bundle-native crate's mono-values / IL2CPP join routes (see
  `an external guide`). The 2026-11-02 Unity Mono intake batch is its
  test corpus. Recorded blocker, not a workaround target: the workstation's UnityPy
  1.25.2 typetree reader segfaults on Unity 6000 MonoBehaviour typetrees.
  Unity uGUI hierarchy census is likewise G5-bound and is not claimed from
  raw bytes.

## Ground-truth discipline

Any new format claim is proven by a diff harness against INDEPENDENT ground truth — a
hand census or a second implementation — before it is believed. Fixtures must be built
from real layouts. The SerializedFile lesson (gate correction C2): the first reader was
wrong on every real v22 file because its synthetic fixtures encoded the same wrong model
as the reader — five divergences (header size, per-type hash, dependencies, tree-blob
node form, object-row alignment), fixed only against file bytes + UnityPy source, with
fixtures rebuilt to the real layouts. A fixture that mirrors the implementation proves
nothing.

**Reload-the-artefact rule (FR-06, 2026-12-19).** Any artefact
check — pixel, coverage, or content stats for a written file —
must RELOAD the written file from disk and compute its stats
purely from the reloaded bytes. Stats computed from the producing
run's in-memory buffers are not a check of the artefact: on
Maji_Iki the part compositor's buffer stats claimed coverage
0.600 / 2,581,930 opaque px while the written PNG was all-zero in
every channel (its own on-disk stats JSON said coverage 0.0), and
a solo-mode pass had overwritten the composite (FR-07: solo /
verification passes write only to part-specific filenames, never
to composite output paths). A checker must report PASS / BLANK /
FAIL against stated expectations from the reloaded file, and a
deliberately-blank artefact is its positive control.

Two corollaries, both proven on Maji_Iki:

- **Verify the tally script before indicting the tool.** The T6 case:
  implausible nested `SexPoseData` floats were blamed on fathom's
  layout synthesis; S8 proved the cause was the extraction summary
  script's `@r4` mis-decode — fathom encodes an f32 as
  `{"@r4": "<hex>"}` where the hex is the IEEE-754 bit pattern, and
  the summary script decoded it as little-endian bytes. Under the
  proven decode, **0/1,588 keys violate any detector**. When a tally
  disagrees with the tool, verify the tally script against the
  artefact first.
- **Counts are re-derived from the artefact before use.** S5's
  translation gap was planned as 4,742 cells; firsthand
  re-derivation gave **4,744** (Sadv 1,771, LocalText 4) and the
  plan number was wrong. A plan count is a claim, not a denominator.

## Pairing and follow-on

- **Upstream:** intake (`an external guide`) produces the game trees plus a script
  census; this task produces the fathom census and extraction manifests over those trees.
- **Downstream:** lumen consumes the census at the rig seam — Cubism parameter ranges
  satisfy its ScalarParameter min/max/default requirement from census alone, and
  physics3 raw is the jiggle-parameter source. The named rig blocker is G1 (pixels via
  `extract_unity_bundle` itself); G3 is closed at census level by the geometry + draw-order
  extension above, subject to its corpus caveat. G1 remains open in `extract_unity_bundle` itself, but pixels are served
  project-side by fathom's landed `decode_unity_textures` codec (BC1/BC3 +
  uncompressed + BC7 + Crunched DXT1/DXT5, all landed 2026-12-02) — see G1 above.
- **Downstream — adaptation maps (routine, 2026-12-01).** Extraction is now a routine
  upstream to adaptation: fathom extract → per-mechanism **ADOPT / ADAPT / AVOID**
  verdicts → a **named first buildable tranche**. Pattern : Aura2
  (`records/` — RECORD.md intake/§3 screen/census,
  ADAPTATION.md: 17 verdicts and first tranche **A2-1 "Telegraphed Sequence +
  Authored Objectives"**, named, not built in that pass). When an extraction is
  commissioned to inform another title, deliver the adaptation map and the named
  tranche alongside the census, not the census alone.
- **Downstream — the creation hand-off packet.** When an extraction is
  commissioned to feed character or level *creation* (not only study), the
  run's report carries, beside the census and any adaptation map, a
  hand-off packet per subject. Every field is labelled **measured**
  (in the census/extraction output), **derived** (computed from it, method
  named), or **not extracted** (the named gap that blocks or bounds the
  creation route — G1/G3 are the standing Live2D examples). For a
  character: the part inventory the format supports (meshes/drawables,
  parts, layers, sprite regions), pivot and seam evidence, draw order
  where carried, palette/material anchors, proportion and scale
  references, and the parameter/expression/physics data R8 already
  ships as data. For a level: layout structure (rooms, tiles, bands),
  collision/blocking, entrances and spawns, camera bounds, interactive
  props, and scale references — each only where the tree actually
  carries it. The packet is a report discipline, not a new tool: it
  restates census evidence in the shape a creation skill consumes, and
  a creation pass that receives a packet with a load-bearing field
  marked *not extracted* treats that field as a blocker to name, not a
  detail to improvise.
- **Pending, do not invent:** spec writing (`fathom-spec/1`) and the R11+ rungs are the
  follow-on programme, gated on the charter adoption — the user's word. Mark them
  pending; do not design, name, or call R11 tool shapes that do not exist yet.
- **Fold-back closeout (standing gate — user ruling 2026-12-19).** An extraction
  programme does not close — and the next RE work does not start — until its yield
  is folded back into the collection: skills/tools made or adapted from what the
  extraction proved, current skills updated (new class surfaces, layout lessons,
  pins), overlapping skills folded, open fathom gaps landed or filed as scoped
  commission briefs, and a cross-project evaluation recorded in a consolidation
  manifest in the programme's home. The gate applies to every directed RE
  programme, not only game titles. First instance: Maji_Iki (manifest: the authoring machine
  `records/`).

## Pre-call checklist

- [ ] Deny config run first on this setup: both proof tools refused with rc=1 and the
      house default-deny error.
- [ ] Allow config names exactly the tools this rung needs; `target_roots` covers the
      tree, the output, and nothing wider.
- [ ] CLI rebuilt if `target/` was cleaned: `cargo build -p fathom-cli`, pinned
      `nightly-2026-09-25`, `bash -lc`.
- [ ] Output dir passes `paths::validate_output_dir`; budget headroom checked against
      `UNITY_EXTRACT_BYTES_MAX`.
- [ ] After the run: `manifest.json` present in the output dir, and every outcome —
      extracted / carved / skipped-budget / not-extracted — appears as a manifest entry.
- [ ] Every format claim in the report traces to a diff against independent ground
      truth, or is labelled unverified.
- [ ] Any G1–G5 hit is recorded as a named gap, not routed around.

## Addendum — media-discernment tools (2026-11-27)

user commission, 2026-11-27: fathom can now discern how to
hand-animate an individual media file. Two Read-class tools in
the **art provider** (`crates/fathom-art`, SPEC §9.5) — these
are media tools, NOT R11 game-extract rungs, and the "Pending,
do not invent" note above is untouched by them:

- `census_media_file` — one image file (PNG/JPEG/GIF; format
  sniffed from bytes, never the name; WebP and anything else
  refuses by name) → structured census: dimensions, sha-256,
  unique colours + mean gradient at the Sloane determination's
  standard 256 px box downscale, median-cut palette anchors,
  tonal steps (shadow/highlight), colour-zone register
  evidence. Deterministic: same bytes in, byte-identical
  envelope out.
- `discern_hand_animation` — a census envelope (or a file,
  chaining the census) → the four-state register reading
  (neutral_warm / flustered / overwhelmed / spent, or
  undetermined with the gap named), implied accent tracks
  (blink / breath / hair_strands / expression_travel /
  specular_tear, each basis measured or doctrine), the
  reproduction shading depth against the determination's G3
  family floor (≥ 12,000 colours, gradient ≥ 6.0), and the
  motion-only gaps as named unknowns. It discerns and reports;
  it generates nothing.

Landed on branch `main` @ a5f8e88
(catalog census  193 → 195), pushed byte-identical
via the Git Data API. Witness run over the Sloane banked
references + pass-1 frame:
`records/` — the
tool reproduces the determination's rich-vs-flat gap from the
files alone (references 32.7k–41.0k colours, all reading
overwhelmed; pass 1 at 2,572 colours, register undetermined).
Thresholds are the determination's own numbers, encoded once
in `crates/fathom-art/src/census.rs`; the witness set is the
calibration set  until a wider corpus re-derives
them.

## BepInEx mod layer — package census + chainloader planner (2026-12-19)

A BepInEx-modded IL2CPP title is not a plain Unity tree:
its mod layer (Doorstop config, the IL2CPP bridging
surface, the plugin set and its load order, the interop
generation state) is an artefact class of the original,
and until this landing fathom censused it as invisible —
the closure census could not reconcile what the census
never reported. Two observe-class tools (provider
`unity`, games pack) close the gap, both over the
clean-room `chainloader-core` crate folded into the
fathom workspace (`crates/chainloader-core`; its own
12/12 gate re-run in the new home):

- `census_bepinex_package` (target = the extracted
  package root): the Doorstop version and config dialect
  (target assembly, CoreCLR path), the CoreCLR corlib
  version, the 14 required bridging assemblies named
  present/missing, the native detour backend (dobby), and
  the interop state per the staleness rule (`absent` /
  `present_no_hash` / `present_with_hash`), with
  `bridging_complete` stating whether the surface is
  whole. A missing assembly is named in the census, not a
  refusal; a **Mono-target package refuses by name** (the
  preloader as Doorstop target, no `[Il2Cpp]` section) —
  this census is the IL2CPP dialect.
- `plan_bepinex_plugins` (target = the `plugins/` tree):
  `plugin.manifest` discovery, dedup by GUID with the
  highest version winning (superseded named), then the
  dependency-first load order with each plugin's declared
  dependencies. Incompatibility, a missing hard
  dependency, a too-low dependency version, and a
  dependency cycle each refuse by name — never a partial
  plan.

`census_game_tree` routes here itself: a tree carrying
`winhttp.dll` + `doorstop_config.ini` + `BepInEx/core` at
its root gets the package census in the same run, as the
manifest's `mod_layer` section and a `bepinex_mod_layer`
evidence finding, so the layer enters the evidence
bundle (pipeline Leg 4) as a reconciled class. The
standalone tools are for package-level study — a package
on its own, or a plugins tree on its own.

The mechanism reference  is SPEC §10 of the
BepInEx clean-room programme (the authoring machine
`records/`):
Doorstop/CoreCLR hosting, the Cpp2IL → Il2CppInterop
generation pipeline and its MD5 staleness rule, and the
chainloader planning semantics. The runtime bridge stays
specified-not-built there — these tools study modded
trees; nothing is loaded, patched, or executed.

Landed on branch `main`
(fathom repo): the full catalog goes 322 → **324** on
landing (composition pin re-measured at the landing);
the /opt binary still serves 322 until a deploy act.
Tool-level evals: the fathom-evals `bepinex` tranche
(be.733-shaped fixtures, the Mono-refusal and
missing-assembly adversarial legs).

## Census integrity

Filenames are data: enumeration is NUL-delimited only; a filename
never passes through an unquoted shell expansion; where a count is
a gate figure, it is reportable only after two mechanically
independent enumerations agree (the census-reconcile driver
or equivalent), and a surprising count is treated as a harness
defect until reconciliation proves otherwise.
