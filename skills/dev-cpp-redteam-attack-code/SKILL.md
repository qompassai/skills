---
name: dev-cpp-redteam-attack-code
description: >-
  Red-team the owner's own C++ code: build the threat model for memory-safety
  and undefined-behaviour attack surfaces (bounds, lifetime, integer, race,
  parser, and deserialisation flaws), write libFuzzer harnesses, and run ASan,
  UBSan, and MSan evidence discipline where every finding carries a minimised
  reproducer and a regression test. Composes the estate security engagement
  family. Use only on the owner's own code under authorised work. Trigger
  keywords: C++ red team, libFuzzer, fuzz harness, memory safety audit, UB
  hunting, attack own code.
license: MIT
compatibility: Requires the Owner's own C++ code (or a target under a named engagement authorisation recorded before probing), a Clang toolchain with libFuzzer (AFL++ as the named alternative), ASan/UBSan sanitizer presets (TSan where threads are in scope, MSan only where the whole chain is instrumented), and CTest.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C++ red team — attack your own code before someone else does

One job: find the memory-safety and undefined-behaviour flaws
in the OWNER'S OWN C++ code, with evidence that survives
scrutiny — a minimised reproducer, the sanitizer report, and a
regression test for every confirmed finding. Sheepdog posture:
attack your own flock's fences. This skill is bounded to the
owner's own code and authorised engagements; it composes the
estate engagement family — `security-engagement-govern-run`
for engagement bounds, `security-source-first-audit-run` for
audit order, `security-wstg-run-checklist` and
`security-asvs-commission-review` where a service surface is in
scope — and `dev-cpp-tiger-style-apply-tiger-style` for the
standard findings are judged against. It does not replace any
of them.

## Bounds

- Own code, or code the owner has named in an authorised
  engagement. Nothing else. If ownership or authorisation is
  unclear, stop and name the gap — that is the engagement
  family's rule and this skill inherits it.
- Findings are reported, never exploited beyond the proof the
  finding needs: a crash, a sanitizer report, a wrong result.
  No persistence, no exfiltration, no third-party targets.

## Threat model first

Before any harness, write the attack surface down:

- **Inputs an attacker controls:** files, network bytes, IPC,
  environment, command line, deserialised state — each with its
  parser or reader named.
- **Lifetime surface:** raw pointers and references that can
  outlive their object, `string_view`/`span` into containers
  that can reallocate, iterators held across mutation, callbacks
  and captures that extend lifetimes silently.
- **Bounds surface:** unchecked indexing, C arrays and
  `strcpy`-class functions, size arithmetic that can overflow
  before an allocation, casts that narrow or change sign.
- **UB surface:** signed overflow, uninitialised reads, strict
  aliasing violations, data races on shared state, invalid
  shifts, null dereference on error paths.
- **Trust boundaries:** anywhere data crosses from a less
  trusted layer into the domain — the exact functions where
  validation must already have happened.

The threat model is a file in the engagement record, and every
harness and finding traces back to a line in it.

## The work

1. **Static pass first:** clang-tidy (bugprone, cert,
   clang-analyzer checks) and a source read of the named attack
   surface, following the source-first audit order. Static
   findings are hypotheses, not findings.
2. **Sanitizer builds:** ASan+UBSan preset over the existing
   test suite (`dev-cpp-testing-write-tests` owns the preset
   discipline); TSan where threads are in scope; MSan only
   where the whole chain is instrumented. Every report is
   triaged: true flaw, test bug, or false positive — with the
   reason recorded.
3. **Fuzz the parsers and readers:** a libFuzzer harness per
   attacker-controlled input (`-fsanitize=fuzzer,address,undefined`),
   a seed corpus from real valid inputs, dictionary tokens where
   the format has magic values, and a bounded run with the time
   and corpus size stated. AFL++ is the alternative where a
   persistent-mode harness fits better; the discipline is the
   same. Crashes are minimised (`-minimize_crash` or manual
   reduction) before they are reported.
