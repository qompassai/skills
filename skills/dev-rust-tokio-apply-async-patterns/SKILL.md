---
name: dev-rust-tokio-apply-async-patterns
description: >-
  Async Rust with Tokio in the project shape: bounded task spawning with
  JoinSet and owned handles, channel selection (mpsc, broadcast, oneshot,
  watch) with explicit capacities and full-queue policy, graceful shutdown
  via CancellationToken with a total deadline, structured concurrency,
  streams, semaphores for concurrency limits, and the async pitfalls the
  project has already paid for — never hold a blocking lock across an
  await, never spawn an unbounded task, never block the runtime. Builds
  on dev-rust-tiger-style-apply-tiger-style, which governs; this skill is the Tokio
  pattern layer beneath it. Use when writing or debugging async Rust,
  Tokio services, concurrent task pipelines, or shutdown/cancellation
  logic. Trigger keywords: tokio, async, JoinSet, select!, mpsc,
  broadcast, watch, CancellationToken, spawn, stream, semaphore,
  graceful shutdown.
compatibility: >-
  Requires cargo/rustc (edition 2024) on Linux with Tokio at the consuming template's version of record (the Axum surface pin is tokio =1.54.2, features named individually); dev-rust-tiger-style-apply-tiger-style governs above this pattern layer.
metadata:
  domain: software-development
  language: rust
---

# Rust Async Patterns — Tokio, project shape

One job: async Rust in this project is structured and bounded, or it
does not ship. Every task has an owner, every channel has a capacity
and a stated full-queue policy, every shutdown has a token and a
deadline, and no lock or blocking call ever crosses an await point.
`dev-rust-tiger-style-apply-tiger-style` states the law; this skill is the pattern
catalogue that satisfies it with Tokio.

Clean-room adaptation (concepts and procedures rewritten, project
pins substituted) of the pattern set surveyed in wshobson/agents
`rust-async-patterns` (MIT — see PROVENANCE.md in this directory).

## Pins and shape

- Edition 2024 in every crate. Tokio pinned at the consuming
  template's version  (the Axum surface pin is
  `tokio = "=1.54.2"`, features named individually — `macros`,
  `rt-multi-thread`, plus what the service actually uses; never
  `full` by habit). A crate with no template pin states its tokio
  version in its own census note before first use.
- `tokio-util`'s `CancellationToken` is the cancellation primitive
  ; do not hand-roll boolean-flag cancellation.
- Errors: typed error enum in the core crate (`thiserror` shape per
  dev-rust-tiger-style-apply-tiger-style); `anyhow` only at binary edges.

## The patterns

### 1. Bounded task execution — JoinSet, owned handles

- Spawn into a `tokio::task::JoinSet` owned by the supervisor scope,
  never fire-and-forget `tokio::spawn` whose handle is dropped.
- The set has a stated maximum number of live tasks; admission past
  the cap waits or rejects — it never queues unboundedly.
- Drain the set to completion (or to the shutdown deadline) and
  inspect every `JoinError`: a panicked task is a reported failure,
  not a silent hole.

### 2. Channel selection

| Need | Channel | Notes |
|---|---|---|
| Work queue, one consumer | `mpsc` (bounded) | Capacity is a named constant with units; sender failure on a closed receiver is handled, not unwrapped |
| One result back from one task | `oneshot` | The receiving side treats a dropped sender as a typed error |
| One event, many listeners | `broadcast` | Lagging receivers get `Lagged` — state what a listener does then (resync or exit) |
| Latest value wins | `watch` | For config/state snapshots; readers must tolerate seeing a value change mid-work |

Prefer a channel over shared mutable state when ownership can move
with the message; prefer `Arc<Mutex<T>>` only when the state is
genuinely shared and the critical sections are short and sync.

### 3. Racing and timeouts — select! with a budget

- Every external wait carries a `tokio::time::timeout` against a
  named deadline constant. A timeout is a typed error, not a panic.
- In `select!`, enumerate what each branch's completion means for
  cleanup; the losing futures are dropped — make sure dropping them
  is safe (no half-written state: prepare → commit, per Tiger Style).

### 4. Graceful shutdown

1. One `CancellationToken` rooted at the process/service owner;
   children clone it, nobody creates a rival token.
2. Signal order: stop admitting new work → cancel the token → drain
   the JoinSet until the shutdown deadline → abort what remains and
   log what was aborted.
3. Shutdown is tested: a test cancels mid-flight and asserts the
   drain completes inside the deadline with no task leaked.

### 5. Async traits and streams

- Prefer native `async fn` in traits (edition 2024) for internal
  traits; reach for `async_trait` only where dyn-dispatch across a
  published boundary forces it, and record why.
- Streams: consume with explicit backpressure — a stream consumer
  that buffers "just in case" is an unbounded queue wearing a
  costume. Bound any collection from a stream with a named cap.

### 6. Concurrency limits and pooling

- A `Semaphore` with a named permit count bounds concurrent access
  to any scarce resource (connections, files, GPU work); permits are
  acquired before spawning, not inside the task, so admission is
  visible to the supervisor.
- Shared pools sit behind `Arc<RwLock<T>>` only when reads dominate
  and critical sections never await; otherwise actor-style: one
  owning task + mpsc inbox.

## Pitfalls / failure catalogue

- **Lock held across `.await`** — a `std::sync::Mutex` guard alive
  across an await stalls the executor and can deadlock. Catch:
  scope the guard to a synchronous block (the dev-rust-axum-work-on rule), or
  use `tokio::sync::Mutex` knowingly and briefly.
- **Unbounded spawn loop** — accepting work faster than it drains
  grows tasks until the OOM arrives. Catch: JoinSet cap + semaphore
  admission (§1, §6).
- **Blocking in async context** — synchronous file/CPU work on a
  runtime worker starves every task on that thread. Catch:
  `spawn_blocking` with the same ownership and deadline discipline,
  or a rayon pool behind a bounded channel.
- **Dropped JoinHandle** — the task keeps running (or its panic is
  never seen) after its owner believes it finished. Catch: JoinSet
  ownership (§1); a bare `spawn` needs a written reason.
- **Broadcast lag treated as impossible** — slow listeners silently
  lose events. Catch: the `Lagged` arm is written and tested.
- **tokio-console left as folklore** — async stalls are debugged
  with `tokio-console` / `tracing` spans on the real binary, not by
  adding sleeps. Catch: reproduce first, instrument, then fix
  (project investigate-and-reproduce rule).

## Gate list

- `cargo build --locked` + `cargo test --locked` for the crate,
  including the shutdown test (§4.3) and one adversarial test per
  pattern used (full channel, lagging listener, timed-out wait).
- Grep gate: no `tokio::spawn` outside a JoinSet without a comment
  naming the exception; no `mpsc::channel` call without a capacity
  constant.
- Theodolite: zero error diagnostics over the changed Rust files.
- Discoverability: `muse.skill_search` for "tokio async" returns
  `dev-rust-tokio-apply-async-patterns`.

## Outputs

- Artefact: the async change in the project shape: bounded JoinSet spawning with owned handles, channels with explicit capacities and full-queue policies, and shutdown via CancellationToken with a total deadline, landed in the project tree the procedure names.
- Verification: cargo build --locked and cargo test --locked output, including the shutdown/cancellation tests; a task, channel or wait with no bound named in the code fails the gate.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
