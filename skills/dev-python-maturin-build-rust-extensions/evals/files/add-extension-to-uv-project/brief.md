# Brief

A uv-managed Python project has a measured hot path: a pure-Python normaliser taking 40% of runtime on a profiled workload. Add a Rust extension for that function only, shipped in the same project, typed for callers, and proven against the built wheel.
