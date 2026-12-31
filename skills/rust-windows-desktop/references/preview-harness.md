# Preview harness: see every screen without opening a window

A desktop UI can't be designed blind, and launching the app to look at it is slow, needs real
data, shows only one state at a time, and puts a window on the user's screen. The harness renders
every screen in every interesting state to static HTML with fixture data (Dioxus server-side
rendering), then screenshots the HTML in headless Chromium. WebView2 is Chromium, so the
screenshots match the app closely (same CSS engine; fonts are mapped, see below).

## Contents
- 1. Split effects from rendering
- 2. The `preview` feature and module
- 3. The example that writes HTML
- 4. Screenshots
- 5. What SSR cannot show
- 6. Comparing before and after

## 1. Split effects from rendering

Dioxus SSR builds the virtual DOM once (`rebuild_in_place`) and serialises it. Effects,
`use_future`, `use_resource` and spawned tasks never run, so a screen that loads its data in an
effect renders empty. Split each data-driven screen in two:

```rust
/// All state the screen renders from. Signals are Copy, so this is cheap to pass around.
#[derive(Clone, Copy)]
pub struct MainCtx {
    pub items: Signal<Vec<Item>>,
    pub selected: Signal<Option<ItemId>>,
    pub online: Signal<bool>,
    pub dialog: Signal<Option<Dialog>>,
}

/// Shell: owns the signals and every side effect (polling, sockets, timers, file I/O).
#[component]
pub fn MainScreen() -> Element {
    let ctx = MainCtx {
        items: use_signal(Vec::new),
        selected: use_signal(|| None),
        online: use_signal(|| true),
        dialog: use_signal(|| None),
    };
    use_future(move || async move {
        loop {
            match api::fetch_items().await {
                Ok(list) => { ctx.items.set(list); ctx.online.set(true); }
                Err(_) => ctx.online.set(false),
            }
            tokio::time::sleep(Duration::from_secs(30)).await;
        }
    });
    rsx! { MainView { ctx } }
}

/// View: renders purely from `ctx`. Event handlers may write signals and call `spawn`
/// (they never run during SSR), but nothing here runs on mount.
#[component]
pub fn MainView(ctx: MainCtx) -> Element { /* all the RSX */ }
```

`#[component]` props must be `PartialEq`; `Signal<T>` is, and a struct of signals can derive it
(`#[derive(Clone, Copy, PartialEq)]`).

Rules that keep the view previewable:
- No `use_effect`/`use_future`/`use_resource` in view components; put them in the shell. If a
  child component needs data (a printer list, a user profile), take it as a prop or from context,
  and let the shell fetch it.
- Read time through a prop or context ("now"), not `SystemTime::now()` inside the view, so ages
  like "2 min ago" are stable in fixtures.
- Business rules (what action a row gets, how a status sentence is worded) live in plain functions
  in a `logic` module with unit tests; the view calls them.

## 2. The `preview` feature and module

Cargo.toml:

```toml
[features]
preview = ["dioxus/ssr"]

[[example]]
name = "ui_preview"
required-features = ["preview"]
```

`src/ui/mod.rs`: `#[cfg(feature = "preview")] pub mod preview;`

`src/ui/preview.rs`:

```rust
use dioxus::prelude::*;

#[derive(Clone, PartialEq)]
pub struct Scenario {
    pub screen: Screen,            // which top-level screen
    pub items: Vec<Item>,
    pub selected: Option<ItemId>,
    pub online: bool,
    pub dialog: Option<Dialog>,
    pub setup_step: usize,
}

pub fn scenarios() -> Vec<(&'static str, Scenario)> {
    vec![
        ("main-busy", busy()),
        ("main-empty", Scenario { items: vec![], ..busy() }),
        ("main-offline", Scenario { online: false, ..busy() }),
        ("main-dialog", Scenario { dialog: Some(Dialog::Delete(id("r-104"))), ..busy() }),
        ("setup-1", setup(0)), ("setup-2", setup(1)), ("setup-3", setup(2)),
        ("settings", Scenario { screen: Screen::Settings, ..busy() }),
    ]
}

#[component]
fn PreviewRoot(sc: Scenario) -> Element {
    let ctx = MainCtx {
        items: use_signal(|| sc.items.clone()),
        selected: use_signal(|| sc.selected.clone()),
        online: use_signal(|| sc.online),
        dialog: use_signal(|| sc.dialog.clone()),
    };
    rsx! {
        div { class: "app",
            match sc.screen {
                Screen::Main => rsx! { MainView { ctx } },
                Screen::Settings => rsx! { SettingsView { /* fixture props */ } },
                Screen::Setup => rsx! { SetupView { step: sc.setup_step } },
            }
        }
    }
}

pub fn render_html(sc: &Scenario) -> String {
    let mut vdom = VirtualDom::new_with_props(PreviewRoot, PreviewRootProps { sc: sc.clone() });
    vdom.rebuild_in_place();
    let body = dioxus::ssr::render(&vdom);
    format!("<!doctype html><html><head><meta charset=\"utf-8\"><style>{}</style></head><body>{body}</body></html>",
            super::CSS)
}
```

