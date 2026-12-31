---
name: game-re-recover-password-encrypted-scenario
description: >-
  Recover a Unity IL2CPP game's password-encrypted scenario/data layer
  (the FrankenCode.Uti.Cryp pattern: Decrypt(src, pw, out) with
  GK(pw, ksize, out k, out iv, bsize) deriving key+IV from a password).
  Order of work: exhaust static transforms first and record them; read
  the GK/Decrypt construction from the native rung (RVAs from the
  metadata slice) or observe the password at runtime in the isolated
  seat; then run the bounded derivation-family harness
  (PBKDF2/PBKDF1/raw-hash x AES-CBC/ECB x stream/zero/prefix IV) over a
  seat-built wordlist (slice string literals, holding text, save/config
  bytes as candidate salts). Recovered keys stay seat-held: reports carry
  only a SHA-256 fingerprint of the password, never the password or key.
  Use when a title's text/data files are uniformly obfuscated and the
  slice names a password-derived Cryp type. Proven instrument:
  yusha-prototype lane 2026-12-20, harness self-test PASS (414 combos).
compatibility: Requires the isolated seat for any runtime observation (corpus binaries run only there), the IL2CPP metadata slice and native rung for the GK/Decrypt construction, and a seat-built wordlist; recovered keys never leave the seat.
metadata:
---

# Recovering a password-encrypted scenario layer (IL2CPP)

1. **Census first.** Count the obfuscated files, confirm uniformity
   (same transform across files), and record the Cryp type's exact
   method signatures from the IL2CPP metadata slice.
2. **Static families first, recorded.** Single-byte XOR, additive
   mod-128/256, affine mod-256, nibble-swap, reversal, 7-bit rotations.
   A failure here is evidence, not a dead end: it points at real crypto.
3. **Read the construction.** Decompile `Decrypt`/`GK` at their slice
   RVAs (native rung) before brute force: the derivation family, salt,
   and iteration count are usually visible in the GK body and shrink the
   search by orders of magnitude. If the metadata is managed-stripped
   for that observable, runtime observation in the isolated seat
   (breakpoint on the Decrypt entry, read the password argument) is the
   named fallback — corpus binaries run only in the seat, for this
   named gap.
4. **Bounded harness.** `cryp_attack.py` (fathom home candidate):
   PBKDF2-HMAC-{SHA1,SHA256,SHA512} and PBKDF1-{SHA1,MD5} at bounded
   iteration sets, raw-hash streams, salts = none / password / supplied
   hex (candidate blobs and save files from the holding), AES-128/192/256
   in CBC/ECB with stream, zero, or ciphertext-prefix IV. Score on
   PKCS#7 validity + UTF-8/UTF-16 printability; log combos tried.
5. **Key custody.** The password and derived key/IV never leave the
   seat: no report, commit, or chat carries them. Reports name the
   derivation family, combo count, hit count, and the password's
   SHA-256 fingerprint only.
6. **Re-run dependent screens.** Decrypted text can carry evidence
   other screens were missing (e.g. §3 age evidence); re-run them and
   write the new verdict beside the old one, never over it.

## Guardrails

- Preconditions: the obfuscated files are censused and confirmed uniform, and the Cryp type's exact method signatures are recorded from the metadata slice before any derivation is attempted.
- Forbidden: carrying the password or any derived key/IV in a report, commit, or chat (reports carry the SHA-256 fingerprint only); running corpus binaries anywhere but the isolated seat; unbounded derivation — the harness's families, iteration sets, and wordlist are bounded and logged.
- Stop conditions: static families and the GK construction both read and the bounded harness exhausted with no hit — stop and record the combo count; do not widen the search on your own authority.
- user-escalation: any use of decrypted content beyond the RE screens it feeds, and any widening of the derivation search, are the user's acts.

## Outputs

- Artefacts: the derivation record — families and combo count tried, hit count, the derivation family that hit, and the password's SHA-256 fingerprint. The password and derived key/IV are never an output.
- Homes: the record in the title's lane record on the study side; the recovered key stays seat-held only.
- Formats: the fingerprint as a SHA-256 hex string; counts as plain numbers in the record.
- Verification: the harness self-test (414 combos, PASS at instrument proving) and the hit's own check — PKCS#7 validity plus UTF-8/UTF-16 printability of the decrypted sample.
- Failure output: an exhausted-harness record naming every family tried and the combo total, with the dependent screens' verdicts left standing beside it.