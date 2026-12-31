---
name: dev-rust-redteam-attack-code
description: >-
  Red-team the Owner's own Rust code adversarially: build the threat
  model, then attack the places Rust's guarantees stop — unsafe
  blocks, FFI boundaries, deserialization of untrusted input, panic
  surfaces in servers, and the cargo supply chain. Composes
  dev-rust-security-review-code, dev-rust-cargo-fuzz-fuzz-crates,
  dev-rust-cargo-fuzz-write-harnesses,
  dev-rust-constant-time-audit-code, and
  dev-rust-zeroize-audit-code, under the security-* engagement
  family. Use when adversarially testing, fuzzing, or attacking an
  estate Rust crate, service, or library before an adversary does.
  Trigger keywords: red team Rust, attack Rust code, fuzz target,
  unsafe audit, supply chain audit, cargo audit, cargo deny,
  adversarial testing.
license: MIT
compatibility: >-
  Requires cargo/rustc on Linux with cargo audit / cargo deny and fuzz tooling available; targets are the Owner's own estate crates only, worked in an isolated seat, with every attack reproduced before it is reported.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Rust red team — attack your own code first

One job: find how the Owner's own Rust breaks under attack, with
reproduced evidence, before someone else does. Sheepdog posture:
the flock is the estate's Rust; the fences are its unsafe blocks,
its parsers, its panic paths, and its dependency tree.

Bounds: this skill is for the Owner's own code and systems, or
systems under a written engagement run through the `security-*`
family (`security-engagement-govern-run`,
`security-redteam-hackerone-run`). It does not target third-party
systems. Every finding is an artefact: input, command, output.

## Procedure

1. **Scope and threat model.** Name the target crate/service, its
   trust boundaries, and who controls each input. Rank surfaces by
   failure cost. The detailed surface table is in
   `references/threat-model.md`.
2. **Static pass — where the guarantees stop.** Run
   `dev-rust-security-review-code` over the target: every `unsafe`
   block and its stated invariant, every FFI signature and who
   validates lengths and lifetimes across it, every
   `unwrap`/`expect`/index/panic-capable call reachable from
   untrusted input in a server path, and integer arithmetic on
   attacker-influenced values.
3. **Fuzz the attacker-shaped inputs.** Compose
   `dev-rust-cargo-fuzz-write-harnesses` to write bounded
   `fuzz_target!` harnesses for parsers, decoders, and
   deserializers, then `dev-rust-cargo-fuzz-fuzz-crates` to run
   bounded campaigns (pinned nightly, AddressSanitizer on for
   unsafe-bearing code). Every crash artifact is triaged to a
   reproduced, minimised regression test before it is called a
   finding, and stays a regression test after the fix.
4. **Deserialization attacks specifically.** Feed truncated,
   oversized, deeply nested, duplicate-key, and type-confused
   inputs to every serde/bincode/manual decoder of untrusted data.
   Check for unbounded allocation, recursion depth, and panic —
   a decoder that panics on bad input is a denial of service in
   any server that calls it.
5. **Secrets under pressure.** Where the target handles keys,
   tokens, or credentials, run `dev-rust-zeroize-audit-code`
   (wiped on every path? compiler evidence, not source reading
   alone) and, for cryptographic code,
   `dev-rust-constant-time-audit-code` (secret-dependent branches,
   early-exit comparisons, secret-indexed lookups, checked against
   the emitted assembly).
6. **Supply chain.** `cargo audit` for known-vulnerable
   dependencies and `cargo deny` for licences, bans, duplicate
   versions, and unvetted sources. Check `Cargo.lock` is committed
   and builds use `--locked`; check build scripts and proc macros
   in the tree — they run as the builder, so an unreviewed one is
   code execution at build time.
7. **Report.** Findings are prioritised, each naming the broken
   invariant, the reproducing input or command, the observed
   result, and a concrete fix. The review reports; the fix lands
   separately, test-first (`dev-rust-tdd-drive-development`), with
   the reproducer as the RED test.

## Evidence discipline

- No finding without a reproduction: a crash artifact, a failing
  test, a command and its output, or an assembly excerpt.
- Gate numbers cite their run artefact; a campaign that found
  nothing reports its duration, corpus size, and exec count —
  "no crashes in N execs", never "secure".
- Severity follows demonstrated impact (memory unsafety,
  secret disclosure, remote panic/DoS, build-time execution),
  not worst-case speculation.

## Dynamic tool loading

Default surface: cargo, cargo audit, cargo deny, and the composed
review skills. cargo-fuzz and its nightly/ASan toolchain load when
a fuzzing surface is in scope; the constant-time and zeroize
audits load only when the target handles secrets or crypto.

## Gate

- `cargo audit` — run, output recorded (findings triaged, not
  silently accepted).
- `cargo deny check` — where a `deny.toml` exists; otherwise its
  absence is itself a recorded finding for a shipped crate.
- Each fuzz campaign: bounded run completed, artifacts triaged,
  every confirmed crash reduced to a regression test that fails
  before the fix (`cargo test --locked` shows it).
- Findings report exists with a reproduction per finding.

Heavy campaigns run on primo under the heavy broker (cargo/test
class, declared peak 12 GiB).

## Pitfalls

- **Reviewing only safe code** — safe Rust is where the bugs are
  rarest. Catch: start at `unsafe`, FFI, and parsers.
- **A fuzz crash called fixed without a regression test** — it
  will be back. Catch: reproducer becomes a permanent test.
- **Treating a panic as cosmetic** — in a server, an
  attacker-reachable panic is a DoS finding.
- **Source-only zeroize clearance** — the compiler can eliminate
  the wipe. Catch: compiled evidence per the zeroize skill.
- **Unaudited build scripts and proc macros** — build-time code
  execution hiding in the dependency tree. Catch: step 6 names
  them explicitly.

## Outputs

- Artefact: the red-team report for the Owner's own crate: threat model, each attack reproduced with its evidence, and the disposition per finding, recorded in the engagement record.
- Verification: the reproduced attack output (fuzz crash, audit finding, or panic trace) per claim, re-run after any fix; a finding with no reproduction is reported as a suspicion, never as a break.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
