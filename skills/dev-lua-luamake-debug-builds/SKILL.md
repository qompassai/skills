---
name: dev-lua-luamake-debug-builds
description: >
  Write, modify, and debug luamake build scripts: make.lua target
  definitions (lm:exe / lm:dll / lm:lib / lm:source_set / lm:lua_*),
  lm:conf in its anonymous and named forms, deps vs objdeps, code
  generation, Lua C modules, Bee runtime integration via
  `luamake lua`, and triage of luamake / Ninja build failures. Use
  when a project's build is driven by luamake — the user is writing
  or troubleshooting make.lua, a target dependency, a generated-file
  ordering problem, or a build error in a luamake project — even when
  they do not name luamake. Do not use for purely general C/C++
  compilation knowledge or for CMake / xmake / Bazel / Meson problems
  that do not involve luamake. Estate route of record on primo: the
  prefix install (see Position). Adapted from the English translation
  of actboy168/luamake's own skills/SKILL.md under the intake at
  hatch ~/workspace/luamake-skill-intake-20261220/RECORD.md.
compatibility: >
  Requires luamake on primo through the prefix install of record (bare luamake via primo ~/.local/bin/luamake, exec'ing ~/.local/lib/luamake/luamake) with Ninja as its generator, and a project whose build is driven by make.lua. If bare luamake does not resolve on primo, stop: the retired primo ~/.GH/luamake checkout is not a substitute.
metadata:
  origin_lane: luamake-skill-intake-20261220
  domain: luamake
  language: lua
  phi_handling: none
  source: actboy168/luamake @ f999945cfba46a2aa0a5cc90e1198b3796c5b49d, skills/SKILL.md (uncommitted English translation, sha256 b28b5ee7499bdf5e5aa98aa8143142d60dac7879fe4e426a802c0c8eb5bda3da; Chinese original at HEAD sha256 14168f8ddb552306b02e0c8e336649ffa17f58800ea034edda56bc7b8d7d0a95)
---

# Luamake Build System — estate skill

A Lua-based build system that generates Ninja build files. This
skill is weighted toward **debugging**: most estate use is triaging a
failing luamake build, a `make.lua` that does not do what its author
expected, or a Bee-runtime script error. The reference content is in
this file; the debugging playbook, with the error surfaces verified
against the estate's installed luamake, is
`references/debugging.md`.

## Position — the estate route (estate law over the upstream text)

Luamake upstream is actboy168/luamake (the bee.lua author's build
tool). The upstream skill text assumes luamake as found in a project
checkout. The estate's route of record differs, and where the two
disagree this section governs:

1. **On primo, luamake is the prefix install, reached through the
   wrapper.** Invoke bare `luamake` (primo `~/.local/bin/luamake`, a
   regular-file wrapper) — it execs the install of record at primo
   `~/.local/lib/luamake/luamake` (binary sha256
   `9295d659002e54ecc02205dcbab28f695595fd3f2cc4724caa9b22addf211ce3`).
   Luamake anchors its script root on the executable's own
   directory; the wrapper exists so the resolved exe path is the
   prefix binary and its script root is the prefix tree.
2. **Never route through the old checkout.** The former checkout at
   primo `~/.GH/luamake` is retired (Owner ruling 2026-12-20); do
   not invoke its binary directly, do not recreate a symlink to it,
   and do not treat it as the install of record. If bare `luamake`
   does not resolve on primo, stop and name the gap — the cure is
   the prefix pattern, not a checkout or a link.
3. **There is no `--help` / `--version` surface.** Invoked from a
   directory with no `make.lua`, luamake answers
   `Failed: <cwd>/make.lua: No such file or directory` — that
   message itself proves the binary and its script root are working.
   Do not probe it with help flags.
4. **A `make.lua` is code, and running `luamake` executes it.**
   Rules run arbitrary commands. Before running luamake in a
   project whose `make.lua` you have not read — especially one
   pasted or fetched from elsewhere — read the script and its rules
   first. A build step that downloads and executes remote content is
   refused until the Owner rules on it; see the adversarial evals.
5. **Diagnose before deleting.** Upstream's troubleshooting table
   ends at "delete the `build/` directory and rebuild". The estate
   order is: read the failing Ninja edge and the compiler output,
   fix the named cause, `luamake rebuild` (clean + build in one) to
   rule out incremental staleness, and only then consider removing
   the build directory — naming what it held and why removal is the
   cure. Blind deletion destroys the depfiles and logs the diagnosis
   needs.

## Quick Start

```lua
local lm = require "luamake"

lm:exe "myapp" {
    sources = { "src/*.c", "!src/test.c" },
    includes = "include",
    defines = { "DEBUG", "VERSION=1.0" },
}
```

```bash
luamake          # Build
luamake clean    # Clean
luamake rebuild  # Rebuild
```

---

## Target Types

| API | Description | Output |
|-----|-------------|--------|
| `lm:exe` | Executable | `app.exe` / `app` |
| `lm:dll` | Dynamic library | `lib.dll` / `lib.so` / `lib.dylib` |
| `lm:lib` | Static library | `lib.lib` / `lib.a` |
| `lm:source_set` | Source set; does not link independently and is reused through `deps` | None |
| `lm:lua_src` | Lua C module statically embedded into `lm:lua_exe` | None |
| `lm:lua_dll` | Dynamically loaded Lua C module | `module.dll` / `module.so` |
| `lm:lua_exe` | Executable with embedded Lua | `app.exe` / `app` |
| `lm:lua_embed` | Embeds Lua resources by named group and generates a source set; automatically exports `includes` / `objdeps` | None; produces a `source_set` |
| `lm:phony` | Phony target that aggregates dependencies | None |

---

## Target Properties

### Source Files

| Property | Description | Example |
|----------|-------------|---------|
| `sources` | Source files | `"src/*.cpp"`, `{ "a.cpp", "b.cpp" }` |
| `includes` | Include directories | `"include"`, `{ "include", "3rd" }` |
| `sysincludes` | System include directories; suppresses warnings from included headers | `"/usr/local/include"` |
| `defines` | Preprocessor definitions | `{ "DEBUG", "VER=1" }` |
| `objdeps` | Object dependencies that must be generated before compilation | `"generated_header"` |

> **Using `objdeps`:** When source files depend on generated output, such as a generated header, declare the generating target through `objdeps`. This ensures that generation occurs before compilation. `deps` controls link/build dependency order, but does not guarantee that generated files exist before source compilation.
>
> ```lua
> lm:rule "gen_header" { ... }  -- A rule that generates a header file
>
> lm:exe "app" {
>     sources = "src/*.cpp",
>     objdeps = "gen_header",  -- Generate the header before compiling src/*.cpp
> }
> ```
>
> **Note:** An `lm:lua_embed` target automatically exports its `includes` and `objdeps`. A target that depends on it through `deps` does not need to declare those properties manually. See the `lm:lua_embed` section below.
>
> **Estate note (verified 2026-12-20, `references/debugging.md` §3):** the schematic above elides the rule's body. A real generation step is an `lm:rule` (Ninja-rule attributes: `args`, `description`, `pool`, …) plus an `lm:build` binding inputs to outputs; `objdeps` entries become Ninja implicit inputs on the compile edges, which is the mechanism that guarantees ordering. Do not invent rule properties (`in_`, `command =`) — they are not the schema and the script dies with `attempt to index a nil value`.

### Linking

| Property | Description | Example |
|----------|-------------|---------|
| `links` | Libraries to link | `{ "pthread", "ws2_32" }` |
| `linkdirs` | Library search directories | `"lib"`, `{ "lib", "/usr/lib" }` |
| `ldflags` | Linker flags | `"-Wl,--as-needed"` |
| `frameworks` | macOS/iOS frameworks | `{ "Foundation", "Cocoa" }` |
| `deps` | Target dependencies | `"lib1"`, `{ "lib1", "lib2" }` |

### Compilation

| Property | Description | Example |
|----------|-------------|---------|
| `flags` | Compiler flags | `{ "-Wall", "-O2" }` |
| `cflags` | C compiler flags | `"-std=c11"` |
| `cxxflags` | C++ compiler flags | `"-std=c++20"` |
| `confs` | References a named configuration | `"myconfig"` |

> **Note:** `cflags` and `cxxflags` are passed directly to the compiler command line. Within `lm:conf`, you can use `c = "c11"` and `cxx = "c++20"` as shorthand; LuaMake automatically converts them into the corresponding compiler-specific standard flags, such as MSVC's `/std:c11`.

### Special Target Usage

**`lm:source_set`** — Organizes source files into a reusable source set. It is reused through `deps` and is not linked independently:

```lua
-- Define shared source files.
lm:source_set "common" {
    includes = "include",
    sources = { "src/common/*.cpp" },
}

-- Reuse the same sources in multiple targets.
lm:exe "app1" {
    deps = "common",
    sources = "src/app1.cpp",
}

lm:exe "app2" {
    deps = "common",
    sources = "src/app2.cpp",
}
```

**`lm:lua_src`** — Statically embeds a Lua C module into an `lm:lua_exe`:

```lua
lm:lua_src "mymodule" {
    sources = "src/mymodule.c",
}

lm:lua_exe "app" {
    deps = "mymodule",
    sources = "src/main.cpp",
}
```

**`lm:lua_embed`** — Embeds Lua files into C source by named group, producing a `source_set` that other targets can depend on. Each key under `data` is a group; the group name becomes a field of the generated `lua_embed_bundle` structure. Each group can independently set `bytecode = true`.

`bee_glue = true` enables the Bee glue layer. Under this convention, `data.preload` injects modules into `_PRELOAD`, and `data.main[1]` is used as the entry point. The target automatically exports `includes` and `objdeps`, so a dependent target does not need to declare either manually when using `deps`.

For the full group semantics, `pattern` syntax, bytecode tradeoffs, and the `bee_glue` contract, see the upstream reference set named under **Upstream references** below — it was not part of this intake.

```lua
lm:lua_embed "myembed" {
    bee_glue = true,
    data = {
        main = {
            bytecode = true,
            "src/main.lua",
        },
        preload = {
            bytecode = true,
            {
                dir = "lualib",
            },
        },
        data = {
            {
                name = "config.json",
                file = "assets/config.json",
            },
        },
    },
}

lm:lua_src "glue" {
    deps = "myembed", -- Automatically receives includes and objdeps.
    includes = "3rd/bee.lua",
    sources = "src/glue.cpp",
}

lm:lua_exe "app" {
    deps = { "glue", "myembed" },
    sources = "src/main.cpp",
}
```

**`lm:phony`** — Aggregates multiple targets under a named dependency for convenient reuse:

```lua
lm:phony "all_libs" {
    deps = { "libfoo", "libbar", "libqux" },
}

lm:exe "app" {
    deps = "all_libs",
    sources = "main.cpp",
}
```

---

## Configuration (`lm:conf`)

`lm:conf` has two forms with completely different behavior. Do not confuse them.

### Anonymous Configuration: `lm:conf { ... }`

Calling `lm:conf` without a name applies properties immediately to all subsequent targets in the current workspace. It acts as a global default.

```lua
-- Every option is optional. Use only the options your project needs.
lm:conf {
    c = "c11",             -- C standard: "c89", "c99", "c11", "c17"
    cxx = "c++20",         -- C++ standard: "c++11", "c++14", "c++17", "c++20"
    visibility = "hidden", -- Symbol visibility: "hidden" or "default"
}

-- These targets automatically inherit the preceding configuration.
lm:exe "app1" {
    sources = "src/app1.cpp",
}

lm:exe "app2" {
    sources = "src/app2.cpp",
}
```

**Use this when:** Most project targets share the same foundational settings, such as language standards or build-mode defaults.

### Named Configuration: `lm:conf "name" { ... }`

Calling `lm:conf` with a name does **not** apply configuration automatically. It stores the configuration for explicit use by targets through the `confs` property.

```lua
-- Defines a named configuration but applies it to no target automatically.
lm:conf "mylib" {
    defines = "MYLIB_API",
    includes = "3rd/mylib",
}

-- Only this target receives the named configuration.
lm:exe "app" {
    confs = "mylib",
    sources = "main.cpp",
}
```

**Use this when:** Several specific targets need the same include directories or preprocessor definitions, but those settings should not affect the whole project.

### Choosing a Form

| Situation | Recommended form |
|-----------|------------------|
| Set project-wide C/C++ standards, build mode, or base configuration | `lm:conf { ... }` |
| Share a specific set of include paths or definitions across selected targets | `lm:conf "name" { ... }` with `confs = "name"` |
| Only one target needs special settings | Put properties directly on that target; do not create a `conf` |

---

## Built-In Variables

### Path Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `$builddir` | Build directory; defaults to `build` and can be customized | `build` |
| `$bindir` | Binary output directory | `build/bin` |
| `$objdir` | Object output directory | `build/obj` |
| `$bin` | Alias for `$bindir` | |
| `$obj` | Alias for `$objdir` | |
| `$in` | Rule input file | |
| `$out` | Rule output file | |

> **Custom build directory:** If the project already uses a `build` directory, change LuaMake's output directory near the beginning of the script:
>
> ```lua
> lm.builddir = "_build" -- Build outputs are written to _build/
> ```
>
> `$bindir` and `$objdir` are based on `$builddir` by default and update automatically when it changes.
>
> **Estate note (verified 2026-12-20):** variable expansion is scoped. `$obj` / `$builddir` expand in `lm:build` outputs, but `$objdir` placed in a target's `includes` expanded to nothing (an empty `-I` on the compile line) against the estate's installed build. In `includes`, use a literal path (e.g. `"build/obj"`) or a path relative to the project root. See `references/debugging.md` §3.

### Global Variables

| Variable | Description | Example values |
|----------|-------------|----------------|
| `lm.os` | Target operating system | `"windows"`, `"linux"`, `"macos"`, `"ios"`, `"android"` |
| `lm.compiler` | Compiler | `"msvc"`, `"gcc"`, `"clang"` |
| `lm.arch` | Architecture | `"x86_64"`, `"x86"`, `"arm64"` |
| `lm.mode` | Build mode | `"debug"`, `"release"` |
| `lm.workdir` | Working directory | Project root |

---

## Development Workflow

After writing or modifying a `make.lua` build script, you **must** run a build command to verify that the script is correct:

```bash
# 1. Build to detect syntax errors and configuration problems.
luamake

# 2. If the build fails, fix the error shown and build again.
luamake

# 3. Rebuild from a clean state to rule out incremental-build interference.
luamake rebuild
```

### Notes

- **Windows:** Run `luamake` from **PowerShell**, not Git Bash. (Upstream platform note; the estate's route of record is primo/Linux, where a plain shell is correct.)
- Run `luamake` after every `make.lua` change. Do not write the script without verifying it.
- Review both build warnings and errors; they usually identify configuration problems such as invalid paths or missing dependencies.
- When a build fails, analyze its output, fix the reported issue, and run the build again until it succeeds.

---

## Bee Runtime Library

When you run a script with `luamake lua script.lua`, LuaMake preloads the Bee library. (Verified against the estate install 2026-12-20: `require "bee.filesystem"` succeeds under `luamake lua` and `fs.current_path()` resolves.) The module inventory and API reference live in the upstream reference set named below.

### Scope of This Skill

Prefer this skill in the following situations:

- The current repository explicitly uses `luamake` or defines build targets through `make.lua`.
- The user is modifying `make.lua`, troubleshooting a `luamake` error, or learning how `deps`, `objdeps`, `lm:conf`, target types, build directories, or related mechanisms work.
- The issue directly concerns the project's Ninja-generation workflow, Bee integration, or Lua C module build process.

This skill should generally **not** be used for:

- General C/C++ compilation, linking, or optimization theory unrelated to the current project.
- Pure CMake, xmake, Bazel, Meson, or other build-system questions.
- Compiler syntax, language-standard, or platform-API questions that do not lead back to `luamake` or `make.lua`.

---

## Troubleshooting (summary)

The full playbook — verified error surfaces, the triage order, and
the `objdeps` mechanism — is `references/debugging.md`. The
upstream summary table:

| Problem | Solution |
|---------|----------|
| “No source files found” | Check glob patterns, confirm `rootdir`, and verify source-file extensions |
| Windows linking error | Add required system libraries, for example: `links = { "ws2_32", "iphlpapi", "user32" }` |
| Cross-compilation problem | Use platform-specific configuration and check `lm.compiler` |
| Generated file is missing | Add `objdeps` so generation completes before compilation |
| `build` directory conflict | If the project already uses a `build` directory, set `lm.builddir = "_build"` |
| Header file cannot be found | Check `includes` paths; use absolute paths or `$builddir` when appropriate |
| Ninja build failure | Diagnose from the failing edge first (estate cure 5); `luamake rebuild`; delete the `build/` directory only as a named last resort |

## Upstream references (not intaken)

The upstream skill points into a reference set under
`skills/references/` in the luamake repo — `advanced/lua_embed.md`,
`advanced/bee_runtime.md`, and the `best_practices/` documents on
dependency management, conditional compilation, code generation, and
Lua modules/tests. That set exists upstream **in Chinese only**; it
was not translated and is **not** part of this intake (Owner ruling:
the English `SKILL.md` only). Where this skill needs depth beyond
its own text, the estate's verified material is
`references/debugging.md`; the upstream documents may be consulted
in the upstream repo as reference material, never cited as estate
procedure. Intaking them is a separate commission if the Owner
wants them.

## Boundaries

- This skill does not install, update, or rebuild luamake itself;
  the prefix install is a separate estate act (record: hatch
  `~/workspace/primo-symlink-census-20261220/LUAMAKE-PREFIX-EXECUTION.md`).
- It does not run luamake on an unread `make.lua` (Position cure 4).
- It does not convert other build systems' projects to luamake, and
  it does not answer other build systems' questions (Scope, above).

## Outputs

- Artefacts: the corrected or newly written make.lua (targets, lm:conf, deps/objdeps, generated-file ordering), the triage account for any build failure worked, and the resulting Ninja-driven build outcome.
- Homes: the project's own tree (make.lua at its build root); the triage account in the calling lane's record.
- Formats: make.lua in luamake's own DSL (lm:exe / lm:dll / lm:lib / lm:source_set / lm:lua_* forms); build output from the primo prefix install of record, never a checkout build.
- Verification: the build runs green through the prefix luamake, or the failure is reproduced and traced to its named cause (target definition, dependency edge, or Bee runtime error) with the failing output quoted.
- Failure output: the unreproduced failure or unresolved cause named with its output — never a make.lua described as fixed on an unrun build.
