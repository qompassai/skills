---
name: dev-lua-testing-write-tests
description: >-
  Write Lua tests in the estate busted idiom: specs run under the
  lua5.1 busted CLI (never through an editor's embedded runner),
  sharded per spec file with per-shard logs, and split half
  validation, half adversarial. Covers spec layout mirroring the
  modules under test, describe/it structure, assertions and spies,
  boundary and malformed-input cases, sandbox and host-boundary
  doubles, and the gate commands that prove a suite ran. Use when
  writing, extending, or reviewing Lua tests for applications,
  plugins, or libraries. Trigger keywords: busted, Lua tests, spec
  files, describe it, lua5.1 busted CLI, test shard, adversarial
  tests.
compatibility: >
  Requires the lua5.1 busted CLI (~/.luarocks/bin/busted) with a .busted config at the project root, specs under a spec directory mirroring the module tree, and the per-file sharded harness shape (per-shard logs and summary, silence kill, per-shard cap). Busted is never run through an editor's embedded Lua runner.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Lua testing — the busted idiom

One job: Lua test suites that actually run, prove the contract,
and attack it — in that order. The estate's runner shape is fixed
and was earned the hard way: specs run under the **lua5.1
`busted` CLI** (~/.luarocks/bin/busted, `.busted` at the
project root). Never run busted through Neovim's embedded Lua
(`nvim --headless -c "lua require('busted.runner')"`): busted is
not an editor module, the require fails, and a headless editor
whose startup command errors does not exit — the failure
masquerades as a slow run and burns the whole timeout. The
standing harness shape (the Diver spec harness is the worked
example) shards the suite **per spec file**, with per-shard logs
and a summary, a silence kill and a per-shard cap, so one hung
spec can never take the suite's verdict with it.

## Layout and structure

- Specs live in the spec directory, mirroring the module tree:
  each module file in the project's lua tree is specified by
  the spec file named for it in that directory (the store
  module by the store spec file).
  The `_spec.lua` suffix is what busted discovers; a test file
  without it is a test that never runs.
- `.busted` at the root names the default task: the spec root,
  the Lua interpreter of record, and the output handler. The
  interpreter named there is the project's declared runtime —
  LuaJIT-class projects run specs under `lua5.1`, 5.4 projects
  under their `lua`, and the two are never silently mixed.
- Structure is `describe` / `it` / `before_each` / `after_each`:
  one behaviour per `it`, names that state the contract
  (`it("rejects an empty name", ...)`), setup in `before_each`
  so every case starts from the same known state, and teardown
  that restores anything global the case touched (a stubbed host
  function, a replaced `os.getenv`, a temp directory).
- Assertions state expectations, not mechanics: `assert.are.equal`,
  `assert.is_nil` plus an error match on the `err` return,
  `assert.has_error` only where an assert-level contract is the
  documented behaviour. Error returns are asserted as values —
  the code or kind field of a typed error table — not by matching
  prose substrings that a wording change would break.

## The estate split: half validation, half adversarial

Every behaviour's spec set is built in two halves, and a suite
that is all validation is half done:

- **Validation half** — the contract holds for legitimate input:
  the documented happy paths, each public function's normal
  return shape, round-trips through the store boundary, config
  defaults applied as documented.
- **Adversarial half** — the contract is attacked: empty, nil,
  and wrong-type arguments; strings at and past every named size
  bound; tables with hostile keys and metatables that lie
  (`__tostring`, `__eq`, `__len` with side effects); malformed
  persisted data (truncated, wrong schema version, embedded NULs);
  the failure path of every external dependency — the file that
  vanishes mid-read, the host API that returns `nil, err`, the
  store that is read-only. Bounds are tested, not trusted: a
  named limit gets a case at the limit and one past it.

## Doubles, hosts, and sandboxes

- **Stub the boundary, not the domain.** Host and store modules
  are the seam: specs inject a fake host/store table (plain Lua
  tables with function fields, `luassert.stub` / `spy` where call
  inspection matters) and assert on the domain's outputs and
  state. Asserting on internal call counts instead of results is
  testing the double, not the contract.
- **Neovim-hosted code** is specified in two tiers: domain specs
  under plain `lua5.1` with a stubbed `vim` global where the
  boundary leaks, and a thin headless tier (`nvim -l`,
  `--headless`) that proves the editor surface loads and its
  commands exist. The headless tier never hosts the busted run
  itself (see the runner rule above).
- **Sandboxed code** (embedded scripting layers) is specified
  from outside the sandbox: the spec loads the sandboxed chunk
  with the production environment table and asserts both what it
  may do and what it must not reach. Escape attempts belong to
  `dev-lua-redteam-attack-code`; the testing skill's job is the
  regression spec that keeps each fixed escape closed.

## Dynamic tool loading

Default surface: the lua5.1 `busted` CLI, the project's declared
interpreter, `luarocks` (for `luarocks test` routing). Load the
sharded harness wrapper when the suite is large or has any
history of hangs; load `nvim` headless only for the editor-surface
tier; load coverage tooling (`luacov`) only when a coverage gate
is explicitly in scope.

## Gate

- `busted` (or the sharded harness) exits 0, with per-file counts
  reported — successes, failures, errors, pending — never a bare
  "passed".
- A deliberately broken assertion in a scratch copy of one spec
  makes that shard fail: the harness is proven live, not assumed.
- `luarocks test` routes the same suite green for rocks that
  ship through the lifecycle.
- New behaviour lands with both halves present; the reviewer
  counts validation vs adversarial cases and names the ratio.

## Pitfalls

- **Busted through the editor** — the require fails and the
  headless editor idles until killed; the run looks slow, not
  broken. Catch: the lua5.1 CLI is the only runner of record.
- **The undiscovered spec** — wrong suffix or wrong directory,
  so the suite is green because the test never ran. Catch: the
  gate reports per-file counts; a new spec file must change the
  count.
- **All-validation suites** — happy paths only, so the first
  hostile input in production is the first adversarial test.
  Catch: the split is counted at review, per behaviour.
- **Global leakage between cases** — a stub or a mutated module
  table survives into the next spec and the failure points at
  the wrong file. Catch: `after_each` restores, and shards run
  per file so leakage is contained and visible.
- **Pending as a parking lot** — `pending()` for a known failure
  is a deleted test with extra steps. Catch: pending needs a
  named reason and an owner; a failing behaviour is fixed or
  the contract question is surfaced, never parked silently.

## Guardrails

- Preconditions: a Lua module or tree to specify, and the lua5.1 busted CLI with the sharded harness available
- Forbidden: running busted through an editor's embedded runner; signing off an all-validation suite as complete; asserting error prose substrings instead of error values; leaving a hung spec unsharded so it takes the suite's verdict with it
- Stop conditions: the suite cannot be run under the CLI, or a shard hits its silence kill — report the shard and its log, never a suite verdict the run did not produce
- Owner-escalation acts: changing the estate runner shape itself (CLI, sharding, caps) — that is a harness decision for the Owner

## Outputs

- Artefacts: the spec files and the suite's run report
- Homes: specs in the spec directory mirroring the module tree, with the _spec.lua suffix busted discovers
- Formats: describe/it specs split half validation, half adversarial, with before_each/after_each managing fixtures and temp files
- Verification: the suite run under the lua5.1 busted CLI, reported with per-file counts; the validation-vs-adversarial ratio stated
- Failure output: the per-shard logs and the failing spec names; a suite that never ran is reported as never run, not as slow
