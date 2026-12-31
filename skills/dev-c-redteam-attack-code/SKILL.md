---
name: dev-c-redteam-attack-code
description: >-
  Red-team the Owner's own C code: map the memory-safety
  attack surface (input-boundary parsers, size arithmetic,
  lifetime/ownership, format strings, resource exhaustion), run
  a static pass, fuzz top surfaces with libFuzzer/AFL-class
  harnesses under ASan/UBSan, confirm every crash by reproduction
  on a plain sanitizer build, and report findings as sanitizer
  evidence with measured campaign numbers. Authorised own-code
  work only. Use when adversarially testing, fuzzing, or auditing
  C you own. Trigger keywords: C red team, fuzzing, libFuzzer,
  AFL, memory safety audit, attack surface.
license: MIT
compatibility: Requires the Owner's own code (or a target under a named engagement authorisation recorded before probing), a Clang toolchain with libFuzzer/AFL-class fuzzing, and ASan/UBSan builds of the target on the engagement host.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C red team — attacking your own C code before someone else does

One job: adversarially test the Owner's own C code — map its
memory-safety attack surface, build fuzzing harnesses against it,
and produce sanitizer-backed evidence of what breaks and what
holds. Sheepdog posture: attack your own flock's fences. This
skill composes the engagement family (`security-engagement-govern-run`
for authorisation and scope, `security-source-first-audit-run` for
source-led review, `security-wstg-run-checklist` /
`security-asvs-commission-review` where the target is a service)
and the code standard `dev-c-tiger-style-apply-tiger-style`; it
carries the C-specific threat model and harness craft.

## Bounds

Authorised work only: the Owner's own code and systems, or a
target under a named engagement authorisation. Scope, target,
and stop conditions are recorded before the first probe. Nothing
here runs against third-party systems; a target without an
authorisation on record is out of scope, full stop.

## Threat model — the C attack surface

Work the surface in this order; the fuller table is in
[references/threat-model.md](references/threat-model.md).

1. **Memory safety at input boundaries:** every place external
   bytes enter — parsers, file formats, network messages, command
   lines, environment — is a candidate overflow, over-read,
   use-after-free, double-free, or uninitialised-read site.
2. **Integer and size arithmetic:** length fields, count × size
   multiplications, signed/unsigned conversions, and truncation
   that turn a large input into a small allocation with a large
   copy behind it.
3. **Lifetime and ownership:** error paths that free early or
   twice, callbacks that outlive their context, shared buffers
   mutated across threads without a stated discipline.
4. **Format and injection surfaces:** format strings fed by
   input, shell or path construction from unvalidated fields,
   deserialisation of trusted-looking local files.
5. **Resource exhaustion:** unbounded allocation, recursion, or
   loop work driven by an input-controlled count — the named
   `*_MAX` bounds are the claims to falsify.

## Method

1. **Census the surface.** List entry points and the parsers
   behind them; rank by attacker control over bytes and length.
2. **Static pass.** clang-tidy / Clang Static Analyzer plus a
   source-first audit read of the top-ranked parsers; findings
   become candidate weaknesses, not verdicts.
3. **Fuzz the top surfaces.** A libFuzzer harness (or AFL-class
   persistent harness) per parser entry point: the harness feeds
   bytes through the real entry function, built with
   `-fsanitize=fuzzer,address,undefined`. Seed with legitimate
   fixtures, add boundary-shaped seeds (max, max+1, truncated),
   run bounded campaigns with a stated time/iteration budget and
   a corpus directory kept as evidence.
4. **Confirm by reproduction.** Every crash is minimised and
   re-run against a plain ASan/UBSan build: a finding counts
   when it reproduces outside the fuzzer, with the sanitizer
   report captured. Investigate-and-reproduce first — no fix
   recommendation from a stack trace alone.
5. **Report as evidence.** Per finding: the input (or its hash
   and corpus path), the sanitizer report, the confirmed cause
   at mechanism level, the affected bound or contract, and the
   severity in the target's own terms. Non-findings are reported
   with their campaign budgets — "held under N iterations" is a
   measured claim; "looks safe" is not.

## Gate

- Scope and authorisation recorded before probing starts.
- `clang --target` fuzzer builds compile clean; each harness
  runs its seed corpus through ctest or a smoke run with zero
  sanitizer reports before the campaign starts.
- Campaign results reported as numbers: iterations, corpus size,
  unique crashes, each crash reproduced (or explicitly not) on
  the ASan/UBSan build.
- Every confirmed finding has a minimised reproducer committed
  as a regression test under `dev-c-testing-write-tests`' shape
  before the cell closes.

## Pitfalls

- **Fuzzing without sanitizers** — silent corruption passes as
  a clean run. Catch: fuzzer,address,undefined is the build,
  not an option.
- **A crash reported as a vulnerability without reproduction** —
  fuzzer-environment artefacts exist. Catch: the plain-build
  reproduction rule in step 4.
- **Harness that bypasses the real entry point** — fuzzing a
  helper proves the helper. Catch: harness calls the same entry
  the application calls, validation included.
- **Scope drift mid-campaign** — a neighbouring binary is not
  in scope because it shares a parser. Catch: the recorded
  scope; new targets get their own authorisation line.

## Guardrails

- Preconditions: scope, target, and stop conditions are recorded before the first probe, and the engagement authorisation is on record — a target without one is out of scope, full stop.
- Forbidden: running any part of this skill against third-party systems; reporting a fuzzer crash as a vulnerability without reproduction on a plain sanitizer build; fuzzing a helper instead of the real entry point, validation included.
- Stop conditions: the target drifts outside the recorded scope mid-campaign, or a crash cannot be reproduced — the campaign stops at that boundary; the unreproduced crash is reported as such, never as a finding.
- Owner-escalation acts: extending scope to a neighbouring target, and accepting a confirmed finding as a known risk instead of fixing it, are the Owner's acts; new targets get their own authorisation line.

## Outputs

- Artefacts: the engagement report of record: the attack-surface map, the static pass, campaign numbers (iterations, corpus size, unique crashes), and each confirmed finding as sanitizer evidence with a minimised reproducer.
- Homes: the calling lane's record; reproducers committed as regression tests in the target's suite under dev-c-testing-write-tests' shape.
- Formats: findings carry the sanitizer report and the reproducer; campaign results are reported as measured numbers, never adjectives.
- Verification: the Gate: scope and authorisation recorded first, harness seed corpora clean under sanitizers before the campaign, and every confirmed crash reproduced (or explicitly not) on the ASan/UBSan build.
- Failure output: the surface or campaign leg that could not run named with its cause — never a clean bill for an unfuzzed surface.
