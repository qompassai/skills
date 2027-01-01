---
name: windows-bitlocker-verify-escrow
description: >-
  Verify BitLocker status and recovery-key escrow for a named
  Windows device — status and escrow verification ONLY, under the
  estate's G-18 bound: report volume/protection status and the
  recovery-password protector's KeyProtectorId locally, then confirm
  a matching key ID exists in the Intune console recovery-key list
  (stopping at the key-ID column) or via the Microsoft Graph metadata
  route at the BitlockerKey.ReadBasic.All scope ceiling. Never
  retrieves, displays, transmits or stores any recovery-key value.
  Use when a device's encryption-and-escrow state must be confirmed.
  Trigger keywords: bitlocker, verify escrow, recovery key escrow,
  Get-BitLockerVolume, KeyProtectorId, BitlockerKey.ReadBasic.All.
compatibility: "Requires a named Windows device (local PowerShell: Get-BitLockerVolume / manage-bde) and/or access to the Intune console or Microsoft Graph with at most BitlockerKey.ReadBasic.All. Authored from the public Microsoft surface and estate census/grill records; employer SOP material is cited by hatch path as evidence only and is never copied into this skill."
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Verify BitLocker status + recovery-key escrow (G-18 bound)

## The bound — read first, it governs every step

- **Status and escrow verification ONLY. Never key serving.** This skill confirms that a recovery key *exists and is escrowed* and that its key ID matches the local protector ID. It never retrieves, displays, transmits, or stores a recovery key's **value**, in whole or in part — not in the skill's outputs, records, logs, chat, or any file.
- The Graph scope ceiling is `BitlockerKey.ReadBasic.All` (key metadata/IDs, no key material). `BitlockerKey.Read.All` is **never** requested by this skill.
- The console route stops at the recovery-key list and its **key-ID column**. Any "show key" action is out of scope.
- Keys are never cached, exported, or transcribed. No escrow *action* (`BackupToAAD-*` or equivalent) is performed — escrow repair is an administrator act on the device, named as an exit.
- The Graph *cmdlet* route for recovery keys is UNVERIFIED in the estate's record and is **not** a step in this skill until a lane verifies it.

## Workflow

1. **Local status (named device only).** `Get-BitLockerVolume` (or `manage-bde -status`): record MountPoint, VolumeStatus, ProtectionStatus, EncryptionPercentage, and — from the key protectors — the recovery-password protector's **KeyProtectorId only**. No other protector material is read or recorded.
2. **Escrow verification, route of record first — Intune console.** Devices → the named device → Monitor → Recovery keys: confirm an entry exists whose **key ID matches** the local KeyProtectorId. Existence + ID match is the whole deliverable. Stop at the list; do not open any key.
3. **Escrow verification, alternate — Graph metadata route.** the Graph recoveryKeys collection (informationProtection/bitlocker) under `BitlockerKey.ReadBasic.All` only: list key metadata for the device and confirm a matching key ID. If the session's scope is broader than ReadBasic, do not use this route — fall back to the console route or report unverifiable.
4. **Verdict, one line per device.** `encrypted-and-escrowed` / `encrypted-not-escrowed` / `not-encrypted` / `unverifiable-with-reason`. The record carries: device name, volume status fields, protector ID, escrowed key ID, verdict. **Nothing else.**

## Evidence note

The practised route this codifies is evidenced in estate records cited by path only: hatch:~/workspace/sop-conversion-20261222/windows-laptop-provisioning.md (employer SOP material — hatch-only, evidence only, never copied) and hatch:~/workspace/intui-to-bacchetta-20261229/STEP0-INTUI-CENSUS.md §3.13 and the STEP1-GRILL.md G-18 ruling in the same hatch folder (the bound itself).

