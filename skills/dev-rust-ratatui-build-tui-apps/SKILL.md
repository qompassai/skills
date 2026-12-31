---
name: dev-rust-ratatui-build-tui-apps
description: >-
  Build a ratatui terminal application in Rust: an immediate-mode TUI over crossterm, compiled to native binaries for Windows, Linux x86_64 and Linux aarch64, run directly or over SSH. Covers cargo scaffold and layout, the draw/event loop, widget and state testing with the ratatui test backend, cross-compilation with rustup targets and named target linkers, and terminal restoration on every exit path. Android is not a ratatui app form. Use when scaffolding, extending or cross-compiling a ratatui TUI. Trigger keywords: ratatui, crossterm, Rust TUI, terminal UI, TestBackend.
license: MIT
compatibility: >-
  Requires cargo/rustc on Linux or Windows with the rustup targets and named linkers for each claimed platform (x86_64 and aarch64 Linux, Windows); a real terminal or SSH session runs the binary — Android is not a ratatui app form.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# ratatui — a terminal app as a native binary

One job: a ratatui app — a terminal user interface drawn as an immediate-mode widget tree each frame, driven by a bounded event loop over crossterm, shipped as a plain native binary that runs in a local terminal or over SSH. **Android disposition, plainly:** a ratatui binary is not an Android app. It can be run inside an Android terminal emulator such as Termux, which is a terminal session, not an app form — no APK, no store artefact, no Android lifecycle. This skill does not present Termux execution as Android support. Where the brief needs a real Android app, the routes are `dev-rust-tauri-build-apps` or `dev-rust-dioxus-build-apps`.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | Native `.exe` binary (portable; installer only if the brief adds one) | Terminal app: runs in Windows Terminal / conhost via crossterm |
| Linux x86_64 | Yes | Native binary for `x86_64-unknown-linux-gnu` | Terminal app; also the SSH-served form — the binary runs on the host, the terminal is the client's |
| Linux aarch64 | Yes | Native binary for `aarch64-unknown-linux-gnu` | Same; cross route below |
| Android | N/A | None | Not an app form: execution inside a terminal emulator (e.g. Termux) is a terminal session, not an Android app. Alternatives: `dev-rust-tauri-build-apps`, `dev-rust-dioxus-build-apps` |

## Scaffold

Scaffold as a plain cargo binary (the `ratatui` component templates are an optional starting point, not a dependency of this skill); derive the tree from `work/framework-specs/dev-rust-ratatui-build-tui-apps.md`:

```bash
cargo new my-tui
cd my-tui
cargo add ratatui crossterm
```

Layout of record:

```text
my-tui/
  Cargo.toml        # edition = "2024"; ratatui, crossterm
  src/main.rs       # terminal setup, panic hook, event loop, guaranteed restore
  src/app.rs        # application state and transitions — no terminal I/O
  src/ui.rs         # draw(frame, &state): pure rendering from state
  tests/            # state-transition tests and TestBackend render tests
```

Minimal app of record — the counter the ratatui tutorials lead with; a cold scaffold starts from exactly this and grows it. `src/app.rs`:

```rust
pub struct App {
    pub count: u64,
    pub exit: bool,
}

impl App {
    pub fn new() -> Self {
        Self { count: 0, exit: false }
    }
    pub fn increment(&mut self) {
        self.count += 1;
    }
    pub fn decrement(&mut self) {
        self.count = self.count.saturating_sub(1);
    }
    pub fn quit(&mut self) {
        self.exit = true;
    }
}
```

`src/ui.rs`:

```rust
use ratatui::{widgets::Paragraph, Frame};

use crate::app::App;

pub fn draw(frame: &mut Frame, app: &App) {
    let text = format!("Count: {}\n\nj / Down: increment - k / Up: decrement - q: quit", app.count);
    frame.render_widget(Paragraph::new(text), frame.area());
}
```

`src/main.rs`:

```rust
mod app;
mod ui;

use std::io;

use app::App;
use crossterm::event::{self, Event, KeyCode, KeyEventKind};
use ratatui::{backend::CrosstermBackend, Terminal};

fn main() -> io::Result<()> {
    let mut terminal = ratatui::init();
    let mut app = App::new();
    let result = run(&mut terminal, &mut app);
    ratatui::restore();
    result
}

fn run(terminal: &mut Terminal<CrosstermBackend<io::Stdout>>, app: &mut App) -> io::Result<()> {
    while !app.exit {
        terminal.draw(|frame| ui::draw(frame, app))?;
        if let Event::Key(key) = event::read()? {
            if key.kind == KeyEventKind::Press {
                match key.code {
                    KeyCode::Char('q') => app.quit(),
                    KeyCode::Char('j') | KeyCode::Down => app.increment(),
                    KeyCode::Char('k') | KeyCode::Up => app.decrement(),
                    _ => {}
                }
            }
        }
    }
    Ok(())
}
```

Rules: state transitions are plain functions on `App` and are tested without a terminal; `ui.rs` reads state and draws, it never mutates state and never blocks; all terminal entry (raw mode, alternate screen) and exit (restore on success, error and panic, via a panic hook plus a drop guard) lives in `main.rs`.

## Build, run and test loop

Dev loop: `cargo run` in a real terminal (a TUI cannot be judged from captured stdout), with a small fixed-size test terminal for layout checks. Test loop from day one: `cargo test` covering state transitions, plus render tests using ratatui's `TestBackend` that draw a frame into a fixed buffer and assert on the resulting cells — layout regressions are caught as data, not by eye. Test split: half validation (a key moves the selection, a frame renders the expected title and rows), half adversarial (a resize to 1x1 and to zero-area rects does not panic, a flood of events is bounded by the loop's tick/poll budget, unknown keys change nothing, quit restores the terminal state in the test harness's model).

