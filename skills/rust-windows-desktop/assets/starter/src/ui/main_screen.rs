//! Main window: command bar, grouped list, details pane, InfoBar, status bar, ContentDialog.
//!
//! Split for previewability (see references/preview-harness.md):
//! - `MainScreen` is the **shell**: creates the state, runs the effects (the refresh timer) and
//!   renders `MainView`. It is the only place with side effects.
//! - `MainView` renders purely from `MainCtx` (signals) with no I/O, so the preview harness can
//!   build the same state from fixtures and render it to static HTML.

use super::icons::{self, Ico};
use super::{Prefs, Screen, Toggle};
use crate::model::{self, Item, Status};
use crate::APP_NAME;
use dioxus::prelude::*;
use std::time::Duration;

/// Starting state of the main screen: the demo data in the app, fixtures in the preview.
#[derive(Clone, PartialEq)]
pub struct MainInit {
    pub items: Vec<Item>,
    pub selected: Option<u32>,
    pub online: bool,
    /// Open the delete confirmation for this item.
    pub confirm_delete: Option<u32>,
    /// Open the row menu of this item.
    pub menu_open: Option<u32>,
}

impl MainInit {
    pub fn demo() -> Self {
        MainInit {
            items: model::demo_items(),
            selected: None,
            online: true,
            confirm_delete: None,
            menu_open: None,
        }
    }
}

/// Everything the view reads and the handlers change. All fields are signals, so the struct is
/// `Copy` and can be passed to components and captured by any closure.
#[derive(Clone, Copy, PartialEq)]
pub struct MainCtx {
    pub items: Signal<Vec<Item>>,
    pub selected: Signal<Option<u32>>,
    pub menu: Signal<Option<u32>>,
    pub confirm: Signal<Option<u32>>,
    pub online: Signal<bool>,
    pub screen: Signal<Screen>,
}

impl MainCtx {
    /// Create the signals; call once from a component.
    pub fn use_new(init: MainInit, screen: Signal<Screen>) -> Self {
        MainCtx {
            items: use_signal(|| init.items.clone()),
            selected: use_signal(|| init.selected),
            menu: use_signal(|| init.menu_open),
            confirm: use_signal(|| init.confirm_delete),
            online: use_signal(|| init.online),
            screen,
        }
    }

    fn order(self) -> Vec<u32> {
        model::flat_order(&self.items.read())
    }

    fn select(mut self, id: Option<u32>) {
        self.selected.set(id);
    }

    fn step(mut self, delta: i32) {
        let next = model::step_selection(&self.order(), *self.selected.peek(), delta);
        self.selected.set(next);
        self.menu.set(None);
    }

    fn open_menu(mut self, id: u32) {
        self.selected.set(Some(id));
        self.menu.set(Some(id));
    }

    fn toggle_menu(mut self, id: u32) {
        let open = *self.menu.peek() == Some(id);
        self.selected.set(Some(id));
        self.menu.set(if open { None } else { Some(id) });
    }

    fn close_menu(mut self) {
        self.menu.set(None);
    }

    /// Move an item one step forward (Approve, Complete).
    fn act(mut self, id: u32) {
        model::advance(&mut self.items.write(), id);
        self.menu.set(None);
    }

    fn reopen(mut self, id: u32) {
        if let Some(item) = self.items.write().iter_mut().find(|i| i.id == id) {
            item.status = Status::InProgress;
        }
        self.menu.set(None);
    }

    fn ask_delete(mut self, id: u32) {
        self.menu.set(None);
        self.confirm.set(Some(id));
    }

    fn cancel_delete(mut self) {
        self.confirm.set(None);
    }

    fn delete(mut self, id: u32) {
        let next = model::selection_after_removal(&self.order(), id);
        self.items.write().retain(|i| i.id != id);
        if *self.selected.peek() == Some(id) {
            self.selected.set(next);
        }
        self.confirm.set(None);
        self.menu.set(None);
    }

    fn add_demo(mut self) {
        let id = self.items.read().iter().map(|i| i.id).max().unwrap_or(0) + 1;
        self.items.write().push(Item {
            id,
            reference: format!("REQ-{}", 1042 + id),
            name: "New request".into(),
            owner: "You".into(),
            amount_cents: 2_500,
            age_min: 0,
            status: Status::NeedsAttention,
            note: None,
        });
        self.selected.set(Some(id));
    }

