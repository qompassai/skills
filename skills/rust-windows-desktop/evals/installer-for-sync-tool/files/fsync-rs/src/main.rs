use dioxus::prelude::*;

fn main() {
    dioxus::launch(App);
}

#[derive(Clone, PartialEq)]
struct Pair {
    local: String,
    remote: String,
    last_sync: String,
    pending: u32,
}

#[component]
fn App() -> Element {
    let pairs = use_signal(|| {
        vec![
            Pair { local: r"D:\Scans".into(), remote: r"\\nas\scans".into(), last_sync: "2 min ago".into(), pending: 0 },
            Pair { local: r"D:\Invoices\2026".into(), remote: r"\\nas\accounts\invoices".into(), last_sync: "1 h ago".into(), pending: 14 },
        ]
    });
    rsx! {
        style { {include_str!("style.css")} }
        main {
            h1 { "Folder sync" }
            for p in pairs.read().iter().cloned() {
                section { class: "pair",
                    div { class: "paths", "{p.local}  →  {p.remote}" }
                    div { class: "meta", "Last sync {p.last_sync} · {p.pending} files waiting" }
                    button { "Sync now" }
                }
            }
        }
    }
}
