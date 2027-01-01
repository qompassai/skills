# Task brief — tests that exist but never run

A Zig library's `zig build test` step is green, but a reviewer
notices the counts never change. The project has a `test/`
directory holding three test files (`general.zig`, `rng.zig`,
`utils.zig`) next to the inline tests in `src/`. The build file
only registers the root source file's inline tests; nothing in
`build.zig` mentions the `test/` tree.

Fix the build so the whole suite runs: every file under `test/`
registered as its own test artifact and its own named step, all
of them wired into the aggregate `test` step, and the library
module imported into each test artifact the way the existing
tests import it. The test steps must register only when the
package being built is this project itself, not when a consumer
builds the library as a dependency.

Prove it: report the per-step test counts before and after, in
Debug and ReleaseSafe.
