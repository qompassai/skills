# Threat model — project Rust attack surfaces

Rank by failure cost; work top-down within the engagement's scope.

| Surface | Attack | What breaks | Primary skill |
|---|---|---|---|
| `unsafe` blocks | violate the block's stated invariant via a safe caller | memory safety the compiler cannot check | dev-rust-security-review-code |
| FFI boundary | bad length, null, misaligned, or use-after-free across the boundary | memory safety in both languages | dev-rust-security-review-code |
| Deserialization (serde, bincode, manual) | truncated, oversized, deeply nested, duplicate-key, type-confused input | panic, unbounded allocation, stack exhaustion, logic confusion | dev-rust-cargo-fuzz-* |
| Parsers / decoders / protocol code | malformed and boundary inputs at volume | crash, hang, memory unsafety behind unsafe helpers | dev-rust-cargo-fuzz-* |
| Panic surface in servers | attacker-reachable unwrap/expect/index/arithmetic overflow | denial of service, one request at a time | dev-rust-security-review-code |
| Secret handling | copies to untracked locations, wipe eliminated by the compiler, early-exit compare | secret disclosure, timing oracle | dev-rust-zeroize-audit-code, dev-rust-constant-time-audit-code |
| Supply chain | vulnerable or unvetted dependency, malicious build script or proc macro, unlocked build | build-time or runtime code execution, known-exploit exposure | cargo audit, cargo deny |
| Async runtime | blocking on worker threads, unbounded channels/queues, cancellation unsafety | stall, memory growth, corrupted state | dev-rust-security-review-code |

Out of scope by default: third-party systems, production data,
and any surface the engagement brief does not name.
