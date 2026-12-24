---
name: fleet-verified-move-apply
description: >-
  The project's safe tree-move and governed-banking discipline:
  move or copy a tree only through verified-move (manifest
  written first, destination verified against it before the
  source is removed, foreign destination content is a hard
  stop, failed runs quarantine by rename and are never
  unlinked), and complete any act that designates content as
  governed — KEEP, evidence-of-record, reference-of-record,
  sole-copy, preservation store, never-touch — with a banked
  survival copy under bank-at-designation: dual-enumeration
  SHA-256 manifest, bank verified AGREE by whole-tree re-hash,
  bank set read-only, governed-registry entry filed. Use when
  moving a tree whose loss would matter, when a task record
  designates content as governed, when writing a brief with a
  designation scope, or when restoring from a bank. Trigger
  keywords: verified-move, verified move, bank-at-designation,
  governed bank, preservation bank, governed registry,
  quarantine rename, manifest-first move.
---

# Verified move + bank-at-designation — moving and keeping trees without losing them

Two disciplines, one principle: **a tree's contents are
enumerated and hashed before anything happens to them, and no
step trusts a step that came before it.**

Born from losses, both of them. verified-move was built after
a re-home sweep's failure-recovery step recursively removed a
destination home whose contents the acting run had never
enumerated, destroying a landed, verified part (move-safety
records: the authoring machine `records/`). Bank-at-designation was built
after the vanish-trend census found governed designations
whose trees were simply gone — in every case the governed tree
was the only copy, and the designation had never been backed
by a bank (design: the authoring machine
`records/`; R1
record: the authoring machine
`records/`,
PRESENT `a72357f1…`).

## verified-move — the only sanctioned tree move

Tool: the authoring machine `~/bin/verified-move` (deployed
byte-identical as the module the workstation
`~/data`). Plain `mv` /
`cp -r` / `rsync` is for scratch whose loss costs nothing; any
tree whose loss would matter moves through this tool.

- **Manifest first.** The run manifest is written before any
  byte is copied. If it isn't in the manifest, it isn't in the
  move — and can't be lost by it.
- **Destination invariant.** The tool refuses to create into,
  overwrite, or clean a destination containing anything that
  does not exactly match the current run's own manifest. A
  pre-existing destination with foreign or differing content
  is a hard stop, named — never a cleanup opportunity.
- **Verify, then remove.** The source is removed only after
  the destination verifies against the manifest, and the
  destination manifest is re-checked immediately before that
  removal. Two-phase form: `copy` (source kept) then
  `finish --manifest` (verify + remove source) when the phases
  need to straddle other work.
- **Quarantine, never unlink.** A failed run's partial
  destination is renamed aside under a run-id with its
  manifest — recoverable, inspectable. Purging a quarantine is
  a separate explicit act (`purge --confirm <run-id>`), never
  part of a move. Symlinks are preserved as symlinks, never
  materialised (the venv `lib64 -> lib` case is a named
  regression fixture).
- Exit codes carry the verdict: 0 ok · 2 REFUSED (invariant /
  precondition — nothing touched) · 3 VERIFY-FAILED (source
  byte-intact, partial destination quarantined) · 4 usage/IO.

## Bank-at-designation — a designation is not a copy

Any act that designates content as governed — KEEP,
GOVERNED-KEEP, KEEP-AS-REFERENCE, evidence-of-record,
reference-of-record, sole-copy, preservation store, input of
record, outputs , never-touch — is **not complete**
until the bank below is done and cited in the designating
record. A claim is not a copy; the registry entry is not the
bank.

1. **Manifest.** Whole-tree SHA-256 manifest of the designated
   tree, from **two independent NUL-delimited enumerations
   reconciled before hashing** (the census standard — one
   enumeration is an anecdote).
2. **Bank.** Copy into the preservation home for the content's
   machine/filesystem: bulk2 content → the workstation
   `~/data`; other the workstation content → the workstation
   `~/.local/share/preservation/`; the authoring machine smalls → the authoring machine
   `~/preservation-bank/`. **Regular copy only —
   never a reflink, never a symlink**. The method is recorded
   per bank as `copy`.
3. **Verify.** Re-hash the bank whole-tree against the
   manifest. AGREE is required; a bank that does not verify is
   not a bank — re-bank it, never patch it.
4. **Freeze.** Set the bank read-only (files 0444 / dirs 0555).
   Proven at R1 by adversarial test: `rm` on banked files in
   both the workstation bank homes → Permission denied, files intact.
5. **Register.** File the entry in the workstation
   `~/.local/share//governed.json` carrying: the
   designating record's path, its seal state, the exact
   designation line, and the designation strength (sealed
   close / sealed interim / unsealed verdict). **A citation is
   not a verification** — the entry records the seal state it
   actually checked.

Originals are never modified, moved, or re-permissioned by
banking; banks are copies. Pass briefs enforce this forward:
`brief_check` fails a brief that declares a designation scope
without the `[BLOCK: BANK-AT-DESIGNATION]` citation (bank path
+ manifest sha256 + registry citation) — battery 
51/0 at wiring.

**Scale  (R1, 2026-12-16):** 102 banks,
1,088,198,385,018 B, 1,320,313 files — every bank verified
AGREE by whole-tree re-hash before being set read-only. The
same run censused the cost of the old way: 31 designated trees
already missing, among them a GOVERNED-KEEP eval tree of
13,081,195,448 B emptied unrecorded. That census is why the
rule exists.

## Failure handling, both disciplines

- A failed move quarantines; a failed bank is re-banked. In
  neither discipline is anything unlinked to "clean up" a
  failure — the partial artefact is the evidence of what
  happened (evidence-hold rule: corruption and crossed state
  are preserved by rename into a named hold path, never
  deleted).
- A restoration from a bank is itself a verified-move out of
  the bank, verified against the bank's manifest — the bank
  stays frozen; you copy from it, you never thaw it in place.
- Removals are a different act under a different discipline
  (removal preflight + user ruling). This skill covers
  moves and banks; it authorises no removal.

## Skill-trust

Record the outcome at pass close via
`~/bin/skill-trust.py record` (self-reported unless
independently gated).
