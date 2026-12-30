---
name: extract-unity-rijndael-bundle-store
description: >-
  Recover a Unity IL2CPP title whose AssetBundle store is shipped as
  extensionless hash-named files encrypted with Rijndael-256-CBC-PKCS7
  under a runtime-assembled key: census the IL2CPP crypto surface for the
  cipher class and its const fields, read the key-assembly method's ISIL
  to learn the concatenation, extract the serialized MonoBehaviour fields
  that complete the key/IV from resources.assets, decrypt every bundle,
  verify the UnityFS magic on every file, then census and extract all
  object classes (audio, textures, sprites, animation clips,
  MonoBehaviours, TextAssets) from the decrypted store. Use when a Unity
  game's StreamingAssets holds an opaque hash-named bundle store, when
  fathom's census_il2cpp_crypto names a RijndaelManaged cipher class, or
  when a protected-bundle title needs full extraction rather than a
  header census. Trigger keywords: Rijndael-256, encrypted bundle store,
  game_bin, runtime-assembled key, UnityFS verify, bundle decryption.
metadata:
  origin_lane: pixelart-sinisistar-2-20261220
---

# Extract a Unity Rijndael-256 encrypted bundle store

Proven on SiNiSistar 2 (Unity 2022.3.62f2 IL2CPP, 2026-12-06 lane,
re-run and extended 2026-12-20): 3,146 / 3,146 bundles decrypted, every
file UnityFS-verified, zero failures. The project Rust implementation
lives in fathom's `crates/fathom-crypto` (branch
`pax/fathom-rijndael-bundle-20261220`, commit `30f0d09`, tests 4/4
including the known-vector control below).

## The shape to recognise

- `StreamingAssets/` (often a subfolder like `game_bin/`) holds many
  extensionless hash-named files of similar size; every file opens with
  the same first ciphertext block.
- The metadata slice contains a cipher utility class holding a
  `RijndaelManaged` plus short const string fields (a partial key and a
  partial IV — 15 and 16 chars in the proven case).
- `RijndaelManaged` with KeySize = BlockSize = 256 is **Rijndael-256,
  not AES**: AES libraries will silently fail or produce garbage. You
  need a true Rijndael implementation with the 256-bit block path.

## Procedure

1. **Census first.** Run fathom `census_il2cpp_crypto` against the
   il2cpp index JSON (it takes the index, not the DLL — a DLL target is
   refused). Record the cipher class and its const fields verbatim.
2. **Read the assembly method's ISIL** (Cpp2IL). In the proven case
   `Util.get_aesManaged` gave KeySize 256 / BlockSize 256 / CBC / PKCS7,
   and `Util.Update()` showed the key and IV are built as
   `unique.field + CONST_SUFFIX`, where `unique` is a component found by
   the GameObject path `"Manager/unique"`.
3. **Extract the serialized fields.** Find that component's
   MonoBehaviour in `resources.assets` (expand the loose
   MonoBehaviours), read its raw serialized string fields, and
   concatenate field + suffix into a 32-byte key and a 32-byte IV
   (UTF-8 bytes). Lengths must total exactly 32 each — if they do not,
   the concatenation order or the field pair is wrong; re-read the ISIL.
4. **Positive control before bulk work.** Decrypt the first bundle and
   require a clean `UnityFS\0` header with the expected Unity version.
   Cross-check a pure implementation against AES-256 on the 128-bit
   block path (Rijndael reduces to AES there), and reproduce one full
   file byte-identically with a second implementation before trusting
   the bulk run. In the 2026-12-06 lane the first Rust port had a wrong
   GF generator (×2 instead of ×3): the known-vector control caught it
   (sbox[3] = 0x7c, expected 0x7b). Never skip the control.
5. **Bulk decrypt** into the seat only — originals are never modified.
   Verify **every** output starts with `UnityFS`; report n/n, never a
   sample.
6. **Reconcile the bundle table.** The store usually carries an
   encrypted name-table TextAsset (same cipher; in the proven case an
   Odin-serialized UTF-16LE JSON) mapping virtual paths to bundle
   names. Distinct bundle names + the manifest bundle must reconcile
   exactly with the on-disk file count.
7. **Census and extract every class** from the decrypted bundles
   (UnityPy per-bundle isolation): GameObject/Transform/MonoBehaviour
   counts, Texture2D and Sprite to PNG, AnimationClip typetrees to
   JSON, AudioClip samples to WAV (this is the step the original lane
   deferred — headers only is NOT extracted), TextAssets, and
   ScriptableObject records. Per-class manifests carry
   path_id/name/bytes/sha256 per object.
8. **Audio provenance flag.** Sweep AudioClip names for stock-library
   prefixes (the proven case: 218 `ESM_` clips) and record the flag in
   the closure census; filename provenance is not a credits surface,
   but it rides the record.

## Failure modes

- Decryption "works" but headers are garbage → you used AES-256
  (128-bit block) instead of Rijndael-256, or the key halves are in
  the wrong order.
- PKCS7 unpad eats real bytes → the store may include one manifest
  bundle that is NOT encrypted the same way; count it separately
  instead of forcing it through.
- Typetree reads of game MonoBehaviours fail → expected: bundle
  MonoBehaviours need assembly-derived typetrees; fall back to raw
  serialized bytes + the Cpp2IL dummy-DLL route, and name the residual
  honestly in the closure census.

## Gates

- n/n bundles UnityFS-verified (3,146/3,146 in the proven case).
- Bundle-table reconciliation closes exactly.
- Known-vector test: the Rust port must reproduce the reference
  ciphertext byte-for-byte (`fathom-crypto` test
  `known_vector_matches_reference_ciphertext`).
