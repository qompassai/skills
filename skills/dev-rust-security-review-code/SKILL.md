---
name: dev-rust-security-review-code
description: >-
  Perform a security review of project Rust code focused on the places
  Rust's guarantees stop: the safe/unsafe boundary, memory safety inside
  unsafe blocks, FFI safety, concurrency hazards, panic-induced denial of
  service in servers, and async-runtime mistakes. Produces a prioritised
  findings report where each finding names the broken invariant and a
  concrete fix; the review reports, it does not rewrite. Use when auditing
  a Rust crate, service, or library — particularly one with unsafe, FFI,
  or concurrent code. Complements security-asvs-commission-review (application-level
  OWASP review planning) and dev-rust-tiger-style-apply-tiger-style (style and contract
  discipline). Trigger keywords: rust security review, unsafe audit, FFI
  safety, panic DoS, safe/unsafe boundary.
compatibility: >-
  Requires cargo/rustc (edition 2024) and ripgrep on Linux for the unsafe census; the review covers project Rust crates only, reports findings with fixes, and never rewrites the code under review.
metadata:
  domain: research-and-evaluation
  language: rust
---

# Rust security review — auditing where the guarantees stop

One job: review Rust code for the failure classes the compiler does not
rule out. Safe Rust rules out whole categories of memory and data-race
bugs; what remains lives at the boundaries — `unsafe` blocks, FFI,
concurrency primitives used by hand, panics crossing request boundaries,
and async runtimes. This skill is the checklist and procedure for those
boundaries, written for project code (edition 2024, Tiger Style, pinned
dependencies).

Provenance: concepts adapted clean-room from the scope description of
Trail of Bits' `rust-review` skill as listed on skills.sh (fetched
2026-12-18). No source text copied; see PROVENANCE.md in this directory.

## Scope decisions first

1. Name the review surface: crate(s), the `unsafe` census
   (`rg -n 'unsafe' --type rust`), FFI entry points, and any
   network-facing request paths. A review without a named surface is
   not a review.
2. Out of scope by default, routed elsewhere: secrets/key memory
   hygiene (zeroization) — a separate dedicated audit; application-level
   OWASP/ASVS posture — `security-asvs-commission-review`; style/idiom findings —
   `dev-rust-tiger-style-apply-tiger-style`. Kernel-mode Rust without a userspace
   allocator: coverage is incomplete, findings are advisory only.

## The six passes

1. **Safe/unsafe boundary.** Every `unsafe` block must carry a safety
   comment stating the invariant the caller upholds. Flag: unsafe with
   no stated invariant; safe APIs whose soundness depends on an
   undocumented caller obligation; `unsafe` that could be safe code
   with a bounded refactor.
2. **Memory safety inside unsafe.** Raw-pointer arithmetic without
   bounds reasoning, alignment assumptions on untrusted bytes,
   uninitialised memory (`MaybeUninit` misuse), lifetime extension via
   transmute or pointer casts, and `unsafe impl Send/Sync` without a
   written justification.
3. **FFI safety.** Every `extern` boundary: who validates lengths,
   nullability, and ownership on each side; panics must never unwind
   across an FFI boundary (`catch_unwind` or abort discipline at the
   seam); C strings and buffers converted through checked constructors,
   never assumed.
4. **Concurrency hazards.** Lock ordering stated and consistent;
   no lock held across an `.await`; shared mutable state behind the
   narrowest primitive that works; `unsafe impl Send/Sync` findings
   from pass 2 cross-checked here.
5. **Panic-induced DoS.** On server/request paths, any reachable
   `unwrap`/`expect`/indexing/`panic!` on attacker-influenced input is
   a finding. Library code returns typed errors (project core/surface
   error discipline); panics are for violated internal invariants only.
6. **Async-runtime mistakes.** Blocking calls on async executors,
   unbounded channels and spawn loops (unbounded work is a Tiger Style
   violation as well as a DoS surface), cancellation-unsafe state
   mutations, and mutex guards alive across await points.

## Procedure

1. Census: `unsafe` sites, FFI signatures, panic sites on request
   paths, channel/spawn sites. Record counts before reading code.
2. Run the six passes in order; each finding gets: location, the
   invariant broken, a concrete triggering input or interleaving where
   one exists, and a concrete fix. Findings without a mechanism are
   opinions — label them advisory.
3. Deduplicate and prioritise: soundness (memory safety, data races)
   first, then DoS, then hardening.
4. Report only. Rewrites happen only when the user asks, through the
   normal pass/gate path; review feedback is received under
   `review-receive` discipline.

## Pitfalls

- **Reviewing safe code as if it were C.** Safe Rust findings must name
  a real mechanism (logic, DoS, boundary), not memory-safety boilerplate.
- **Treating `unsafe` count as the verdict.** Ten justified, documented
  unsafe blocks are healthier than one unjustified one.
- **Missing the panic surface.** In project services the most common
  remotely-triggerable finding is an `unwrap` on request data, not an
  exotic unsafe bug.
- **Zeroization creep.** Key-memory hygiene is a separate audit;
  folding it in dilutes both.

## Gate list

- Census counts (unsafe / FFI / panic-on-path / spawn sites) recorded
  in the review report.
- Every finding cites file + line, the broken invariant, and a fix.
- Soundness findings reproduced or mechanism-argued; unargued ones
  labelled advisory.
- Report states scope exclusions explicitly (zeroization, ASVS,
  style) rather than implying full coverage.

## Outputs

- Artefact: the prioritised findings report: each finding names the broken invariant, its location at the safe/unsafe, FFI, concurrency or panic boundary, and a concrete fix; the review reports, it does not rewrite.
- Verification: the unsafe census and pass evidence behind each finding (rg census output and the reproduced or inspected code path); a finding with no named invariant or no evidence is reported as a suspicion, never as a break.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