    /// Fake refresh: everything gets a minute older. Replace with your data source.
    fn refresh(mut self) {
        for item in self.items.write().iter_mut() {
            item.age_min += 1;
        }
    }

    fn retry(mut self) {
        self.online.set(true);
        self.refresh();
    }
}

/// Shell: owns the state and the effects, renders the view.
#[component]
pub fn MainScreen(screen: Signal<Screen>) -> Element {
    let prefs = use_context::<Prefs>();
    let ctx = MainCtx::use_new(MainInit::demo(), screen);
    // Effects belong here, never in `MainView`: a timer standing in for polling a server.
    // Replace with a real connectivity check that sets `ctx.online`.
    use_future(move || async move {
        loop {
            let secs = u64::from(*prefs.interval_secs.peek()).max(5);
            tokio::time::sleep(Duration::from_secs(secs)).await;
            if *prefs.auto_refresh.peek() {
                ctx.refresh();
            }
        }
    });
    rsx! { MainView { ctx } }
}

/// Label for the "received" property: `just now` or `12 min ago`.
pub fn ago(minutes: u32) -> String {
    if minutes == 0 {
        "just now".into()
    } else {
        format!("{} ago", model::format_age(minutes))
    }
}

/// Tag colour per status.
pub fn status_tag(status: Status) -> &'static str {
    match status {
        Status::NeedsAttention => "tag warning",
        Status::InProgress => "tag accent",
        Status::Done => "tag success",
    }
}

