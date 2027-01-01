---
name: dev-lua-linting-check-code
description: >-
  Run Diver-shaped Lua lint and coverage gates: luacheck
  configuration (the luacheckrc, std selection, host globals,
  warning classes and honest suppressions), selene configuration
  (the selene TOML, std definition, the chained-globals
  pattern), the choice rule between them (a project uses the
  linter its config files declare, never both as competing
  gates), and luacov coverage as a chapter: enabling the
  .busted ci profile, producing and reading the luacov report,
  and stating coverage only as a measured number from a real
  run. Worked artefacts are Diver's own config files on primo.
  Formatting is not here (dev-lua-stylua-format owns StyLua);
  LuaLS/LuaCATS diagnostics are not here
  (dev-lua-luacats-write-contracts owns them); the busted
  suite is not here (dev-lua-testing-write-tests owns it).
  Use when configuring or running Lua lint gates, choosing
  between luacheck and selene, or producing a Lua coverage
  number. Trigger keywords: luacheck, selene, luacheckrc,
  selene config, chained globals, luacov, ci profile.
compatibility: >
  Requires primo's verified gate tools (2026-12-31): luacheck 1.2.0 from the Lua 5.1 luarocks tree and selene 0.33.0 from /usr/bin, against Diver's live configs in the primo Diver config root (the luacheckrc, the selene TOML with its std YAML files, the SCIP defs file, the .busted ci profile). Coverage additionally requires the luacov rock and a luacov config file — both verified ABSENT on primo at authoring (see the luacov chapter); no coverage number exists until a real run produces one.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# Lua linting — luacheck, selene, and the luacov chapter

