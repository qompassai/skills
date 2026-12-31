---
name: rust-windows-desktop
description: Build Windows desktop apps in Rust (Dioxus desktop on WebView2) that look, behave and install like real Windows 11 software instead of a website in a window - Fluent-style UI, list/details layouts, dark mode, app icon, no console window, NSIS installer with Start menu entry and uninstaller, version info, a GitHub release pipeline, and a headless screenshot loop to review every screen without opening windows. Use this whenever someone wants a desktop app, Windows app, .exe, installer or GUI tool in Rust, mentions Dioxus, wry, tao or WebView2, says their Rust app "looks like a web app", "doesn't feel native" or "opens a command prompt", or asks for an app icon, setup.exe or release build for a Rust GUI - even if they never say "Windows 11" or "Fluent".
---

# Rust Windows desktop apps that feel native

A webview app feels like "a website in a window" for a handful of concrete reasons: web fonts,
cards floating on a tinted page, rows of identical outlined buttons, a console window flashing up,
a default menu bar, a generic icon, and an install story that is "unzip and run the exe". Each of
those has a native answer. This skill is the full path: project setup, a Windows 11 design system,
desktop layout patterns, a way to *see* every screen without launching the app, icons, the
installer, the release pipeline, and verifying the file people actually download.

The default stack is **Dioxus 0.7 desktop** (Rust UI in RSX, rendered by WebView2 on Windows) and
**dioxus-cli (`dx`) 0.7 NSIS bundles**. WebView2 *is* Chromium, which is why headless Chromium
screenshots are a faithful preview.

## Workflow

Work through these in order; each step has a reference file with the details. Skip what the user
already has, but check it against the same bar.

1. **Window and shell setup** (below) - no console, no default menu, real title/icon/min size.
2. **Design system** - start from `assets/fluent.css`; read `references/design-system.md` before
   writing any UI and `references/anti-patterns.md` before reviewing it.
3. **Layout** - pick the screen patterns from `references/layouts.md` (command bar + list/details,
   InfoBars, status bar, NavigationView-style setup, Settings-style rows, ContentDialog).
4. **Make every screen previewable** - split effects from rendering and add the SSR preview harness
   (`references/preview-harness.md`, `scripts/ui-shots.mjs`). This is what makes design iteration
   possible at all; do it before polishing.
5. **Review loop** - screenshot light, dark and the minimum window size; review against
   `references/review-checklist.md`; fix; repeat at least twice.
6. **Identity** - icon set, product name, version info (`references/packaging.md`,
   `scripts/make_icons.py`).
7. **Installer and release** - `assets/Dioxus.toml`, `assets/release.yml`, `assets/ci.yml`.
8. **Verify the shipped file** - unpack the installer and inspect the exe
   (`scripts/inspect_exe.py`). Configuration lies; the artifact doesn't.

If starting from nothing, `assets/starter/` is a complete small app that already does steps 1-8;
copy it, rename it, and replace the fixture screens with the real ones.

## Never open windows on the user's screen

Don't `cargo run` the GUI or `dx serve` to look at it. On Windows the window appears on top of
whatever the user is doing; under WSL2 the WSLg display is the user's real Windows desktop, so the
same thing happens, repeatedly, every time a build is checked. Use the headless preview
(step 4) to see screens, and tests for logic. If a real window is truly needed, ask first, or use a
virtual display (`xvfb-run`) that the user agreed to install.

## 1. Window and shell setup

```rust
// main.rs
#![cfg_attr(all(windows, not(debug_assertions)), windows_subsystem = "windows")]
use dioxus::desktop::{Config, LogicalSize, WindowBuilder, WindowCloseBehaviour};

fn main() {
    let window = WindowBuilder::new()
        .with_title("Contoso Ledger")                       // the product name, nothing else
        .with_window_icon(my_app::brand::window_icon())     // decoded from assets/icon.png
        .with_inner_size(LogicalSize::new(1280.0, 800.0))
        .with_min_inner_size(LogicalSize::new(1100.0, 700.0));
    let cfg = Config::new()
        .with_window(window)
        .with_menu(None)                                    // no "Window / Edit / Help" bar
        .with_background_color((243, 243, 243, 255))        // no white flash before CSS loads
        .with_close_behaviour(WindowCloseBehaviour::WindowCloses);
    dioxus::LaunchBuilder::desktop().with_cfg(cfg).launch(my_app::ui::app);
}
```

Why each line matters:
- `windows_subsystem = "windows"` stops a console window opening next to the app. Gate it on
  release so `println!` debugging still works in dev builds.
- `with_menu(None)`: Dioxus desktop adds a default menu bar on Windows; no Windows 11 app has one.
- Title = product name only. Live state goes in the title only as a badge, e.g. `(2) Contoso Ledger`.
- Min size: design for it (1100x700 is a good floor); every screen must work at that size.
- Background colour should match `--bg` of the current theme to avoid a flash; if the app follows
  the OS theme, pick the light value or read the theme at startup.
