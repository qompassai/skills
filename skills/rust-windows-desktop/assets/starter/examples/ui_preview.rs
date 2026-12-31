//! Dev-only: render every screen with fixture data to `<out_dir>/<scenario>.html`, without opening
//! a window. `cargo run --example ui_preview --features preview -- <out_dir>` (see `just ui-shots`).

fn main() {
    let out = std::env::args().nth(1).unwrap_or_else(|| {
        eprintln!("usage: ui_preview <out_dir>");
        std::process::exit(2);
    });
    std::fs::create_dir_all(&out).expect("create out dir");
    for (name, scenario) in starter_app::ui::preview::scenarios() {
        let html = starter_app::ui::preview::render_html(&scenario);
        let path = std::path::Path::new(&out).join(format!("{name}.html"));
        std::fs::write(&path, html).expect("write html");
        println!("{}", path.display());
    }
}
