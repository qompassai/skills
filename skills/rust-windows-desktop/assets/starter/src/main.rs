// No console window in release builds on Windows (debug builds keep it for println! debugging).
#![cfg_attr(all(windows, not(debug_assertions)), windows_subsystem = "windows")]

use dioxus::desktop::{Config, LogicalSize, WindowBuilder, WindowCloseBehaviour};

fn main() {
    let window = WindowBuilder::new()
        .with_title(starter_app::APP_NAME) // the product name, nothing else
        .with_window_icon(starter_app::brand::window_icon())
        .with_inner_size(LogicalSize::new(1280.0, 800.0))
        .with_min_inner_size(LogicalSize::new(1100.0, 700.0));
    let cfg = Config::new()
        .with_window(window)
        .with_menu(None) // no default "Window / Edit / Help" menu bar
        .with_background_color((243, 243, 243, 255)) // = --bg (light): no white flash before the CSS loads
        .with_close_behaviour(WindowCloseBehaviour::WindowCloses);
    dioxus::LaunchBuilder::desktop()
        .with_cfg(cfg)
        .launch(starter_app::ui::app);
}
