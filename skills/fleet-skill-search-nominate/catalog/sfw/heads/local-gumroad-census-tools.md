---
name: "game-re-census-gumroad-containers"
description: "Pure-Rust structural censuses for the three container formats the extraction programme meets in third-party/asset-pack material: .blend (incl. gzip-compressed), binary FBX (all field-width generations), and .unitypackage. Use when triaging a .blend, .fbx, or .unitypackage before deciding which extraction rung opens it — counts and structure only, no Blender, no FBX SDK, no Unity, payloads never parsed."
metadata:
  evidence:
    strength: firsthand
    supporting-families: 1
    maturity: new
  content_label: sfw
---


# Gumroad Census Tools — .blend / FBX / .unitypackage structure

Built 2026-12-08 (record: `~/workspace/gumroad-extraction-assist-20261208/RECORD.md`)
from the Gumroad extraction-assist review: the fleet could not inventory
these containers without heavyweight runtimes (fathom's blend census needs
a configured Blender on primo; FBX had no reader at all; .unitypackage had
only a lane-seat Python script). These three zero-/near-zero-dependency
Rust tools close that triage gap on any host.

## Tools (homes of record)

| Tool | Home | Deps | Reads |
|---|---|---|---|
| `blend-census` | `~/workspace/gumroad-extraction-assist-20261208/tools/blend-census/` | flate2 + ruzstd | .blend header (version, pointer size, endianness), BHead block inventory by code, SDNA schema (names/types/structs) + per-struct instance totals (Object, Mesh, Bone, FCurve, …), ID-block counts (objects/meshes/armatures/actions/shape keys/images…). Both header generations are read: the legacy 12-byte header (Blender ≤ 4.5) and the 17-byte format-version-1 header (Blender 5.0+, 32-byte LargeBHead8 block heads). Compressed .blend (Blender "Compress File") is detected and decompressed in-process: gzip (≤ 2.x) and zstd (3.0+; multi-frame streams with skippable frames included). |
| `fbx-census` | `~/workspace/gumroad-extraction-assist-20261208/tools/fbx-census/` | none | Binary FBX v<7500 (32-bit records) and ≥7500 (64-bit): full node-name inventory + counts of the direct children of `Objects` (= FBX object classes: Model, Geometry, Deformer, Material, AnimationStack/Curve, Pose…). Properties are walked by recorded lengths, never interpreted. |
| `unitypackage-census` | `~/workspace/gumroad-extraction-assist-20261208/tools/unitypackage-census/` | flate2 + tar | .unitypackage GUID-dir inventory joined to pathnames: asset counts + payload bytes by extension, mechanism classes (fbx/anim/controller/prefab/asset/mat/unity…), folder/orphan/meta/preview counts, sample pathnames per class. Nothing extracted to disk; asset payloads never parsed. |


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-census-gumroad-containers/SKILL.md (~1370 est. tokens)
