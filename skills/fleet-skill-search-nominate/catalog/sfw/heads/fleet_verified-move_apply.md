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
  survival copy under E-22 bank-at-designation: dual-enumeration
  SHA-256 manifest, bank verified AGREE by whole-tree re-hash,
  bank set read-only, governed-registry entry filed. Use when
  moving a tree whose loss would matter, when a lane record
  designates content as governed, when writing a brief with a
  designation scope, or when restoring from a bank. Trigger
  keywords: verified-move, verified move, bank-at-designation,
  E-22, governed bank, preservation bank, governed registry,
  quarantine rename, manifest-first move.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: vanish-r1-bank-at-designation-20261216
  content_label: sfw
---


# Verified move + bank-at-designation — moving and keeping trees without losing them

Two disciplines, one principle: **a tree's contents are
enumerated and hashed before anything happens to them, and no
step trusts a step that came before it.**

Born from losses, both of them. verified-move was built after
a re-home sweep's failure-recovery step recursively removed a
destination home whose contents the acting run had never
enumerated, destroying a landed, verified part (move-safety
record: hatch `~/workspace/re-home-sweep-20261215/RECORD.md`;
tool record: hatch `~/workspace/move-safety-20261215/RECORD.md`,
PRESENT `4e14ecc2…`). Bank-at-designation (E-22) was built
after the vanish-trend census found governed designations
whose trees were simply gone — in every case the governed tree
was the only copy, and the designation had never been backed
by a bank (design: hatch
`~/workspace/vanish-trend-solution-20261216/DESIGN.md`; R1
record: hatch
`~/workspace/vanish-r1-bank-at-designation-20261216/RECORD.md`,
PRESENT `a72357f1…`).

## verified-move — the only sanctioned tree move

Tool: hatch `~/workspace/bin/verified-move` (deployed
byte-identical as the module primo
`/mnt/bulk2/re-homes/_meta/verified_move.py`). Plain `mv` /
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


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-verified-move-apply/SKILL.md (~1780 est. tokens)
