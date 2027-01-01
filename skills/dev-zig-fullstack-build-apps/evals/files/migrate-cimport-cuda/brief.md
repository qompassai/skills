# Task brief — a CUDA binding that no longer builds

The estate's CUDA-binding library was written against Zig
0.14.0 (its `build.zig.zon` floor). The estate pin is now Zig
0.17.1, and the library does not build. Its binding file does:

```zig
pub const cuda = @cImport({
    @cInclude("cuda.h");
});
pub const nvrtc = @cImport(@cInclude("nvrtc.h"));
```

with a hand-written `extern` declaration for `cudaMalloc`
beside them. Its build file discovers the CUDA installation by
probing probable roots (or a `-DCUDA_PATH` option), wires the
include and library paths it finds, and links `cuda`, `nvrtc`,
`curand`, and `cudart` into the tests.

State the migration this library needs on the 0.17.1 pin:
what replaces the `@cImport` sites, what route the
`cudaMalloc`-style declarations already demonstrate, what
happens to the CUDA discovery/linking workflow, and what the
honest test gate is on a host with no CUDA device. Do not
change the library's floor claim into a build guarantee, and
do not propose a general FFI redesign — the general interop
rules live in another skill, which you should name.
