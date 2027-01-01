---
name: dev-lua-testmore-write-tests
description: >-
  Write and run Diver's second Lua test framework: lua-TestMore
  TAP scripts (.t files) in the testmore tree, run with prove
  directly on the tree, split half validation, half adversarial.
  Covers the TestMore idiom (plan, ok/is/is_deeply/diag), the
  harness-* naming and per-file self-locating package.path shape,
  reading TAP output and prove's failure summary, and the
  separation contract with busted: the two frameworks never share
  assertion globals, no busted idiom in .t files, no TestMore
  idiom in _spec.lua files. Names the known gap plainly: the
  test-lua runner cited by Diver's .busted header does not exist
  on primo, so this skill teaches the direct prove invocation
  and never presents the missing wrapper as a working command.
  Use when writing, extending, or running TestMore/TAP tests for
  the Diver config or another estate tree that carries a
  testmore tree. Trigger keywords: TestMore, TAP, prove,
  .t files, lua-TestMore, testmore tree, harness-*.
compatibility: >
  Requires prove at primo /usr/bin/core_perl/prove — TAP::Harness 3.52 / Perl 5.44, verified 2026-12-31; not on the default PATH, and no prove binary exists directly under /usr/bin. Also requires the system lua, primo /usr/bin/lua (Lua 5.5.1), with lua-TestMore installed for it, and a tree carrying .t scripts in its testmore folder; the primo Diver config is the worked example. The .t scripts are not executable, so prove is always given --exec lua; a bare prove run executes nothing.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# Lua TestMore — the TAP idiom

One job: tests in Diver's second framework that actually run
under `prove` and report TAP verdicts. Diver carries two Lua
test frameworks on purpose, and its `.busted` header states the
contract: busted runs `describe`/`it` specifications in the
tests tree's busted folder; lua-TestMore TAP scripts live in
the testmore folder; **the two frameworks stay separate and
never share assertion globals.** The busted side belongs to
`dev-lua-testing-write-tests` and
`dev-lua-tdd-drive-development`; this skill is the TestMore
side only, and it must not become a third skill teaching both.

## The missing runner, named first