4. **Attack the invariants by hand:** the adversarial cases
   fuzzers reach slowly — size fields that disagree with
   payload length, nested structures past the recursion bound,
   integer pairs whose product overflows, state machines driven
   out of order. These become ordinary tests, not just fuzz
   seeds.
5. **Confirm and convert:** a finding counts when it reproduces
   on the unmodified code. Every confirmed finding leaves three
   artefacts: the minimised reproducer, the sanitizer or crash
   report, and a regression test in the normal suite that fails
   before the fix and passes after. Fixing is the owning skill's
   work (test-first, `dev-cpp-tdd-drive-development`); this
   skill proves the hole and proves it closed on re-run.

## Evidence discipline

- Gate numbers or it didn't happen: fuzz runs state duration,
  executions, corpus size, and coverage edge count where the
  tool reports it; sanitizer runs state the preset and the test
  count.
- A clean run is reported as exactly that — what was run, for
  how long, over what surface — never as "the code is safe".
- Unreproduced crashes and flaky findings are recorded as
  unconfirmed, with what was tried. They are never silently
  dropped and never promoted to findings.

## Gate

- Threat model file exists and every harness/finding traces to
  it.
- `ctest --preset asan-ubsan --output-on-failure` run and its
  result reported (TSan preset too, where threading is in
  scope).
- Each fuzz target: bounded run completed with run statistics
  recorded; every crash minimised and triaged.
- Every confirmed finding has reproducer + report + regression
  test, and the regression test is observed failing on the
  pre-fix code.

## Pitfalls

- **Fuzzing without a threat model** — cycles spent on inputs
  no attacker controls while the real parser goes unharnessed.
- **Reporting static warnings as findings** — a hypothesis is
  not a hole; confirm by reproduction or label it unconfirmed.
- **The victory lap** — calling code "secure" after a clean
  run. Catch: report scope and duration, not absolutes.
- **Fixing inside the red-team pass** — a quiet fix destroys
  the before/after evidence. Catch: prove, record, then fix
  test-first as separate work.
- **Scope drift to third-party code** — dependencies get
  version-and-advisory checks, not attack work, unless the
  engagement names them.

## Guardrails

- Preconditions: the threat model is written first — attacker-controlled inputs, lifetime, bounds, UB surfaces, trust boundaries — and scope and authorisation are on record before the first probe; every harness and finding traces to a threat-model line.
- Forbidden: any part of this skill against third-party systems beyond version-and-advisory checks; reporting a static warning or an unreproduced crash as a finding; exploiting a finding beyond the proof it needs (no persistence, no exfiltration); fixing inside the red-team pass, which destroys the before/after evidence.
- Stop conditions: the target drifts outside the recorded scope, ownership or authorisation is unclear, or a crash cannot be reproduced on the unmodified code — the work stops at that boundary and the item is recorded unconfirmed, never promoted.
- Owner-escalation acts: extending scope to a neighbouring target or dependency, and accepting a confirmed finding as a known risk instead of fixing it, are the Owner's acts; confirmed findings are fixed test-first as separate work under dev-cpp-tdd-drive-development.

## Outputs

- Artefacts: the engagement evidence set: the threat-model file, the static pass, per-target fuzz campaign numbers (duration, executions, corpus size, coverage edges where reported), and each confirmed finding as minimised reproducer + sanitizer report + regression test.
- Homes: the engagement record in the calling lane's record home; regression tests committed in the target's normal suite.
- Formats: libFuzzer harnesses per attacker-controlled input with seed corpora from real valid inputs; findings carry the sanitizer report and the minimised reproducer.
- Verification: the Gate: the threat model exists and traces, the asan-ubsan CTest preset run is reported (TSan too where threading is in scope), every fuzz target's bounded run statistics are recorded with crashes minimised and triaged, and every confirmed finding's regression test is observed failing on the pre-fix code.
- Failure output: the surface or campaign leg that could not run named with its cause, and unconfirmed items listed as unconfirmed — never a clean bill stated as 'the code is safe'.
