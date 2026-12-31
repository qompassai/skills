# Starter

A small Dioxus 0.7 desktop app that looks and installs like Windows 11 software. It is the reference
implementation for the `rust-windows-desktop` skill: copy it, rename it, replace the inbox screens.

## Never open windows while developing

Do not `cargo run` the GUI or `dx serve` to look at it: on Windows the window lands on top of whatever
you are doing, and under WSL2 it appears on your real desktop. Look at screens with the headless
preview instead, and use tests for logic.

## Checks

```
just check        # cargo fmt --check, clippy -D warnings, cargo test (same as CI)
```

Commit `Cargo.lock` (run `cargo generate-lockfile` once); CI uses `--locked`.

## See every screen (no window)

One-time: `npm i -D playwright && npx playwright install chromium`, and copy `scripts/ui-shots.mjs`
from the skill to `scripts/` here.

```
just ui-shots     # renders each scenario to temp/ui-shots/*.html, then screenshots light + dark
                  # at 1280x800 and the 1100x700 minimum into temp/ui-shots/png/
just preview      # HTML only
```

Scenarios live in `src/ui/preview.rs` (busy, empty, offline, dialog, menu, setup 1-3, settings).
Add one whenever you add a screen or state.

## Build the installer

CI does it (see `.github/workflows/release.yml` from the skill): bump `version` in `Cargo.toml`, push to
`main`. To build locally on Windows:

```
cargo install dioxus-cli --version 0.7.10 --locked
just bundle       # dx bundle --platform desktop --release --package-types nsis
```

The installer installs per user (no admin prompt) into `%LOCALAPPDATA%\Programs\<Name>`.

**Name:** dx derives the installer, install folder, Start menu and Add/Remove Programs name from the
Cargo *binary* name, Pascal-cased, so `starter-app` installs as "StarterApp". To get "Starter" before
the first release, rename the crate or add `[[bin]] name = "starter"` (and update `EXE_NAME` in the
release workflow). `[application] name` in `Dioxus.toml` only sets the exe's ProductName.

## Make it yours

1. Rename the crate in `Cargo.toml` and `src/main.rs`; set `APP_NAME` in `src/lib.rs`.
2. `Dioxus.toml`: identifier, publisher, copyright, descriptions.
3. Icons: `python3 scripts/make_icons.py your-master.png assets` (the shipped icons are placeholders).
4. Colour: change only the `--accent` family in `src/ui/style.css`.
5. Replace `src/model.rs` and the screens; keep the shell/view split so previews keep working.
6. After a release build, run `python3 scripts/inspect_exe.py <app.exe> --ico assets/icon.ico`.
