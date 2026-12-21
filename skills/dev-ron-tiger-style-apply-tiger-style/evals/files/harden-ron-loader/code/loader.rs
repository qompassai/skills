use std::collections::HashMap;
pub fn load(path: &str) -> HashMap<String, ron::Value> {
    let text = std::fs::read_to_string(path).unwrap();
    ron::from_str(&text).unwrap()
}
