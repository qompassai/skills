# Task brief — a build.zig for a small library

A new Zig library, `tally`, exists as a bare tree: `src/lib.zig`
(the library root, already written and tiger-style clean) and
`src/main.zig` (a CLI entry point that imports the library).
There is no build file and no package manifest yet.

Write `build.zig` and `build.zig.zon` for the project so that:

- `zig build` builds the library and the executable.
- `zig build test` runs the inline tests in both source files.
- `zig build run` runs the CLI.
- A user can select target and optimization the standard way,
  with nothing hardcoded.
- The `.zon` declares the package properly: name, version
  0.1.0, minimum Zig version, fingerprint, and the shipped
  file set.

The estate pin is Zig 0.17.1. Report the gate commands you ran
and their results.