## Cross-compilation per platform

A ratatui binary is pure Rust plus crossterm; cross-compilation is the ordinary Rust target machinery with no sysroot surprises beyond the linker:

Cross builds link with a target linker named in the app crate's `.cargo/config.toml` — the file's content is part of the scaffold, not an exercise for the reader. Without it the aarch64 build dies in the host compiler (`cc: error: unrecognized command-line option '-mfix-cortex-a53-843419'`), and `cargo check` does not link, so it passes while the build is broken. Install the linkers, write the config, then build:

```bash
sudo apt install gcc-aarch64-linux-gnu    # provides aarch64-linux-gnu-gcc
sudo apt install gcc-mingw-w64-x86-64     # provides x86_64-w64-mingw32-gcc and x86_64-w64-mingw32-dlltool
```

```toml
# my-tui/.cargo/config.toml
[target.aarch64-unknown-linux-gnu]
linker = "aarch64-linux-gnu-gcc"

[target.x86_64-pc-windows-gnu]
linker = "x86_64-w64-mingw32-gcc"
```

```bash
rustup target add x86_64-unknown-linux-gnu aarch64-unknown-linux-gnu x86_64-pc-windows-gnu
cargo build --release --target x86_64-unknown-linux-gnu
cargo build --release --target aarch64-unknown-linux-gnu
cargo build --release --target x86_64-pc-windows-gnu       # the Windows route of record from a Linux host
```

Two routes are deliberately NOT taught as gates. The Windows MSVC route (`cargo xwin build --release --target x86_64-pc-windows-msvc`) is UNPROVEN on this estate: cargo-xwin 0.25.0 installs, but no run here has produced a `.exe` — do not gate a release on it until a run does. The `cross` tool needs Docker/Podman, which the estate does not use (and this seat does not have) — it is a named alternative for container-permitted seats only, never the route of record. Traps: a musl target (`x86_64-unknown-linux-musl`) chosen by accident changes the deployment story — name gnu vs musl per release; crossterm's Windows backend needs no extra setup, but a binary tested only under a Unix pty has not been tested on Windows — run it in Windows Terminal before claiming the platform; terminal restore bugs are release blockers, because a TUI that strands a user's terminal in raw mode has failed its primary contract. No signing applies: a portable binary is not a signed store artefact, and Windows installer signing, if an installer is ever added, is Owner-side.

## Estate defaults

- Code standard: `dev-rust-tiger-style-apply-tiger-style` (Tiger Style: safety first, explicit contracts, named `*_MAX` bounds on loops, queues, retries and payloads, no hidden behaviour). This skill composes it; it does not restate it.
- Minimal change (ponytail, SK-0664): the smallest scaffold and the fewest dependencies that build the named app. No speculative abstraction, no plugin or crate added for a feature the brief does not name.
- Compose the sibling family, do not duplicate it: `dev-rust-fullstack-build-apps` for the general Rust app shape, `dev-rust-testing-write-tests` for the test idiom, and the framework's own `dev-rust-*-work-on` skill for day-to-day framework work.
- Toolchain: Rust edition 2024 in every generated `Cargo.toml` (`edition = "2024"`, workspace values inherited via `*.workspace = true` where a workspace exists). Pin the toolchain in `rust-toolchain.toml` when the brief needs reproducibility; add targets with `rustup target add`, never by hand-editing sysroots.
- Python interop, only when the brief names it: `uv` for Python environments and `maturin` for Rust-to-Python bindings. Neither is a default dependency of a pure Rust app.
- Nix: where the estate pins a toolchain or a system library (WebKitGTK, OpenSSL, Android SDK/NDK), a Nix flake in the *app* repo — never inside this skill — is the pinning route; the skill names the packages, the flake is the app's own file.
- Tests from day one, half validation and half adversarial, wired into the gate below. A platform with no test run is reported untested, not passing.

## Gate

Bounded gate on the host platform, reported from the runs:

```bash
cargo test
cargo clippy -- -D warnings
cargo build --release
# run the binary in a pty at 80x24 and at 20x5, send q, confirm clean exit and a restored terminal
```

A cross target is claimed only when its build command ran for that target; Android is reported N/A.

## Pitfalls

- **Stranded terminal** — panic or early return between entering raw mode and restoring it. Catch: panic hook plus drop guard, both in `main.rs`, tested by the adversarial suite.
- **Logic in the draw function** — state mutated during rendering, untestable and frame-order dependent. Catch: draw reads state; transitions happen in the event handler only.
- **Unbounded event handling** — a paste flood or resize storm starving the loop. Catch: poll with a bounded timeout, drain a bounded number of events per tick, named `*_MAX` constants.
- **Zero-area layout** — `Layout` splits on a tiny terminal producing zero or overflowing rects. Catch: TestBackend cases at the smallest sizes in the gate.
- **Termux sold as Android support** — Catch: the platform table's N/A stands; a terminal session is not an app.

## Dynamic tool loading

Default surface: shell, editor, cargo, rustup. A pty harness loads only for the gate's terminal run.

## Outputs

- Artefact: the ratatui TUI as a native binary for each claimed platform (Windows, Linux x86_64, Linux aarch64), landed in the project tree the procedure names; no Android artefact is produced or claimed.
- Verification: cargo build/test --locked output per claimed target, widget and state tests on the ratatui TestBackend, and terminal-restoration evidence for every exit path.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