The app's real root must embed the CSS the same way (`const CSS: &str = include_str!("style.css");`
and `style { {CSS} }`), so the preview and the app share one stylesheet. If the app loads CSS with
`asset!()` + `document::Stylesheet`, also keep an `include_str!` copy for the preview, or read the
file in `render_html`.

Fixtures: write them like real data from the user's world - real-looking names, amounts in the
right currency, file names, timestamps relative to a fixed "now", a long name that must truncate,
an item in every state, a selected item. Generic "Item 1" fixtures hide exactly the problems the
review is for.

Screens that would fetch data in production (a device list, a profile) can read a `Fixture`
context in preview builds: the preview root provides it with `use_context_provider`, the
component reads `try_use_context::<Fixture>()` under `#[cfg(feature = "preview")]` and falls back
to its real loader otherwise.

## 3. The example that writes HTML

`examples/ui_preview.rs`:

```rust
fn main() {
    let out = std::env::args().nth(1).expect("usage: ui_preview <out_dir>");
    std::fs::create_dir_all(&out).unwrap();
    for (name, sc) in my_app::ui::preview::scenarios() {
        let path = std::path::Path::new(&out).join(format!("{name}.html"));
        std::fs::write(&path, my_app::ui::preview::render_html(&sc)).unwrap();
        println!("{}", path.display());
    }
}
```

If the app reads config or writes logs at startup, give the example an env var that keeps it away
from the real data folder (e.g. `MYAPP_NO_LOG=1`).

Add a test (under the feature) that every scenario renders and contains a marker string, so a
broken preview fails CI instead of producing a blank screenshot.

## 4. Screenshots

`scripts/ui-shots.mjs` screenshots every `*.html` in a folder with Playwright's headless Chromium:
light and dark at 1280x800 plus each page at the minimum window size.

```just
ui-shots *args:
    cargo run --example ui_preview --features preview -- target/ui-preview
    node tools/ui-shots.mjs target/ui-preview {{args}}
```

Setup once per machine: `npm i -D playwright && npx playwright install chromium` in a `tools/`
folder (or anywhere the script can resolve `playwright` from), or set `PLAYWRIGHT_MODULE` to an
existing install.

Fonts: on Windows, Chromium finds Segoe UI Variable itself. Under WSL the script maps
`/mnt/c/Windows/Fonts/SegUIVar.ttf` (and Cascadia Mono / Consolas) with `@font-face` rules it
injects into the page - preview only, never in the app CSS. On plain Linux or macOS without
those files the screenshots fall back to another sans-serif: spacing will be close but not exact;
say so when showing them.

Look at the PNGs with the Read tool (it displays images). Check both themes and the minimum size.

## 5. What SSR cannot show

- Hover, focus, pressed states and animations: render them as scenarios by forcing the state
  (e.g. a `menu_open` field that renders the flyout open, a `hover` class you add in the fixture),
  or check them in the CSS by reading it.
- Real scrolling and layout of very long lists: add a scenario with 200+ rows; screenshot shows
  the first viewport, which is what matters for the overflow and sticky headers.
- Native parts: window frame, title bar, taskbar icon, installer. Those are checked in packaging
  (`inspect_exe.py`) and, if the user can, by installing on a Windows machine.
- Dioxus desktop-only APIs (`use_window`, `eval` results) don't exist in SSR; keep their use in the
  shell.

## 6. Comparing before and after

When redesigning, render the old version too: `git worktree add ../app-before <old-commit>`, run
its preview (add the harness there temporarily if it didn't exist), and keep both PNG sets.
Showing the user a side-by-side (or a slider page) makes the change concrete and catches
regressions you would otherwise argue about from memory.