One job: Lua gate workflows that run against the configs the
estate actually carries, with verdicts reported from real
runs. Diver runs both linters as gates and wires coverage
into its busted config; until this skill, the estate had the
configs and two pointer-sentences in other skills ("load
luacheck when lint gates are in scope") and no skill teaching
the workflows. Every rule below traces to a Diver config
artefact; a rule with no artefact behind it does not go in.
Exact config paths are in references/touch-map.md.

## The choice rule

A project uses the linter its config files declare — never
both as competing gates on the same tree.

- A luacheckrc at the root declares luacheck. A selene TOML
  declares selene. Diver carries both because Diver's gates
  were built that way over time; a tree being gated follows
  the config it carries, and a tree carrying both runs both
  as Diver does, each under its own config — it does not pick
  a winner by preference, and it never runs one linter under
  the other's config assumptions.
- The real capability difference, stated once: selene checks
  calls against the configured std (argument counts and types
  as modelled in the std files), which luacheck does not;
  luacheck's warning classes and per-file overrides are the
  finer instrument for suppressions with reasons. That
  difference informs which config a *new* tree authors; it
  never licenses converting an existing tree's declared gate.

## luacheck — configuration and runs

Tool of record: luacheck 1.2.0 on primo's Lua 5.1 luarocks
tree (a second copy sits in the primo local bin directory;
the luarocks tree is the one the busted toolchain travels
with). Exact paths: references/touch-map.md.

- The luacheckrc is a Lua file returning configuration:
  `std` selects the standard library model for the target
  (lua51, luajit, lua54, or a named custom std — pick the one
  the project's declared interpreter actually is; Diver's
  specs run lua5.1/LuaJIT-class, its TestMore tree runs 5.5,
  and a std that does not match the interpreter manufactures
  false globals warnings and hides real ones).
- Host globals are declared, never discovered by suppression:
  Diver's luacheckrc declares `globals = { "vim" }` for the
  Neovim host. A global the host genuinely provides goes in
  `globals` (or `read_globals` when the code must not write
  it); a global the code itself defines belongs in the code's
  own structure, not in the config.
- Warning classes are configured by number, with the reason
  in a comment at the line: Diver ignores 631 (line too
  long), 212 (unused argument), and 214 (unused hint)
  globally, each named. A suppression without its reason is
  a debt with no creditor — reject it at review.
- Per-file overrides scope an exception to the files that
  earn it: Diver's per-file block for its lua types stub tree
  ignores 111, 113, and 212 for those stubs only, because
  the LuaCATS meta stubs declare types with the `Foo = Foo`
  idiom and never execute. The pattern to copy is the
  scoping plus the comment explaining the idiom — never a
  global ignore widened because one directory needed it.
- `self = false` in Diver's config turns off the implicit
  `self` warning class for method definitions; config keys
  like it are stated once, at the top, where a reader of the
  gate finds them before the exceptions.
- Run shape: `luacheck <path>...` from the config root (the
  luacheckrc is found by walking up). The verdict of record
  is luacheck's own total line — warnings, errors, files —
  quoted, never reduced to "clean". Exit 0 is the only pass;
  warnings the config does not ignore are gate failures when
  the gate is run as a gate, and are reported as the numbers
  they are when it is run as a survey.
- The SCIP luacheck defs file in Diver's root is the defs
  file the SCIP indexing route consumes; it is named here so
  a reader of the tree knows it is generated support for the
  lint surface, not a third config to edit by hand.

## selene — configuration and the chained-globals pattern

Tool of record: selene 0.33.0, at /usr/bin/selene on primo.
Diver's selene TOML comments were written against selene
0.31 behaviour; where a comment and the installed binary
disagree, the binary's behaviour on a real run wins and the
comment is the stale artefact.

- The selene TOML declares one `std` string naming the std
  files selene chains: Diver's chain is busted, then luajit,
  then lua51, then vim, resolved from the sibling YAML std
  files for those four names.
- **Chain order is load-bearing** — Diver's config states it
  in its header comment and this skill restates it because
  getting it wrong silently changes verdicts: chained std
  files are **first-wins on duplicate globals**. Diver's
  order is deliberate: busted first (it re-models `assert()`
  with an optional message — the luassert behaviour — and
  carries the dotted luassert chains, replacing lua51's
  two-required-args model); luajit second (it models the
  LuaJIT surface lua51 gets wrong — the fielded bit and jit
  libraries, the io.std handle methods, the four-argument
  `load`, string.pack and string.unpack, table.unpack — and
  must precede lua51 so its models win); lua51 third, as a
  **vendored file**, because selene cannot chain a builtin
  name together with file stds the way this config needs
  (the config's own comment records the constraint; the
  vendored lua51 std file is the workaround, not an
  accident); vim last, as the catch-all `vim` global
  (`any: true`).
- Lint levels are per-lint decisions with reasons, in the
  TOML's lints table: Diver sets undefined_variable and
  global_usage to deny, and mixed_table and
  incorrect_standard_library_use to warn, each with a
  comment naming the idiom or the census state that
  justifies the level (mixed tables are idiomatic Neovim
  plugin specs; `_G` use is idiomatic in foldexpr globals
  and type stubs). Copy the discipline — level plus
  reason — not the levels: a tree without Neovim idioms
  does not inherit Neovim's exceptions.
- Run shape: `selene <path>...` from the config root. The
  verdict of record is selene's own summary (errors,
  warnings, parse errors), quoted. A std-modelling false
  positive is fixed in the std file that models it, with a
  comment — never by demoting the lint that caught it.

## Gate order

Where a tree runs the full gate set, the estate order is:
format → lint → type-check → test. Lint verdicts are read
before test verdicts because a lint failure is cheaper
information; a test run does not launder a lint failure, and
a lint pass does not stand in for a test run.

## Chapter: luacov coverage, through the .busted ci profile

Coverage in this estate exists in exactly one place: the
`ci` profile of Diver's `.busted`, which sets
`coverage = true`, names a luacov config file as its
coverage-config-file, and selects junit output, deferred
print, and sorted order. The workflow the chapter teaches:

1. Enable by running the suite under the profile:
   `busted --run=ci` (the lua5.1 busted CLI of record, per
   dev-lua-testing-write-tests) from the config root.
2. The profile loads luacov with the config named in the
   luacov config file at the root: which files are in scope,
   which are excluded (test trees, vendored code), and the
   reporter's output home are that file's decisions.
