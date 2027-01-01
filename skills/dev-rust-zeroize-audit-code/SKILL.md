---
name: dev-rust-zeroize-audit-code
description: >-
  Audit project code that holds secrets — keys, seeds, passwords,
  tokens, session material — for zeroization failures: secrets never
  wiped, wiped only on some paths, copied to untracked locations, or
  wiped in source but eliminated by the compiler as a dead store.
  Source review alone cannot clear a wipe: a compiler-level finding
  or clearance requires compiled evidence (LLVM IR or assembly
  compared across optimisation levels). Use when auditing Rust (or
  C/C++) crypto, signing, key-handling or credential code, when
  reviewing a use of the zeroize crate, or when a secret's lifetime
  is extended, copied, or moved. Read-only audit: findings and fixes
  are reported, audited code is not modified by the audit.
compatibility: >-
  Requires cargo/rustc on Linux and a compiled target for compiler-level findings: LLVM IR or assembly compared across optimisation levels; a source-only review is reported as partial, never as a compiler-level clearance.
metadata:
  domain: research-and-evaluation
  content_label: cryptography, sensitive-data
---

# Zeroize audit — a wipe you cannot prove in the binary did not happen

One job: for every secret a project component touches, answer three
questions with evidence — is it wiped, on every path, and does the
wipe survive the compiler? The middle failure is the common one; the
last one is the dangerous one, because the source *looks* correct:
a plain `memset` (or a dropped buffer the compiler can prove is
never read again) is a dead store, and dead-store elimination is
exactly what release optimisation is for.

## Provenance

Clean-room project skill written 2026-12-18 for the skills.sh
Rust-100 evaluation (batch 4), from the concepts of the Trail of
Bits `zeroize-audit` skill (repo `trailofbits/skills`,
`plugins/zeroize-audit/skills/zeroize-audit/SKILL.md`, licence
CC-BY-SA-4.0). No source text is reproduced. Upstream ships a
50-file, 11-worker, 8-phase apparatus with its own schemas; the
project adaptation is deliberately a single-pass audit one agent or
reviewer can run and re-run — the finding classes and the
evidence standard are what carry over, re-authored here. Where an
project target grows past this pass (a whole crypto library), the
upstream skill is the reference for scaling up.

## Scope and posture

- Read-only against the audited code. The audit writes its record
  to the task/audit tree, never into the target.
- Inputs: the target tree, and a build that works — a Rust crate
  that builds on its pinned toolchain, or C/C++ with a
  `compile_commands.json`. No build, no compiler-level verdict:
  report source-level findings only and mark the audit partial.
- Secrets are identified by role, not by name alone: key material,
  seeds, nonces after use, passwords, bearer tokens, decrypted
  plaintext held for processing. Search with `rg` for the type and
  variable names the codebase actually uses, plus the usual shapes
  (`[u8; 32]`, `Vec<u8>` key buffers, `String` passwords).

## Finding classes

Report each finding under one class, with file/line and the
evidence tier that supports it (S = source, IR = LLVM IR,
A = assembly):

| Class | What it means | Minimum evidence |
|---|---|---|
| Missing wipe | A secret value's last use is followed by no wipe on any path | S |
| Partial wipe | Wipe covers fewer bytes than the secret (wrong length, one field of a struct) | S |
| Not on all paths | Wipe exists but an early return, `?`, panic path, or error branch bypasses it | S |
| Untracked copy | The secret is cloned/copied/serialised into a value nobody wipes (logs, DTOs, a second buffer) | S |
| Wipe eliminated | A correct-looking source wipe is absent at higher optimisation (dead-store elimination) | IR diff — never S alone |
| Stack/register retention | Secret bytes remain in the stack frame or are spilled after the wipe's scope | IR (Rust) / A (C/C++) |
| Wipe does not dominate exits | Control flow exists where the function exits without passing the wipe | S + control-flow read |

Two-signal rule: a finding is *confirmed* only with two independent
signals (e.g. source pattern + IR diff; IR + assembly). One signal
= *candidate*, reported as such, never silently dropped and never
upgraded in the summary.

## Procedure

1. **Inventory.** List every secret-bearing value: where it is
   created, every copy, every read, its last use, and what wipe (if
   any) follows. This table is the audit's spine; a secret not in
   the inventory is a finding about the audit, so derive the
   inventory from types and constructors, not from grepping for the
   word "key".
2. **Source pass.** For each inventoried secret, check the finding
   classes that source can settle: missing, partial, not-on-all-
   paths (walk every `return`/`?`/`panic!` between last use and
   wipe — Rust's `Drop`-based wiping, e.g. a `Zeroizing<T>` wrapper
   or a `Drop` impl that wipes, is the structural cure because it
   runs on unwind too), and untracked copies (every `clone()`,
   conversion, and format/log call touching the value).
3. **Compiler pass.** For each wipe the source pass relied on,
   verify it survives: build at the project's release optimisation
   and at `-O0`/debug, emit LLVM IR (`cargo rustc -- --emit
   llvm-ir` or the C equivalent), and diff the wipe's stores. A
   wipe present at low optimisation and gone at release is the
   *wipe eliminated* finding — quote the store counts in the
   record. Rust's `zeroize` crate (volatile writes + compiler
   fence) exists precisely to survive this; a hand-rolled wipe
   that passes this diff is acceptable, one that was never diffed
   is unverified, not safe.
4. **Retention pass.** Where the stakes justify it (long-lived
   signing keys), check the IR/assembly around the wipe for the
   secret living on in the frame: spill slots, a copy made by a
   call the compiler could not inline, struct padding copies.
5. **Report.** Per finding: class, severity (secret value ×
   exposure window), confidence (confirmed/candidate), evidence
   tier with the artifact path, and the fix shape — not the fix
   applied. Fixes are a separate, reviewed change: typical shapes
   are adopting `zeroize`/`Zeroizing`, restructuring so the wipe
   dominates all exits, removing the untracked copy at its source,
   or shrinking the secret's lifetime so less needs wiping.

## Project notes

- Signet and the project's PQ/hybrid signing work are the standing
  first targets: long-lived keys, hybrid KEM secrets, session keys.
- A secret that is logged, put in argv, or serialised into an
  artifact is not a zeroize finding — it is a disclosure finding;
  report it at full severity under the audit anyway (Tiger Style:
  no secrets in logs or argv), do not file it as a wipe nit.
- `mlock`/secure-allocator questions (swap exposure) are out of
  scope for this pass on project hosts; note them as an open
  question rather than a finding.
- Re-audit trigger: any change to a secret's type, copies, or the
  wipe site, and any toolchain/optimisation change to a crate with
  a previous *wipe eliminated* clearance — the IR diff is only as
  durable as the compiler that produced it.

## Gates

- The inventory table exists and every row ends in a disposition
  (wiped-verified / finding / not-a-secret-with-reason).
- Every *confirmed* compiler-level claim cites its IR (or assembly)
  artifact; a report whose compiler claims rest on source reading
  alone fails the gate and is re-issued as partial.
- The audit record names the toolchain and optimisation levels the
  IR was produced under.

## Outputs

- Artefact: the audit report: the secret inventory table with every row ending in a disposition (wiped-verified / finding / not-a-secret-with-reason), and each finding naming its class, its evidence, and a concrete fix shape; the audited code is not modified by the audit.
- Verification: every confirmed compiler-level claim cites its LLVM IR or assembly artefact, produced under the toolchain and optimisation levels the report names; a claim resting on source reading alone is re-issued as partial, never as a clearance.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
