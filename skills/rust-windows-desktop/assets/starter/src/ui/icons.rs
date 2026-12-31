//! Inline SVG line icons in the Fluent style: 24-unit grid, 2px stroke (about 1.3 px at 16 px),
//! round caps, `currentColor`. Rendered at 16 px by the `.ico` class. Add icons with `icon!`.

use dioxus::prelude::*;

macro_rules! icon {
    ($body:literal) => {
        concat!(
            r#"<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">"#,
            $body,
            "</svg>"
        )
    };
}

/// A 16 px inline icon from this set.
#[component]
pub fn Ico(svg: &'static str) -> Element {
    rsx! { span { class: "ico", dangerous_inner_html: "{svg}" } }
}

pub const DOC: &str = icon!(
    r#"<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>"#
);
pub const PLUS: &str = icon!(r#"<path d="M12 5v14M5 12h14"/>"#);
pub const REFRESH: &str = icon!(r#"<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/>"#);
pub const SETTINGS: &str = icon!(
    r#"<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>"#
);
pub const MORE: &str = icon!(
    r#"<circle cx="5" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/>"#
);
pub const CHECK: &str = icon!(r#"<path d="M20 6 9 17l-5-5"/>"#);
pub const X: &str = icon!(r#"<path d="M18 6 6 18M6 6l12 12"/>"#);
pub const INFO: &str = icon!(r#"<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>"#);
pub const WARN: &str = icon!(r#"<path d="M12 3 2 20h20z"/><path d="M12 10v5M12 18h.01"/>"#);
pub const WIFI_OFF: &str = icon!(
    r#"<path d="M1 1l22 22M16.7 11.1A11 11 0 0 1 19 12.6M5 12.6a11 11 0 0 1 5.2-2.4M10.7 5.1A16 16 0 0 1 22.6 9M1.4 9a16 16 0 0 1 4.7-2.9M8.5 16.1a6 6 0 0 1 7 0M12 20h.01"/>"#
);
pub const TRAY: &str = icon!(
    r#"<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.5 5.1 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.5-6.9A2 2 0 0 0 16.8 4H7.2a2 2 0 0 0-1.7 1.1z"/>"#
);
pub const TRASH: &str = icon!(r#"<path d="M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6M10 11v6M14 11v6"/>"#);
pub const UNDO: &str = icon!(r#"<path d="M3 7v6h6"/><path d="M21 17a9 9 0 0 0-15-6.7L3 13"/>"#);
pub const ARROW_LEFT: &str = icon!(r#"<path d="M19 12H5M12 19l-7-7 7-7"/>"#);
pub const CHEVRON: &str = icon!(r#"<path d="m6 9 6 6 6-6"/>"#);

#[cfg(test)]
mod tests {
    #[test]
    fn icons_are_well_formed_svg() {
        for svg in [
            super::DOC,
            super::PLUS,
            super::REFRESH,
            super::SETTINGS,
            super::MORE,
            super::CHECK,
            super::X,
            super::INFO,
            super::WARN,
            super::WIFI_OFF,
            super::TRAY,
            super::TRASH,
            super::UNDO,
            super::ARROW_LEFT,
            super::CHEVRON,
        ] {
            assert!(svg.starts_with("<svg") && svg.ends_with("</svg>"));
            assert!(svg.contains("currentColor"));
        }
    }
}
