//! First run, NavigationView style: steps listed on the left, one decision per page on the right,
//! Back + primary in the bottom-right footer. Three steps: name, sync, finish.

use super::icons::{self, Ico};
use super::{Prefs, Toggle};
use crate::APP_NAME;
use dioxus::prelude::*;

const STEPS: [&str; 3] = ["Your name", "Keeping up to date", "Ready"];

/// Can the user leave this step? (Pure, so it is unit-tested.)
pub fn can_continue(step: usize, name: &str) -> bool {
    step != 0 || !name.trim().is_empty()
}

#[component]
pub fn Setup(done: Signal<bool>, #[props(default = 0)] initial_step: usize) -> Element {
    let mut done = done;
    let prefs = use_context::<Prefs>();
    let mut step = use_signal(|| initial_step);
    let name = (prefs.name)();
    let trimmed = name.trim().to_string();
    let auto = (prefs.auto_refresh)();
    let secs = (prefs.interval_secs)();
    let cur = step();
    let last = cur == STEPS.len() - 1;
    let ok = can_continue(cur, &name);

    rsx! {
        div { class: "nav-setup",
            div { class: "nav-side",
                div { class: "nav-brand",
                    span { class: "mark", Ico { svg: icons::DOC } }
                    "{APP_NAME}"
                }
                ol { class: "nav-steps",
                    for (i, title) in STEPS.iter().enumerate() {
                        li {
                            key: "{i}",
                            class: if i == cur { "nav-step current" } else if i < cur { "nav-step done" } else { "nav-step" },
                            span { class: "nav-step-num",
                                if i < cur { Ico { svg: icons::CHECK } } else { "{i + 1}" }
                            }
                            "{title}"
                        }
                    }
                }
            }
            div { class: "nav-main",
                div { class: "nav-content",
                    div { class: "nav-content-inner",
                        if cur == 0 {
                            h1 { "Welcome to {APP_NAME}" }
                            p { class: "lead", "Tell us what to call you. You can change it later in Settings." }
                            div { class: "field",
                                label { class: "field-label", r#for: "setup-name", "Display name" }
                                input {
                                    id: "setup-name",
                                    r#type: "text",
                                    placeholder: "For example, Maya",
                                    value: "{name}",
                                    oninput: move |e| {
                                        let mut n = prefs.name;
                                        n.set(e.value());
                                    },
                                }
                            }
                        } else if cur == 1 {
                            h1 { "Keep requests up to date" }
                            p { class: "lead", "{APP_NAME} can check for new requests in the background." }
                            div { class: "setting-rows",
                                div { class: "setting-row",
                                    div { class: "setting-text",
                                        div { class: "setting-title", "Refresh automatically" }
                                        div { class: "setting-desc", "Pulls in new requests while the app is open." }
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
                            }
                        } else {
                            h1 { "You're all set" }
                            p { class: "lead",
                                if trimmed.is_empty() { "Your inbox is ready." } else { "Your inbox is ready, {trimmed}." }
                            }
                            div { class: "setting-rows",
                                div { class: "setting-row",
                                    div { class: "setting-text", div { class: "setting-title", "Automatic refresh" } }
                                    span { class: if auto { "tag success" } else { "tag" },
                                        if auto { "Every {secs} seconds" } else { "Off" }
                                    }
                                }
                            }
                        }
                    }
                }
                div { class: "nav-footer",
                    if cur > 0 {
                        button { class: "btn", onclick: move |_| step.set(cur - 1), "Back" }
                    }
                    button {
                        class: "btn accent",
                        disabled: !ok,
                        onclick: move |_| {
                            if last { done.set(true) } else { step.set(cur + 1) }
                        },
                        if last { "Get started" } else { "Next" }
                    }
                }
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn name_step_needs_a_name() {
        assert!(!can_continue(0, ""));
        assert!(!can_continue(0, "   "));
        assert!(can_continue(0, "Maya"));
        assert!(can_continue(1, ""));
    }
}
