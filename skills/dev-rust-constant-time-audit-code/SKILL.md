---
name: dev-rust-constant-time-audit-code
description: >-
  Audit Rust cryptographic code for timing side channels the static way:
  build the code, inspect the emitted assembly for variable-time
  instructions and secret-dependent control flow, then triage every flagged
  operation by whether a secret actually reaches it. Covers secret-dependent
  branches, early-exit comparisons, division/modulo on secret data,
  secret-indexed table lookups, and the constant-time replacements
  (subtle-style ct comparisons, branchless selection, fixed-time arithmetic).
  Use when implementing or reviewing a signature, encryption, KEM, key
  derivation, MAC verification, or password-hash comparison routine in Rust,
  or when a reviewer asks whether a crypto path is constant-time. Trigger
  keywords: constant-time, timing side channel, secret-dependent branch,
  subtle, ct_eq, dudect, variable-time division.
---

# Constant-Time Analysis — timing side channels in Rust crypto

One job: before any project cryptographic code is called done, prove that
its running time does not depend on its secrets — not by measuring wall
clock on a noisy machine, but by reading what the compiler actually
emitted and reasoning about which flagged operations a secret can reach.

This matters here because the project does real cryptography: signet's
hybrid X25519 + ML-KEM-768 work, the PQC benchmarking line, and every
MAC/token/password comparison in project services. A comparison that
early-exits on the first differing byte is a remote timing oracle; a
division by a secret value is variable-time on most CPUs. Both compile
cleanly and pass functional tests. Only this audit catches them.

## The core method

Compilation is mechanical; triage is the work.

1. **Name the secrets.** List every value whose disclosure breaks the
   scheme: private keys, shared secrets, MAC tags being verified,
   password hashes, nonces in AEAD misuse-sensitive paths. An operation
   is only a finding if a named secret flows into it.
2. **Build release, keep the assembly.** `cargo rustc --release --
   --emit asm` (or `cargo asm` / `objdump -d` on the built artefact).
   Check more than one configuration when the crate is built more than
   one way (opt level and target CPU both change what is emitted; a
   branch the source hides can reappear after inlining, and vice versa).
3. **Scan the assembly for the variable-time classes** (below).
4. **Triage each hit:** does a named secret reach this instruction —
   as an operand, as the condition of the branch guarding it, or as an
   index into the table it loads from? No secret reach, no finding;
   record the reasoning either way.
5. **Fix at the source level**, then re-emit and re-check: a
   "constant-time" source pattern the compiler optimises back into a
   branch is not fixed.

## The variable-time classes

- **Secret-dependent branches.** A conditional jump whose condition is
  derived from a secret selects different instruction streams — and
  different instruction-cache and branch-predictor state. Includes
  branches the compiler introduced (e.g. from `match` on secret data,
  or auto-vectorisation guards).
- **Early-exit comparisons.** Comparing secrets with `==` on slices,
  `memcmp`-style loops, or `str` equality returns at the first
  difference; the response time leaks the length of the matching
  prefix. Any equality check where one side is a MAC, tag, hash of a
  password, or shared secret is suspect until proven branchless.
- **Division and modulo on secret data.** Integer `div`/`rem` timing
  depends on operand values on many microarchitectures. A secret
  divisor or dividend is a finding even inside otherwise straight-line
  code.
- **Secret-indexed memory access.** A table lookup indexed by secret
  bits (classic in software AES S-boxes) leaks through cache timing.
  Prefer bitsliced or arithmetic formulations, or a vetted crate that
  documents its approach.
- **Variable-length operations on secrets.** Loops whose trip count a
  secret controls (leading-zero counting, big-integer routines that
  skip zero limbs) leak magnitude information.

## Constant-time replacements (Rust)

- **Comparisons:** use a constant-time equality (`subtle::ConstantTimeEq`
  / `ct_eq`, or the comparison provided by the crypto crate in use)
  for every secret comparison. Never `==` on secret byte strings.
- **Selection:** replace `if secret { a } else { b }` with a
  constant-time conditional select (`subtle::ConditionallySelectable`,
  or mask arithmetic on integers) when both arms are cheap and pure.
- **Arithmetic:** where division by a secret is unavoidable, restructure
  to a fixed-time algorithm or a vetted big-integer implementation that
  documents constant-time behaviour for the operation in question; do
  not hand-roll a "probably fine" loop.
- **No secret-dependent memory indexing** in new code; where a table is
  algorithmically required, that is a stop-and-review point, not a
  detail.
- Pull these primitives from the crate the project already pins for the
  scheme; do not add a new crypto dependency for one comparison.

## Bounds and limits

- **Static only.** This audit reads emitted code; it does not measure
  runtime timing distributions, and it cannot see microarchitectural
  channels (cache state from *other* code, speculative execution).
  Statistical timing measurement (dudect-style) is a separate technique
  and a separate commission — do not present this audit as a substitute
  for it, or vice versa.
- **The analyser has no data-flow analysis.** Flagged-instruction lists
  (from any tool) are candidates, not findings; the secret-reach triage
  in step 4 is what makes a finding, and it is done by reading the code.
- **Scope is cryptographic code.** Ordinary application code whose
  timing varies with public input is out of scope; do not spray
  constant-time rewrites across a codebase that handles no secrets.

## Gate

A crypto change passes this gate when the record shows: the named
secret list, the configurations whose assembly was inspected, every
flagged operation with its triage verdict (secret-reaching or not, and
why), and — for each fixed finding — the re-emitted assembly showing
the variable-time pattern gone. "Used the ct crate" without the
assembly check is not a pass: the compiler is the final author of the
timing behaviour.
