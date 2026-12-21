#[derive(serde::Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Settings {
    pub window_size: (u32, u32),
    pub plugins: Vec<String>,
    pub save_path: Option<String>,
}