#[component]
pub fn MainView(ctx: MainCtx) -> Element {
    let prefs = use_context::<Prefs>();
    let mut screen = ctx.screen;
    let items: Vec<Item> = ctx.items.read().clone();
    let groups = model::group_items(&items);
    let order = model::flat_order(&items);
    let selected = (ctx.selected)();
    let selected_item: Option<Item> =
        selected.and_then(|id| items.iter().find(|i| i.id == id).cloned());
    let menu = (ctx.menu)();
    let confirm_item: Option<Item> =
        (ctx.confirm)().and_then(|id| items.iter().find(|i| i.id == id).cloned());
    let online = (ctx.online)();
    let open_count = items.iter().filter(|i| i.status != Status::Done).count();
    let total = items.len();
    let auto = (prefs.auto_refresh)();

    rsx! {
        div {
            class: "shell",
            tabindex: "0",
            // Focus the shell so the keyboard shortcuts work from the first moment.
            onmounted: move |e| {
                spawn(async move {
                    let _ = e.set_focus(true).await;
                });
            },
            onclick: move |_| ctx.close_menu(),
            onkeydown: move |e: KeyboardEvent| {
                if ctx.confirm.peek().is_some() {
                    if e.key() == Key::Escape {
                        ctx.cancel_delete();
                    }
                    return;
                }
                match e.key() {
                    Key::ArrowDown => {
                        e.prevent_default();
                        ctx.step(1);
                    }
                    Key::ArrowUp => {
                        e.prevent_default();
                        ctx.step(-1);
                    }
                    Key::Delete => {
                        if let Some(id) = *ctx.selected.peek() {
                            ctx.ask_delete(id);
                        }
                    }
                    Key::F5 => ctx.refresh(),
                    Key::Escape => {
                        ctx.close_menu();
                        ctx.select(None);
                    }
                    _ => {}
                }
            },

            // ---- command bar ----
            div { class: "cmdbar",
                div { class: "brand",
                    span { class: "mark", Ico { svg: icons::DOC } }
                    span { class: "brand-name", "{APP_NAME}" }
                }
                button { class: "btn subtle", onclick: move |_| ctx.add_demo(),
                    Ico { svg: icons::PLUS }
                    "New request"
                }
                button { class: "btn subtle", onclick: move |_| ctx.refresh(),
                    Ico { svg: icons::REFRESH }
                    "Refresh"
                }
                div { class: "cmd-item",
                    "Auto refresh"
                    Toggle {
                        on: auto,
                        label: "Auto refresh",
                        onchange: move |v| {
                            let mut a = prefs.auto_refresh;
                            a.set(v);
                        },
                    }
                }
                button {
                    class: "btn subtle icon",
                    "aria-label": "Settings",
                    onclick: move |_| screen.set(Screen::Settings),
                    Ico { svg: icons::SETTINGS }
                }
            }

            div { class: "body",
                div { class: "content",
                    // ---- state messages: InfoBars, never banners in the title bar ----
                    div { class: "infobars",
                        if !online {
                            InfoBar {
                                kind: "warning",
                                icon: icons::WIFI_OFF,
                                title: "You're offline",
                                message: "Showing the last synced requests. Changes sync when the connection returns.",
                                button { class: "btn sm", onclick: move |_| ctx.retry(), "Retry" }
                            }
                        }
                    }

                    // ---- grouped list ----
                    div { class: "list", role: "grid",
                        if items.is_empty() {
                            div { class: "empty",
                                Ico { svg: icons::TRAY }
                                h2 { "Nothing to review" }
                                p { "New requests show up here as they arrive." }
                                button { class: "btn", onclick: move |_| ctx.add_demo(),
                                    Ico { svg: icons::PLUS }
                                    "New request"
                                }
                            }
                        } else {
                            div { class: "cols-head",
                                span { "Request" }
                                span { "user" }
                                span { class: "cell end", "Amount" }
                                span { class: "cell end", "Age" }
                                span {}
                                span {}
                            }
                            for (gi, g) in groups.iter().enumerate() {
                                div { key: "{gi}", class: "group",
                                    div { class: "group-head",
                                        span { class: if g.status == Status::NeedsAttention { "group-title attention" } else { "group-title" },
                                            {g.status.group_title()}
                                        }
                                        span { class: "group-count", "{g.items.len()}" }
                                    }
                                    for item in g.items.iter() {
                                        ItemRow {
                                            key: "{item.id}",
                                            ctx,
                                            item: (*item).clone(),
                                            selected: selected == Some(item.id),
                                            menu_open: menu == Some(item.id),
                                            up: order.len() > 3 && order.iter().position(|&i| i == item.id).is_some_and(|p| p + 2 >= order.len()),
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
                DetailsPane { ctx, item: selected_item }
            }

            // ---- status bar: connection on the left, keyboard hints on the right ----
            div { class: "statusbar",
                span { class: "sb-item",
                    span { class: if online { "dot success" } else { "dot warning" } }
                    if online { "Connected" } else { "Offline" }
                }
                span { class: "sb-item", "{open_count} open of {total}" }
                div { class: "sb-keys",
                    span { class: "sb-key", kbd { "\u{2191}" } kbd { "\u{2193}" } "Select" }
                    span { class: "sb-key", kbd { "Del" } "Delete" }
                    span { class: "sb-key", kbd { "F5" } "Refresh" }
                }
            }

            // ---- ContentDialog: destructive confirm ----
            if let Some(item) = confirm_item {
                div { class: "smoke", onclick: move |_| ctx.cancel_delete(),
                    div {
                        class: "dialog",
                        role: "alertdialog",
                        "aria-modal": "true",
                        onclick: move |e| e.stop_propagation(),
                        div { class: "dialog-body",
                            h2 { "Delete {item.reference}?" }
                            p { "\u{201C}{item.name}\u{201D} and its note will be removed. This can't be undone." }
                        }
                        div { class: "dialog-footer",
                            button { class: "btn", onclick: move |_| ctx.cancel_delete(), "Cancel" }
                            button { class: "btn danger-fill", onclick: move |_| ctx.delete(item.id), "Delete request" }
                        }
                    }
                }
            }
        }
    }
}

/// InfoBar: icon, bold title, message, optional action (children).
#[component]
fn InfoBar(
    kind: &'static str,
    icon: &'static str,
    title: &'static str,
    message: &'static str,
    children: Element,
) -> Element {
    rsx! {
        div { class: "infobar {kind}", role: "status",
            Ico { svg: icon }
            div { class: "infobar-body",
                span { class: "infobar-title", "{title}" }
                span { class: "infobar-msg", "{message}" }
            }
            div { class: "infobar-action", {children} }
        }
    }
}

#[component]
fn ItemRow(ctx: MainCtx, item: Item, selected: bool, menu_open: bool, up: bool) -> Element {
    let id = item.id;
    let done = item.status == Status::Done;
    let mut class = String::from("row");
    if selected {
        class.push_str(" selected");
    }
    if menu_open {
        class.push_str(" menu-open");
    }
    if done {
        class.push_str(" compact");
    }
    let amount = model::format_amount(item.amount_cents);
    let age = model::format_age(item.age_min);
    let action = item.status.action_label();

    rsx! {
        div {
            class: "{class}",
            role: "row",
            "aria-selected": "{selected}",
            onclick: move |_| ctx.select(Some(id)),
            oncontextmenu: move |e| {
                e.prevent_default();
                ctx.open_menu(id);
            },
            div { class: "cell",
                div { class: if done { "truncate" } else { "cell-title truncate" }, "{item.name}" }
                if !done {
                    div { class: "cell-sub truncate", "{item.reference}" }
                }
            }
            div { class: "cell truncate", "{item.owner}" }
            div { class: "cell end", "{amount}" }
            div { class: "cell end muted", "{age}" }
            div { class: "cell",
                if let Some(label) = action {
                    button {
                        class: "btn sm block",
                        onclick: move |e: MouseEvent| {
                            e.stop_propagation();
                            ctx.act(id);
                        },
                        "{label}"
                    }
                }
            }
            // The ⋯ button is only visible on hover / selection (CSS); the same menu opens on right-click.
            div { class: "row-more menu-anchor",
                button {
                    class: "btn subtle icon sm",
                    "aria-label": "More actions",
                    onclick: move |e: MouseEvent| {
                        e.stop_propagation();
                        ctx.toggle_menu(id);
                    },
                    Ico { svg: icons::MORE }
                }
                if menu_open {
                    div {
                        class: if up { "menu up" } else { "menu" },
                        role: "menu",
                        onclick: move |e| e.stop_propagation(),
                        if let Some(label) = action {
                            button { class: "menu-item", onclick: move |_| ctx.act(id),
                                Ico { svg: icons::CHECK }
                                "{label}"
                            }
                        }
                        if done {
                            button { class: "menu-item", onclick: move |_| ctx.reopen(id),
                                Ico { svg: icons::UNDO }
                                "Reopen"
                            }
                        }
                        div { class: "menu-sep" }
                        button { class: "menu-item danger", onclick: move |_| ctx.ask_delete(id),
                            Ico { svg: icons::TRASH }
                            "Delete\u{2026}"
                        }
                    }
                }
            }
        }
    }
}

/// Everything about the selected item and all of its actions.
#[component]
fn DetailsPane(ctx: MainCtx, item: Option<Item>) -> Element {
    let Some(item) = item else {
        return rsx! {
            div { class: "pane",
                div { class: "pane-inner",
                    p { class: "muted", "Select a request to see its details." }
                }
            }
        };
    };
    let id = item.id;
    let amount = model::format_amount(item.amount_cents);
    let received = ago(item.age_min);
    let action = item.status.action_label();
    let tag = status_tag(item.status);

    rsx! {
        div { class: "pane",
            div { class: "pane-inner",
                div { class: "pane-section",
                    span { class: "t-caption muted", "{item.reference}" }
                    h2 { class: "t-subtitle", "{item.name}" }
                    div { span { class: "{tag}", {item.status.group_title()} } }
                }
                div { class: "pane-section",
                    h3 { "Details" }
                    dl { class: "props",
                        dt { "user" }
                        dd { "{item.owner}" }
                        dt { "Amount" }
                        dd { class: "t-body-strong", "{amount}" }
                        dt { "Received" }
                        dd { "{received}" }
                    }
                }
                if let Some(note) = item.note.clone() {
                    div { class: "pane-section",
                        h3 { "Note" }
                        p { "{note}" }
                    }
                }
                hr { class: "rule" }
                div { class: "pane-actions",
                    if let Some(label) = action {
                        button { class: "btn accent", onclick: move |_| ctx.act(id), "{label}" }
                    }
                    if item.status == Status::Done {
                        button { class: "pane-action", onclick: move |_| ctx.reopen(id),
                            Ico { svg: icons::UNDO }
                            "Reopen"
                        }
                    }
                    button { class: "pane-action danger", onclick: move |_| ctx.ask_delete(id),
                        Ico { svg: icons::TRASH }
                        "Delete\u{2026}"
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
    fn ago_reads_naturally() {
        assert_eq!(ago(0), "just now");
        assert_eq!(ago(5), "5 min ago");
        assert_eq!(ago(180), "3 h ago");
    }

    #[test]
    fn every_status_has_a_tag() {
        for s in Status::ALL {
            assert!(status_tag(s).starts_with("tag "));
        }
    }
}
