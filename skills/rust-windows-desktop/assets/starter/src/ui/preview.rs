//! Dev-only UI preview harness (`--features preview`). Renders each screen with realistic fixture
//! data to a static HTML document via SSR so it can be screenshotted in headless Chromium without
//! opening a window. See `just ui-shots` and references/preview-harness.md.
//!
//! Nothing here performs I/O: the VirtualDom is built once (`rebuild_in_place`) and rendered;
//! futures, effects and `onmounted` handlers never run.

use super::main_screen::{MainCtx, MainInit, MainView};
use super::settings::Settings;
use super::setup::Setup;
use super::{Prefs, Screen, CSS};
use crate::model::{Item, Status};
use dioxus::prelude::*;

/// One renderable screen state.
#[derive(Clone, PartialEq)]
pub enum Scenario {
    Main(MainInit),
    Setup { step: usize },
    Settings,
}

#[allow(clippy::too_many_arguments)]
fn item(
    id: u32,
    reference: &str,
    name: &str,
    owner: &str,
    cents: i64,
    age_min: u32,
    status: Status,
    note: Option<&str>,
) -> Item {
    Item {
        id,
        reference: reference.into(),
        name: name.into(),
        owner: owner.into(),
        amount_cents: cents,
        age_min,
        status,
        note: note.map(String::from),
    }
}

/// A busy inbox: varied names including very long ones, wide amounts, every status.
pub fn busy_items() -> Vec<Item> {
    use Status::*;
    vec![
        item(1, "REQ-1042", "Conference travel and accommodation, Lisbon (three delegates)", "Maya Chen", 184_250, 42, NeedsAttention, Some("Flights for three people plus two hotel nights. Quote attached to the original thread; needs sign-off before Friday.")),
        item(2, "REQ-1041", "Replacement monitors (4)", "Tomas Reyes", 96_000, 125, NeedsAttention, None),
        item(3, "REQ-1040", "Emergency plumbing call-out", "Dariusz Wojcik", 41_875, 6, NeedsAttention, Some("Water in the basement store room.")),
        item(4, "REQ-1038", "Annual software licence renewal", "Priya Nair", 12_900, 18, InProgress, None),
        item(5, "REQ-1037", "Onboarding laptops for the autumn intake of the design and research teams", "Amelie Laurent", 1_245_000, 340, InProgress, None),
        item(6, "REQ-1036", "Office plants", "Tomas Reyes", 8_400, 95, InProgress, Some("Swap the three dead ones in reception.")),
        item(7, "REQ-1035", "Team lunch", "Maya Chen", 6_480, 260, Done, None),
        item(8, "REQ-1034", "Printer toner", "Priya Nair", 15_995, 410, Done, None),
        item(9, "REQ-1033", "Courier, parcel to Osaka", "Ken Watanabe", 2_350, 505, Done, None),
        item(10, "REQ-1032", "Standing desk converter", "Amelie Laurent", 34_900, 640, Done, None),
    ]
}

fn init(items: Vec<Item>) -> MainInit {
    MainInit {
        items,
        selected: None,
        online: true,
        confirm_delete: None,
        menu_open: None,
    }
}

/// Named scenarios, in the order they are rendered. Names become file names: keep them stable.
pub fn scenarios() -> Vec<(&'static str, Scenario)> {
    let busy = init(busy_items());
    vec![
        (
            "main-busy",
            Scenario::Main(MainInit {
                selected: Some(1),
                ..busy.clone()
            }),
        ),
        (
            "main-done-selected",
            Scenario::Main(MainInit {
                selected: Some(7),
                ..busy.clone()
            }),
        ),
        (
            "main-menu",
            Scenario::Main(MainInit {
                selected: Some(4),
                menu_open: Some(4),
                ..busy.clone()
            }),
        ),
        ("main-empty", Scenario::Main(init(vec![]))),
        (
            "main-offline",
            Scenario::Main(MainInit {
                online: false,
                selected: Some(2),
                ..busy.clone()
            }),
        ),
        (
            "main-dialog",
            Scenario::Main(MainInit {
                selected: Some(2),
                confirm_delete: Some(2),
                ..busy
            }),
        ),
        ("setup-1", Scenario::Setup { step: 0 }),
        ("setup-2", Scenario::Setup { step: 1 }),
        ("setup-3", Scenario::Setup { step: 2 }),
        ("settings", Scenario::Settings),
    ]
}

#[component]
fn PreviewMain(init: MainInit, screen: Signal<Screen>) -> Element {
    let ctx = MainCtx::use_new(init, screen);
    rsx! { MainView { ctx } }
}

#[component]
fn PreviewRoot(scenario: Scenario) -> Element {
    let name = if matches!(scenario, Scenario::Setup { step: 0 }) {
        ""
    } else {
        "Maya"
    };
    let prefs = Prefs::use_new(name, true);
    use_context_provider(|| prefs);
    let screen = use_signal(|| Screen::Main);
    let done = use_signal(|| false);
    let body = match scenario {
        Scenario::Main(init) => rsx! { PreviewMain { init, screen } },
        Scenario::Setup { step } => rsx! { Setup { done, initial_step: step } },
        Scenario::Settings => rsx! { Settings { screen, setup_done: done } },
    };
    rsx! {
        div { class: "app", {body} }
    }
}

/// Render one scenario to a complete HTML document (same CSS string as the app).
pub fn render_html(scenario: &Scenario) -> String {
    let mut vdom = VirtualDom::new_with_props(
        PreviewRoot,
        PreviewRootProps {
            scenario: scenario.clone(),
        },
    );
    vdom.rebuild_in_place();
    let body = dioxus::ssr::render(&vdom);
    format!("<!doctype html><html><head><meta charset=\"utf-8\"><style>{CSS}</style></head><body>{body}</body></html>")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn every_scenario_renders_html() {
        for (name, sc) in scenarios() {
            let html = render_html(&sc);
            assert!(
                html.contains("<body>") && html.len() > CSS.len() + 200,
                "{name} rendered empty"
            );
        }
    }

    #[test]
    fn scenario_names_are_unique() {
        let names: Vec<_> = scenarios().iter().map(|(n, _)| *n).collect();
        let mut sorted = names.clone();
        sorted.sort();
        sorted.dedup();
        assert_eq!(names.len(), sorted.len());
    }

    #[test]
    fn main_scenarios_show_their_state() {
        let all = scenarios();
        let html = |n: &str| render_html(&all.iter().find(|(k, _)| *k == n).unwrap().1);
        assert!(html("main-offline").contains("offline"));
        assert!(html("main-dialog").contains("alertdialog"));
        assert!(html("main-empty").contains("Nothing to review"));
        assert!(html("main-busy").contains("Needs attention"));
        assert!(html("setup-2").contains("Refresh automatically"));
    }
}
