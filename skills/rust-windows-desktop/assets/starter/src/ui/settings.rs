//! Windows 11 Settings pattern: a single column, small group headings, one row per setting with
//! title and description on the left and the control on the right.

use super::icons::{self, Ico};
use super::{Prefs, Screen, Toggle};
use crate::APP_NAME;
use dioxus::prelude::*;

/// Options offered in the refresh interval select.
pub const INTERVALS: [u32; 3] = [15, 30, 60];

#[component]
pub fn Settings(screen: Signal<Screen>, setup_done: Signal<bool>) -> Element {
    let mut screen = screen;
    let mut setup_done = setup_done;
    let version = env!("CARGO_PKG_VERSION");
    let prefs = use_context::<Prefs>();
    let name = (prefs.name)();
    let auto = (prefs.auto_refresh)();
    let secs = (prefs.interval_secs)();

    rsx! {
        div { class: "settings",
            div { class: "settings-head",
                button {
                    class: "btn subtle icon",
                    "aria-label": "Back",
                    onclick: move |_| screen.set(Screen::Main),
                    Ico { svg: icons::ARROW_LEFT }
                }
                h1 { "Settings" }
            }
            div { class: "settings-body",
                section { class: "setting-group",
                    h2 { "Profile" }
                    div { class: "setting-rows",
                        div { class: "setting-row",
                            div { class: "setting-text",
                                div { class: "setting-title", "Display name" }
                                div { class: "setting-desc", "Shown on requests you approve." }
                            }
                            div { class: "setting-control",
                                input {
                                    r#type: "text",
                                    value: "{name}",
                                    "aria-label": "Display name",
                                    oninput: move |e| {
                                        let mut n = prefs.name;
                                        n.set(e.value());
                                    },
                                }
                            }
                        }
                    }
                }
                section { class: "setting-group",
                    h2 { "Sync" }
                    div { class: "setting-rows",
                        div { class: "setting-row",
                            div { class: "setting-text",
                                div { class: "setting-title", "Refresh automatically" }
                                div { class: "setting-desc", "Check for new requests while the app is open." }
                            }
                            div { class: "setting-control auto",
                                Toggle {
                                    on: auto,
                                    label: "Refresh automatically",
                                    onchange: move |v| {
                                        let mut a = prefs.auto_refresh;
                                        a.set(v);
                                    },
                                }
                            }
                        }
                        div { class: "setting-row",
                            div { class: "setting-text",
                                div { class: "setting-title", "Refresh interval" }
                                div { class: "setting-desc", "How often to check when automatic refresh is on." }
                            }
                            div { class: "setting-control",
                                select {
                                    "aria-label": "Refresh interval",
                                    disabled: !auto,
                                    onchange: move |e| {
                                        if let Ok(v) = e.value().parse::<u32>() {
                                            let mut s = prefs.interval_secs;
                                            s.set(v);
                                        }
                                    },
                                    for v in INTERVALS {
                                        option { key: "{v}", value: "{v}", selected: v == secs, "Every {v} seconds" }
                                    }
                                }
                            }
                        }
                    }
                }
                section { class: "setting-group",
                    h2 { "About" }
                    div { class: "setting-rows",
                        div { class: "setting-row",
                            div { class: "setting-text",
                                div { class: "setting-title", "{APP_NAME}" }
                                div { class: "setting-desc", "Version {version}" }
                            }
                        }
                        div { class: "setting-row",
                            div { class: "setting-text",
                                div { class: "setting-title", "First-run setup" }
                                div { class: "setting-desc", "Walk through the welcome steps again." }
                            }
                            div { class: "setting-control auto",
                                button { class: "btn", onclick: move |_| setup_done.set(false), "Run setup again" }
                            }
                        }
                    }
                }
            }
        }
    }
}