3. Read the report luacov writes (the stats file and the
   reporter's per-file line counts) and state coverage as
   the measured number from that run, per file and in total,
   with the command that produced it.

**State of record, verified on primo 2026-12-31 — read
before claiming any number:** the luacov rock is **not
installed** in primo's Lua 5.1 rocks tree (busted, luacheck,
and luassert are; luacov is not), and the luacov config file
the ci profile names is **not present** in the Diver config
root. So today the ci profile's coverage leg cannot produce
a report: enabling it for real means installing luacov
through the LuaRocks lifecycle
(dev-lua-luarocks-manage-lifecycle owns package installs)
and authoring the luacov config for the tree — both named
here as the enablement steps, neither done silently inside a
lint task. Until a run produces a report, this estate has
**no Lua coverage number**, and any coverage figure stated
without the run behind it is exactly the
asserted-without-measurement claim this chapter exists to
prevent. A coverage *target* is never a coverage *result*:
targets are policy, stated as policy; results are numbers
from runs, stated with their command.

## Dynamic tool loading

Default surface: the linter the target tree's config
declares (luacheck or selene, at the verified paths in the
touch map). Load the other linter only when the tree carries
its config too, as Diver does. Load luacov only inside the
coverage chapter, when a coverage gate is explicitly in
scope and the enablement state above has been dealt with.
StyLua and LuaLS never load under this skill; they have
their own.

## Gate

- The declared linter exits 0 over the gated tree, with its
  own summary line quoted (warnings / errors / files for
  luacheck; errors / warnings / parse errors for selene).
- A deliberately introduced undefined variable in a scratch
  copy of one file makes the gate fail on that file: the
  gate is proven live, not assumed.
- A suppression added during the work carries its warning
  number, its scope, and its reason — or it does not land.
- Coverage, when in scope: the number quoted is from the
  `busted --run=ci` run made for this gate, with the luacov
  config present and named; otherwise the report states the
  enablement gap instead of a number.

## Pitfalls

- **Both linters as rival gates** — running luacheck and
  selene over a tree that declares one, then shopping the
  verdicts. Catch: the config files declare the gate; the
  skill follows the declaration.
- **The blanket std swap** — an external rule of thumb that
  one linter "replaces" the other, applied to a tree
  carrying both configs live. Catch: Diver's two configs are
  artefacts with different jobs (warning-class discipline vs
  std-checked calls); replacement talk does not survive
  contact with the chained-globals workaround, which only
  exists because the estate's std modelling is real work.
- **The widened suppression** — a per-file exception
  promoted to a global ignore because it was easier. Catch:
  Diver's types-stub per-file block is the pattern: scoped,
  numbered, reasoned.
- **Reordering the chain** — tidying the selene TOML's std
  string alphabetically and silently changing which model
  of `assert` wins. Catch: first-wins is the semantics; the
  order is a decision with a comment, not a list to sort.
- **The coverage number with no run** — a percentage quoted
  from a target, a hope, or another tree's run. Catch: no
  luacov report from this tree's ci-profile run, no number —
  and on primo today, the enablement gap is the honest
  report.

## Guardrails

- Preconditions: a Lua tree carrying a luacheckrc and/or a selene TOML, and the declared linter at its verified primo path
- Forbidden: converting a tree's declared linter, widening a scoped suppression into a global one without its reason, reordering selene's std chain as a tidy-up, stating a coverage figure without the ci-profile run that produced it
- Stop conditions: the declared linter is absent or its config does not parse — report the exact failure and stop; never substitute the other linter's verdict, and never report a lint gate as passed on a survey run's numbers
- Owner-escalation acts: changing which linter a Diver tree declares, and installing luacov / authoring its config as a standing Diver change — Diver acts under Diver's change discipline

## Outputs

- Artefacts: the lint run report (and, when in scope and enabled, the luacov report), plus any config edits the task was commissioned to make
- Homes: configs at the target tree's root (the luacheckrc, the selene TOML and its std YAMLs); reports with the gate record of the task that ran them
- Formats: luacheck and selene verdicts in the tools' own summary forms; coverage as per-file and total measured percentages with the producing command
- Verification: the declared linter's exit code and summary over the gated tree, plus the scratch-file live-gate proof
- Failure output: the linter's own diagnostics for the failing files; a gate that never ran is reported as never run