- The window icon is separate from the exe icon; set both (see packaging).
- Put the app logic in a `lib.rs` crate (`my_app::...`) and keep `main.rs` tiny, so tests and the
  preview harness can use the UI without the window.

Dioxus 0.7 defaults worth knowing (checked in `dioxus-desktop` 0.7.10 `config.rs`):
- Release builds already disable the WebView's own right-click menu (Back, Reload, Inspect); don't
  turn it back on. Offer your own menus where they make sense (`oncontextmenu` on a row ->
  `prevent_default()` and open the row's flyout).
- Debug builds open the window **always on top** unless told otherwise - another reason not to
  launch dev builds on someone's screen.
- WebView2 data goes to `%LOCALAPPDATA%\<exe name>` by default, which works for per-user installs.
- On Windows, HTML drag-and-drop (`ondrop`) only works after
  `.with_disable_drag_drop_handler(true)`; file drops otherwise go to the native handler.

## 2. Design system: Windows 11, not a web dashboard

Read `references/design-system.md` for the full token set. The decisions that matter most:

- **Type is the system font.** `"Segoe UI Variable Text", "Segoe UI Variable", "Segoe UI",
  system-ui, sans-serif`; titles use `"Segoe UI Variable Display"`. Don't bundle Inter, Space
  Grotesk or any display face - they are the strongest "web app" signal. The Windows type ramp:
  caption 12/16, body 14/20, body-strong 14/20 600, subtitle 20/28 600, title 28/36 600,
  display 40/52 600. Tabular numerals for anything that lines up.
- **Surfaces are layers, not cards.** Neutral grey base (`#F3F3F3` / dark `#202020`), slightly
  raised layers (`#F9F9F9` / `#272727`), white content surfaces, hairline strokes
  (`rgba(0,0,0,.0578)`). Radius 4 for controls, 8 for surfaces. Shadows only on things that float
  (flyouts, dialogs, toasts).
- **Colour means something.** One accent (the brand colour) for the next action and for
  selection; green/amber/red only for state. A list does not get an accent button per row.
- **Controls are Fluent-shaped.** 32 px buttons with a slightly darker bottom edge, accent buttons
  without a border, subtle (transparent) buttons for toolbars, 40x20 toggles, inputs whose bottom
  edge turns accent on focus, `:focus-visible` rings only for the keyboard.
- **Dark mode follows Windows** via `prefers-color-scheme` (WebView2 reports the OS setting). Dark is
  its own palette (see the reference), not inverted colours.
- **Motion is quiet.** 83-167 ms fades, 250 ms decelerate for flyouts and dialogs, no bouncing, no
  sliding lists, and `prefers-reduced-motion` respected.

`assets/fluent.css` implements all of this (tokens for light and dark, buttons, toggle, inputs,
select, list rows, InfoBar, dialog, flyout menu, toast, status bar, NavigationView, settings rows,
tags, kbd). Copy it into the app (e.g. `src/ui/style.css`, injected with `include_str!` into a
`style { }` element) and build screens from its classes, extending rather than restyling.

## 3. Layout patterns

Read `references/layouts.md`. In short:
- **Main window**: a 48 px command bar (product mark + context on the left, quiet subtle buttons on
  the right), content below. For anything that is "a list of things to act on" use list + details:
  a grouped list on the left (group headers with counts, aligned columns, one action per row,
  the Windows selection pill), a details pane on the right (everything about the selected item and
  all its actions), and a 28 px status bar (connection, device, keyboard hints).
- **State messages** are InfoBars at the top of the content (offline, paused, permission
  problems), not banners in the title bar and not coloured cards.
- **First run** is a NavigationView-style setup: steps listed on the left, one decision per page on
  the right, Back + primary in the bottom right.
- **Settings** are Windows 11 Settings rows: title and description left, control right, grouped
  under small headings, single column.
- **Dialogs** are ContentDialogs: title, body, a footer band with two equal-width buttons on the
  right; destructive actions use the critical colour and say what they do ("Delete 3 files").
- **Empty states** are calm: one line icon, a subtitle, one sentence, one button.

## 4. Make every screen previewable

You cannot judge a UI you cannot see, and you must not open windows on the user's display. The
solution is to render each screen to static HTML with fixture data and screenshot it in headless
Chromium. Read `references/preview-harness.md`; the essentials:

- Split each data-driven screen into a **shell** (creates signals, runs effects: polling, sockets,
  timers, I/O) and a **view** component that renders purely from a state struct of signals. The
  shell ends with `rsx! { MainView { ctx } }`. Behaviour stays identical; the view becomes
  renderable with fake data.
- Add a cargo feature `preview = ["dioxus/ssr"]`, a `ui::preview` module (behind
  `#[cfg(feature = "preview")]`) with realistic fixtures and named scenarios (busy, empty, offline,
  error, dialog open, each wizard step, settings), and an example
  `cargo run --example ui_preview --features preview -- <out_dir>` that writes one HTML file per
  scenario (`VirtualDom::rebuild_in_place()` + `dioxus::ssr::render`; effects and futures never run,
  so no I/O happens).
- `node scripts/ui-shots.mjs <out_dir>` screenshots every scenario in light and dark at
  1280x800 and the minimum size, using Playwright's headless Chromium. Under WSL it maps the real
  Segoe UI Variable font from `C:\Windows\Fonts` so screenshots match Windows; on Windows it is
  native. Add a `just ui-shots` recipe that runs both.

Fixtures should look like the user's real world (names, amounts, file names in the right
language and currency), including long values, so truncation and alignment problems show up.

