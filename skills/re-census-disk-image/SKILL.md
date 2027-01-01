---
name: re-census-disk-image
description: >-
  Census a disk image read-only: hash it, read its metadata
  (EWF info / partition table), walk it read-only only (ewfmount, or
  fls/icat against offsets — never a writable mount), produce a
  filesystem census with deleted-entry flags, extract named files by
  inode to the seat with hashes, and reconcile the counts. Use when a
  raw or EWF image needs a filesystem-level census. Trigger keywords:
  disk image, sleuthkit, fls, icat, ewf, ewfmount, forensic census,
  filesystem census.
compatibility: Requires primo with sleuthkit 4.15.0-1 (fls, icat, tsk_*), libewf 20140816-1 (ewfinfo, ewfmount, ewfexport, ewfacquire), binwalk 3.1.0-2 and foremost 1.5.7-7.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Census a disk image — read-only, always

## Scope fence

- **Read-only, always.** No writes to the image, no repair, no journal replay against it.
- No writable mount, ever. `ewfmount` exposes a raw read-only view; TSK tools walk offsets without mounting.
- Carving is bounded: `foremost` only on a named unallocated region when the census explicitly asks for it.
- No encrypted-volume opening — no estate tool or workflow exists for that in this skill; an encrypted volume is a finding, not a task here.
- No live-disk acquisition of a running estate machine.

## Workflow

1. **Hash and metadata.** `sha256sum` the image. For EWF: `ewfinfo` (acquisition metadata, hashes stored in the set). For raw: partition table via `mmls` (TSK) — record offset table.
2. **Walk read-only.** EWF: `ewfmount` to a mountpoint, then TSK against the exposed raw file. Raw: `fls -o <offset>` per partition. Never mount a filesystem read-write; prefer TSK offset walking over any kernel mount.
3. **Filesystem census.** `fls -r -p` listing per partition: paths, inode numbers, deleted-entry flags (the deleted and regular entry markers as TSK reports them). Counts per partition: live, deleted, directories, unallocated inodes of note.
4. **Named-file extraction.** Extract named files by inode with `icat -o <offset> <image> <inode>` into the seat, hash each extracted file, and record inode → path → hash.
5. **Bounded carving (only if asked).** `foremost` against a named unallocated region copy; carved output is census evidence with counts, not recovered truth.
6. **Reconcile and close.** Census counts reconciled against the listing (listed = extracted + not-extracted, per class). Record image hash, tool versions, partition table, counts, extraction table.

## Failure modes

- A writable mount "just to look" — forbidden; it mutates metadata and destroys the census's standing.
- Reporting carved files as filesystem entries — carving and listing are different evidence classes and are never merged.

