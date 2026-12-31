---
name: dev-nix-testing-write-tests
description: >-
  Write tests for Nix code at the level that can falsify each claim: flake
  checks for builds, evaluation tests for pure expressions, instantiation
  tests across systems, and NixOS VM tests for module behaviour, in the
  estate's half-validation / half-adversarial split. Use when adding or
  completing a test suite for a flake, lib functions, derivations, or
  NixOS/Home Manager modules, or when a suite passes but proves only that
  the flake parses. Trigger keywords: nix flake check, eval test,
  runTests, nix-instantiate, nixosTest, VM test, checks.
license: MIT
compatibility: >
  Requires Nix with flakes; evaluation and instantiation tests need only nix-instantiate, while NixOS VM tests additionally need the nixosTest infrastructure (virtualisation on the host). Each claim is tested at its own level — a mechanism the host cannot run is reported untested, never substituted with a parse check.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Nix testing — checks, eval tests, instantiation and VM tests

One job: test Nix code at the level where its behaviour actually
lives — pure expressions by evaluation, derivations by
instantiation and build, whole modules by VM test — so a green
suite means the flake does what it claims, not merely that it
parses. Nix has no single test framework; this skill assigns each
kind of claim to the mechanism that can actually falsify it.

## The four mechanisms

- **Flake checks** (`checks`) — derivations run by
  `nix flake check`: build tests, `runCommand` assertion scripts,
  formatter/lint checks. A check that cannot fail is not a check:
  every check script ends by touching `$out` only after its
  assertions pass.
- **Evaluation tests** — pure functions tested by evaluating them:
  `nix eval --json .#lib.<fn>` against known inputs, or an
  expression-level test set (a list of `{ name; expr; expected; }`
  compared with `==`, in the shape nixpkgs' `lib.runTests` uses)
  wired as a check that fails when any case disagrees. Evaluation
  tests force the values they claim — producing an attrset proves
  nothing about its fields (laziness), so assert with
  `builtins.deepSeq` over bounded values where the contract needs
  the fields, not just the shape.
- **Instantiation tests** — `nix-instantiate --eval --strict` and
  `.drvPath` reads prove a derivation graph instantiates for every
  declared system without paying for full builds; a per-system
  matrix case belongs here before it belongs in CI-class builds.
- **VM tests** (`nixosTest`-style, where they fit) — a module's
  real claim is about a running system (service starts, port
  answers, activation succeeds), so the test boots the machine
  definition and asserts through its test script. VM tests are
  the heavy end: use them for module behaviour, never as a
  substitute for cheap eval tests of the same claim, and run them
  under the estate's heavy-compute discipline on primo.

## The estate split — half validation, half adversarial

Every suite is half validation, half adversarial, by count of
intent:

- **Validation** — the contract holds: the function returns the
  specified value for blessed inputs; the package builds; the
  module's default configuration activates; each declared system
  instantiates.
- **Adversarial** — the contract is attacked: malformed attrsets
  (missing required field, unknown field, wrong type), absent vs
  `null` vs `false` vs `[]` vs `{}` confusion, boundary sizes at
  a named bound and one past it, an input that should be rejected
  returning `{ ok = false; error = ...; }` instead of evaluating
  clean, evaluation of a flake with a drifted pin or a hand-edited
  lock, a derivation whose builder tries to write outside its
  output or reach the network under the sandbox. An expected
  failure is a passing adversarial test only when it fails in the
  specified way — an unhandled trace is a defect, not a rejection.

## Procedure

1. **Name the claims first**, each at its cheapest falsifying
   level: pure logic → eval test; graph shape → instantiation;
   build behaviour → flake check; running-system behaviour → VM
   test. Write the seam list down before writing tests.
2. **Write validation and adversarial cases in pairs** — a cycle
   that lands a validation case owes its adversarial counterpart
   before the work is called done.
3. **Wire everything into `checks`** so `nix flake check` runs
   the whole suite; VM tests are wired as their own check only
   where the target repo accepts their cost, otherwise named as
   a separate bounded command in the record.
4. **Keep tests deterministic and offline**: fixed inputs, pinned
   fetchers with hashes, no network under the sandbox, no
   dependence on wall-clock or host state.
5. **Report gate numbers**: cases run, cases passed, split
   counted (validation n / adversarial n), per mechanism.

## Gate

- `nix flake check --no-write-lock-file` — every check green.
- The eval-test check reports its case count; a count of zero is
  a failed gate, not a pass.
- `nix-instantiate --eval --strict` over the instantiation cases
  for every declared system.
- VM tests, where used: the named `nix build .#checks.<system>.<name>`
  (or the repo's VM-test attribute) passes, run under the primo
  heavy broker when on primo.
- `nix fmt -- --check flake.nix`, `statix check .`,
  `deadnix --fail .` — clean.

## Pitfalls

- **Parse-as-test** — `nix flake metadata` succeeding proves the
  flake parses, nothing more. Catch: every claim has a case that
  can fail.
- **Lazy false greens** — an eval test that builds an attrset but
  never forces the field it claims. Catch: `deepSeq` over the
  bounded value under test, or compare the forced field directly.
- **Tautological expectations** — the expected value recomputed by
  the same expression under test. Catch: expectations are
  literals or worked examples from an independent source.
- **All-happy-path suites** — validation only. Catch: the split
  is counted in the gate report; an unbalanced suite is half done.
- **VM test for an eval claim** — booting a machine to test a pure
  function wastes the heavy slot and slows the loop. Catch: the
  cheapest falsifying level, named in step 1.

## Guardrails

- Preconditions: a flake, lib, derivation, or module to specify, and the mechanism for each claim's level available on the host
- Forbidden: signing off a suite that only proves the flake parses; testing a pure expression by building it, or a module's behaviour by evaluating it; substituting a parse check for a VM test the host cannot run and reporting it as covered
- Stop conditions: a mechanism cannot run on this host (for example VM tests without virtualisation) — report that level untested rather than downgrading the claim
- Owner-escalation acts: changing which level a claim class is tested at estate-wide — that is a standards decision for the Owner

## Outputs

- Artefacts: the checks, eval tests, instantiation tests, and VM tests, and the suite's run report
- Homes: the flake's checks output; test files in the tree under work
- Formats: the estate split — half validation, half adversarial, by count of intent — with each claim at the level that can falsify it
- Verification: nix flake check run and reported per mechanism, with counts; levels not run are named as not run
- Failure output: the failing check named with its output; a suite that never ran is reported as never run, not as slow
