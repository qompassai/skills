//! Starter: app logic lives in this library crate so tests and the preview harness can use the UI
//! without opening a window. `main.rs` only configures the window.

pub mod brand;
pub mod model;
pub mod ui;

/// The product name: window title, setup screen, About row.
pub const APP_NAME: &str = "Starter";
