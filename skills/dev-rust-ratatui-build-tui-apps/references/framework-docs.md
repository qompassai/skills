# Framework docs distilled — ratatui (with crossterm)

Source: ratatui documentation (ratatui.rs website, docs.rs/ratatui API docs) and crossterm documentation (docs.rs/crossterm).
docs_version: ratatui website/API documentation (widget, layout and backend model as documented there)

## Build system

- ratatui is a library, not a runtime: a plain cargo binary depends on `ratatui` for widgets/layout and a backend crate — `crossterm` is the standard backend (the `ratatui-crossterm` integration), with termion and termwiz as alternatives on narrower platform sets.
- There is no bundler or asset pipeline. The artefact is the cargo binary for the target triple.

## Platform model

- Immediate-mode rendering: each frame, the app builds a widget tree from its state and ratatui diffs it into the terminal buffer. The application owns the event loop: poll/read events from the backend, update state, draw, repeat, on a bounded tick.
- Backends abstract the terminal: crossterm covers Windows (conhost/Windows Terminal) and Unix terminals from one API, including raw mode, the alternate screen, mouse and bracketed paste where the terminal supports them.
- `TestBackend` renders into an in-memory buffer for tests; the buffer's cells are assertable data.
- A terminal is the whole platform contract: no windowing, no mobile lifecycle, no store packaging. SSH serving is a deployment pattern (run the binary on a host, connect a terminal), not a separate target.

## Packaging

- Release is `cargo build --release` per target triple; distribution is the bare binary (plus an installer only if a project adds one outside the framework).

## Signing

- None in the framework. A portable binary carries no store signature; any future installer signing is an user-side distribution step.

## Traps

- Cross-linking is the step `cargo check` cannot prove: an aarch64 build needs `gcc-aarch64-linux-gnu` installed and named as the target linker in `.cargo/config.toml`; the host compiler rejects the aarch64 flags (`-mfix-cortex-a53-843419`). The Windows route from a Linux host is the mingw-w64 GNU target (gcc-mingw-w64-x86-64); the MSVC/cargo-xwin route is unproven on this project.
- Terminal state restoration is the app's responsibility on every exit path, panic included.
- Layout arithmetic on very small terminals produces zero-area rectangles; widgets must tolerate them.
- Unicode width: ratatui measures text with unicode-width semantics; assuming one byte or one char per cell corrupts layouts.
