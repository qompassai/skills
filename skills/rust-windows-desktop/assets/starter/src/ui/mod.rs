//! UI root: first run -> main screen <-> settings. State lives in signals owned by the root and
//! the screens; there is no persistence here, add yours where `Prefs` is created.

pub mod icons; // public: a small icon set the app grows into; not every icon is used yet
mod main_screen;
#[cfg(feature = "preview")]
pub mod preview;
mod settings;
mod setup;

use dioxus::prelude::*;

/// The design system, injected once. A copy of `assets/fluent.css`; edit the --accent family.
pub const CSS: &str = include_str!("style.css");

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Screen {
    Main,
    Settings,
}

/// User preferences, provided as context so every screen reads the same signals.
#[derive(Clone, Copy, PartialEq)]
pub struct Prefs {
    pub name: Signal<String>,
    pub auto_refresh: Signal<bool>,
    pub interval_secs: Signal<u32>,
}

impl Prefs {
    /// Create the signals; call once, from a component.
    pub fn use_new(name: &str, auto_refresh: bool) -> Self {
        Prefs {
            name: use_signal(|| name.to_string()),
            auto_refresh: use_signal(|| auto_refresh),
            interval_secs: use_signal(|| 30),
        }
    }
}

/// Fluent toggle switch (40x20). `label` is the accessible name.
#[component]
pub fn Toggle(on: bool, label: String, onchange: EventHandler<bool>) -> Element {
    rsx! {
        button {
            class: if on { "toggle on" } else { "toggle" },
            role: "switch",
            "aria-checked": "{on}",
            "aria-label": "{label}",
            onclick: move |_| onchange.call(!on),
            span { class: "toggle-knob" }
        }
    }
}

pub fn app() -> Element {
    let prefs = Prefs::use_new("", true);
    use_context_provider(|| prefs);
    let setup_done = use_signal(|| false);
    let screen = use_signal(|| Screen::Main);

    rsx! {
        style { "{CSS}" }
        div { class: "app",
            if !setup_done() {
                setup::Setup { done: setup_done }
            } else if screen() == Screen::Settings {
                settings::Settings { screen, setup_done }
            } else {
                main_screen::MainScreen { screen }
            }
        }
    }
}