## 5. Review loop

Look at the screenshots with the image viewer (Read tool) like a demanding product designer, using
`references/review-checklist.md`. Typical first-round problems: columns that don't line up across
groups, a header action that isn't in the action column, text wrapping at the minimum width, two
accent buttons competing, panels whose background runs into the command bar, dark-mode tints that
are too heavy, wordy helper text. Fix, re-render, look again; two rounds minimum, and check every
scenario in both themes before calling it done. When comparing before/after for the user, keep the
old screenshots (render them from the previous commit in a `git worktree`).

## 6-7. Identity, installer, release

Read `references/packaging.md`. Key facts that are easy to get wrong:
- **Icon**: one master PNG (1024 px, transparent corners) -> `scripts/make_icons.py` writes
  `assets/icon.ico` (16, 20, 24, 32, 40, 48, 64, 128, 256) and `assets/icon.png` (256). List the
  .ico in `[bundle] icon` - the first .ico there becomes the exe icon; without one the exe ships
  with the Dioxus logo. Load the PNG for the runtime window icon. A missing small size makes the
  taskbar and Start menu use a blurry downscale.
- **Product name**: dx 0.7 derives the installer name, install folder, Start menu shortcut and
  Add/Remove Programs entry from the **binary name**, Pascal-cased (`contoso-ledger` ->
  "ContosoLedger"); no Dioxus.toml key changes it (only a custom NSIS template). `[application]
  name` sets the exe's ProductName. Name the crate or `[[bin]]` after the product before the first
  release - renaming later leaves users with two installs.
- **Version**: the exe's FileVersion comes from `Cargo.toml` `version`; bump it for every release.
- **Installer**: `dx bundle --platform desktop --release --package-types nsis` with
  `assets/Dioxus.toml` (identifier, publisher, icons, resources, `install_mode = "CurrentUser"` so no
  admin prompt, WebView2 `DownloadBootstrapper` - the default mode embeds a ~170 MB runtime). The
  result installs to `%LOCALAPPDATA%\Programs\<Name>`, adds a Start menu entry and an uninstaller in
  Settings > Apps, and launches without a console. It must be built on Windows (CI runner or PC).
- **Release CI** (`assets/release.yml`): build on `windows-latest`, publish one installer under a
  versioned name *and* a fixed name (`<Name>-Setup.exe`) plus `SHA256SUMS`, so
  `releases/latest/download/<Name>-Setup.exe` is a permanent download link. Release only when the
  version has no tag yet. Use `7z` on the runner, not `unzip` (not on every image).
- **Signing**: unsigned installers trigger SmartScreen ("Windows protected your PC"). Say so, and
  point to Azure Trusted Signing or an OV/EV certificate; dx can sign via `[bundle.windows]
  certificate_thumbprint` or `sign_command`. Never fake it, never commit certificates.

## 8. Verify what ships

Download the artifact the user's users will get (the CI artifact or the release asset), then:
`7z x <installer>` into an empty folder and run `python3 scripts/inspect_exe.py <app.exe>`. Check:
GUI subsystem (no console), FileVersion = the release version, ProductName, every icon size present
and identical to `assets/icon.ico`, no `localhost`, dev URLs or other strings you pass with
`--forbid`, resources you expect are next to the exe, and whether it is signed. Point it at the
extracted app exe, not the setup exe (the setup exe carries NSIS's own icon). The release workflow template repeats the
critical checks so a broken installer never gets published.

## Done means

- [ ] No console window, no default menu, title = product name, min size works.
- [ ] System font only; tokens from `fluent.css`; light and dark both reviewed.
- [ ] Every screen (including empty, error, offline, dialogs, first run, settings) has a preview
      scenario and was reviewed at 1280x800 and the minimum size.
- [ ] Icon set complete; product name chosen; version bumped.
- [ ] Installer builds in CI, installs per-user without admin, and the downloaded file was inspected.
- [ ] The user knows what is still manual (code signing, store listing, real-device test).