Diver's `.busted` header says the TestMore scripts run via
`prove`, citing a test-lua script in the config's scripts
directory as the route. Verified on primo (2026-12-31, and
again at this skill's authoring): **that test-lua script does
not exist** — the scripts directory carries the run-specs
shell script (the busted runner) and no TestMore wrapper. So:

- Never teach, cite, or invoke the test-lua wrapper as a
  working command. It is a known Diver gap, flagged here, not
  a route.
- Recreating it is a Diver act under Diver's own change
  discipline (live config first, Owner validation, then
  mirror), commissioned separately if at all — never smuggled
  into a skill-authoring task.
- The route this skill teaches is the direct `prove`
  invocation below, which needs nothing that is absent.

## The working invocation (verified on primo, 2026-12-31)

From the config root — the primo worked example is
~/.config/nvim :

```sh
/usr/bin/core_perl/prove --exec lua ~/.config/nvim/tests/testmore/
```

- `prove` on primo is /usr/bin/core_perl/prove
  (TAP::Harness 3.52, Perl 5.44). No prove binary sits
  directly under /usr/bin and plain `prove` is not on the
  default PATH — a skill or script that assumes either
  teaches a command that fails.
- `--exec lua` is load-bearing: the `.t` files are mode 0644,
  not executable, so prove's default exec route runs nothing.
  A bare prove run over the tree reports "No subtests run /
  No plan found in TAP output" for every file — that is a
  harness failure, not a test failure, and it is reported as
  such, never as a red suite.
- The interpreter is the system `lua` (Lua 5.5.1 on primo),
  because lua-TestMore is installed for it: the module file
  /usr/share/lua/5.5/Test/More.lua . The `.t` shebang is
  `#!/usr/bin/env lua` for the same reason. Do not substitute
  the lua5.1 busted interpreter: Test.More is not installed
  for it, and mixing the two frameworks' interpreters breaks
  the separation contract in practice as well as in name.
- Useful prove flags: `-v` for the full TAP stream when a
  failure needs its diagnostics, `--timer` when a script is
  suspected slow, and a single file path in place of the tree
  path when iterating on one script.

## Writing a .t script

The estate shape, from the three shipped scripts
(harness-events.t, harness-policy.t, harness-types.t — the
harness-* naming is the tree's convention for scripts that
specify the ai.harness modules):

- The file opens with a comment header naming the module
  under test and its split ("TAP specs for ai.harness.events:
  envelope shape, sequencing, filtering. 4 validation + 4
  adversarial. Standalone lua-TestMore; no busted, no
  network."). The header's counts are part of the contract:
  the plan must match them.
- The script locates itself and extends `package.path` from
  its own path (via `debug.getinfo(1, 'S').source`), so it
  runs from any working directory. The root it computes must
  land on the tree that actually holds the modules under
  test — verify by running the script, not by reading the
  arithmetic: a root one level short resolves to a lua folder
  inside the tests tree that does not hold the modules, and
  every `require` fails before the plan prints. State of
  record at authoring: the three shipped harness scripts
  carry exactly this defect — their computed root lands on
  the tests tree's lua folder, not the config root's lua
  tree — so the shipped tree does not currently run green
  under the invocation above. That is a Diver defect to
  report through Diver's discipline, not a state to teach
  around or silently fix from a skill lane. New scripts use
  the verified-correct root; the gate below is what proves
  it.
- Host globals the module expects are stubbed minimally and
  explicitly before the require (the shipped scripts stub
  `_G.vim.uv.hrtime`); a stub is part of the fixture and is
  named in the header when it shapes the verdict.
- `local tm = require('Test.More')`, then `tm.plan(N)` with N
  equal to the exact assertion count. Assertions are TestMore
  idiom only: `tm.ok(cond, name)`, `tm.is(got, want, name)`,
  `tm.is_deeply(got, want, name)`, `tm.like(str, pattern,
  name)`, and `tm.diag(...)` for diagnostics that help a
  failure read. Every assertion carries a name that states
  the contract, in the shipped style ("append returns an
  event with seq 1", "envelope carries schema/run/kind/
  source/redacted/ts").
- No busted idiom crosses the line: no `describe`/`it`, no
  luassert chains, no busted helpers or globals. No TestMore
  idiom crosses back into `_spec.lua` files either.

## The estate split: half validation, half adversarial

Same discipline as the busted side, expressed in TAP: each
script's plan is half validation (the contract holds —
envelope shape, sequence increments, documented defaults) and
half adversarial (the contract is attacked — invalid
transitions rejected, wrong-type and boundary inputs refused,
malformed state named as an error rather than absorbed). The
shipped headers state the counts per file (4+4, 5+5); a new
script states its own counts in its header and the plan
number proves them. A script that is all validation is half
done, whatever its TAP verdict says.

## Reading the result

- prove's summary is the verdict of record: files run, tests
  run, and the per-file failure block (exit status, failed
  count, parse errors). Quote those numbers; never reduce a
  run to "passed".
- "No plan found in TAP output" with zero tests run means the
  script never produced TAP — wrong interpreter, missing
  Test.More, a require failure, or the exec route above. Read
  the script's own stderr (run the single file with `-v`, or
  run `lua <file>` directly to see the Lua error) and report
  the harness cause; do not report a test verdict.
- A plan mismatch (planned N, ran M) is a failed script even
  when every executed assertion reads `ok` — the split counts
  in the header are how the next reader knows which half went
  missing.

## Dynamic tool loading

Default surface: `prove` at its verified primo path and the
system `lua`. Nothing else loads by default. The busted CLI,
the sharded spec harness, and the editor load only under
their own skills — never as a way to "also run" the TAP tree.

## Gate

- The direct prove invocation above, run from the config
  root, exits 0, with prove's summary counts reported
  (files, tests) — and, while the shipped scripts carry the
  root defect named above, the honest gate result is that
  failure, reported with its cause, until Diver's own
  discipline fixes the scripts.
- A deliberately broken assertion in a scratch copy of one
  script makes that file fail in prove's summary while the
  others still run: the harness is proven live, not assumed.
- A new script changes prove's test count by exactly its
  plan number.

## Pitfalls

- **The wrapper that isn't there** — following the `.busted`
  header to the test-lua script and stalling, or worse,
  inventing the wrapper inside a test task. Catch: the
  wrapper is absent; the direct prove route is the skill.
- **Bare prove** — no `--exec lua`, non-executable scripts,
  zero tests run, and a "failure" recorded against tests
  that never executed. Catch: zero-tests-run is a harness
  report, never a suite verdict.
- **The wrong interpreter** — running `.t` files under
  lua5.1 because that is the busted interpreter; Test.More
  is not installed there. Catch: the system lua (5.5) is
  this tree's interpreter of record.
- **Framework bleed** — luassert in a `.t` file, or a
  TestMore plan inside a `_spec.lua`. Catch: the separation
  contract is Diver's own rule, stated in `.busted`; a file
  that mixes idioms is rejected at review.
- **The unverified root** — copying a shipped script's
  package.path arithmetic into a new script without running
  it, inheriting the one-level-short root. Catch: every new
  script's first gate is its own green run.

## Guardrails

- Preconditions: a tree carrying a testmore folder (or a module to specify in that idiom), prove at its verified path, and the system lua with lua-TestMore installed
- Forbidden: presenting the test-lua wrapper as a working command; editing Diver's live config or its shipped .t scripts from a skill lane; mixing busted and TestMore idioms or assertion globals in one file; reporting a zero-tests-run prove invocation as a test verdict
- Stop conditions: prove or Test.More is unavailable for the system interpreter, or a script produces no TAP — report the harness cause and stop; never substitute the busted suite's verdict for the TAP tree's
- Owner-escalation acts: recreating the test-lua wrapper or changing Diver's two-framework arrangement — Diver acts under Diver's change discipline, with Owner validation

## Outputs

- Artefacts: the .t scripts and the prove run report
- Homes: the testmore folder of the target tree (the primo Diver config's testmore folder is the worked example), named harness-<module>.t after the shipped convention
- Formats: standalone lua-TestMore scripts with a stated validation/adversarial split in the header and an exact tm.plan count
- Verification: the direct prove invocation above, reported with prove's summary counts (files, tests, failures)
- Failure output: prove's per-file failure block plus the script's own error output; a tree that never produced TAP is reported as never run, not as failing tests
