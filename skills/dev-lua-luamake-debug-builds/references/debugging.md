# Debugging playbook — luamake (project-verified)

Everything in this file was verified firsthand against the project's
installed luamake on the workstation (prefix install, binary sha256
`9295d659002e54ecc02205dcbab28f695595fd3f2cc4724caa9b22addf211ce3`,
probes run 2026-12-20 in a scratch seat; record: the authoring machine
`records/` §2). Error
strings are quoted exactly as the installed build prints them.

## 1. Triage order for a failing build

1. **Classify the failure by its surface** (§2). A `Failed: …` line
   or a Lua stack traceback means the *script* failed before or
   during Ninja generation — the compiler never ran. A `FAILED:
   [code=…]` Ninja edge with a compiler command line means the
   script was accepted and the *compile/link* failed.
2. **Fix the named cause**, not the symptom. Luamake's script errors
   name the `make.lua` line; compiler errors name the file and the
   missing header/symbol. Re-run bare `luamake` after each fix.
3. **Rule out incremental staleness** with `luamake rebuild`
   (clean + build) before suspecting the script or the tool. A build
   that passes on `rebuild` but failed incrementally was stale
   state, not a script defect — say so in the report.
4. **Deleting the build directory is the last resort**, after the
   failing edge has been read (SKILL.md Position cure 5). Prefer
   `luamake clean` / `luamake rebuild`, which are its own
   mechanisms.

## 2. Verified error surfaces

| Surface (exact text, modulo paths) | Stage | Meaning / first check |
|---|---|---|
| `Failed: <cwd>/make.lua: No such file or directory` (exit 1) | bootstrap | No `make.lua` in the working directory. Also the healthy-binary probe: seeing this from a non-project directory proves the wrapper + prefix script root work. Check you are in the project root (`lm.workdir`). |
| `Failed: <path>/make.lua:3: unexpected symbol near <eof>` (exit 1) | script parse | Lua syntax error in `make.lua`; the line number is Lua's. Fix the script; nothing was generated. |
| `attempt to index a nil value` + traceback naming the `make.lua` line (exit 1) | script run | A target/rule call was given properties outside its schema, or a nil API was indexed. First suspect: an invented rule schema — `lm:rule` takes Ninja-rule attributes (`args`, `description`, `pool`, `deps`, `depfile`, `rspfile`, …), not `command =` / `in_` / `out =` fields. See §3. |
| `directory_iterator::directory_iterator: "<dir>": (sys:2)No such file or directory` + traceback (exit 1) | script run | A `sources` glob names a directory that does not exist. Fix the path or the glob; check `rootdir` and extensions for the "no source files found" family. |
| `[n/m] Compile …` then `FAILED: [code=1] <obj>` + full compiler line + compiler diagnostic, `ninja: build stopped: subcommand failed.` | compile | The script is fine; the compiler is reporting a real problem (missing header → `includes`; missing generated file → §3; undefined symbol → `links` / `deps`). Read the compiler's own line first. |
| Link errors naming system libraries | link | Add the platform libraries via `links` (Windows examples in the upstream table: `ws2_32`, `iphlpapi`, `user32`); check `lm.os` / `lm.compiler` conditionals before adding platform-specific entries unconditionally. |

## 3. Generated files and `objdeps` — the mechanism, verified

The single most common luamake debugging trap: a target compiles a
source that `#include`s a generated header, the author declared the
generator under `deps`, and the build fails — often only sometimes,
from a clean tree — with `fatal error: <gen>.h: No such file or
directory`.

- `deps` orders target build/link steps. It does **not** put the
  generated file on the compile edge.
- `objdeps` entries are written into the generated Ninja file as
  **implicit inputs** of the compile edges (project install,
  `scripts/writer.lua`: `attribute.objdeps and { implicit_inputs =
  attribute.objdeps }`). Ninja builds implicit inputs before running
  the edge — that is the guarantee.
- `lm:lua_embed` targets export their `includes`/`objdeps`
  automatically (`export_objdeps` in the same writer), which is why
  embed consumers do not declare them by hand.

A complete, verified generation step (ran clean from an empty tree,
idempotent on re-run, probe t2b in the intake record):

```lua
local lm = require "luamake"

lm:rule "copy_header" {
    args = { "cp", "$in", "$out" },
    description = "Generate header.",
}

lm:build {
    rule = "copy_header",
    inputs = "gen.h.in",
    outputs = "$obj/gen.h",
}

lm:exe "probe2" {
    sources = "main.c",
    includes = "build/obj",   -- see the includes caveat below
    objdeps = "$obj/gen.h",
}
```

Verified caveats, both hit by the intake's own probes:

- **Do not invent the rule schema.** `lm:rule "x" { in_ = …,
  command = … }` dies with `attempt to index a nil value` at the
  rule line. The schema is the Ninja rule attribute set (typed in
  the install's `doc/luamake.lua`: `args`, `description`,
  `generator`, `pool`, `restat`, `rspfile`, `rspfile_content`,
  `deps`, `depfile`); inputs/outputs belong to `lm:build`.
- **`$objdir` does not expand inside `includes`.** With
  `includes = "$objdir"` the compile line carried an empty `-I`
  and the header was not found even though generation had run.
  `$obj`/`$builddir` expand in `lm:build` outputs; in `includes`
  use a literal path (`"build/obj"`) or an absolute path.

## 4. `lm:conf` debugging

- A **named** conf that "does nothing" is almost always the form
  confusion: `lm:conf "name" { … }` only *stores* the configuration.
  Targets receive it solely through `confs = "name"`. If no target
  names it, nothing applies — by design.
- An **anonymous** conf applies to targets defined *after* it in the
  same workspace. A target defined above the `lm:conf { … }` block
  does not inherit it; ordering in the file is the mechanism.
- Per-target properties beat both forms for a single target; do not
  create a conf for one target.

## 5. Bee runtime scripts (`luamake lua`)

- `luamake lua script.lua` runs the script with the Bee library
  preloaded. Verified: `require "bee.filesystem"` succeeds and
  `fs.current_path()` resolves under the project install.
- A `module not found` error under `luamake lua` for a `bee.*`
  module means the script is not running under luamake's runtime
  (wrong binary, or plain `lua` was invoked) — check the route
  (SKILL.md Position cure 1) before debugging the script.
- Runtime errors in the script print a Lua traceback naming the
  script line; treat them as script defects, not build defects.
- Bee is also luamake's own substrate (bee.lua is a submodule of the
  tool); a broken Bee tree presents as bootstrap failure of luamake
  itself, not as a project error. On the workstation that is an install-of-
  record problem (prefix tree), never a reason to run the retired
  checkout.

## 6. The verification loop (every `make.lua` change)

```bash
luamake          # build — catches script + config errors
luamake          # again after each fix
luamake rebuild  # clean rebuild — rules out incremental staleness
```

Report which of the three surfaces (§2) each failure was, what the
named cause was, and which run went green. A fix claimed without the
green run is an assertion, not a result.
