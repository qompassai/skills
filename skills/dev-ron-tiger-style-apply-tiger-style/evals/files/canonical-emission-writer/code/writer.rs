pub fn save(path: &str, text: &str) {
    std::fs::write(path, text).unwrap();
}
