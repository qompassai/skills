use std::collections::HashMap;
pub fn lookup(map: &HashMap<String, u32>, key: &str) -> Option<u32> {
    if map.contains_key(key) { map.get(key).copied() } else { None }
}
pub fn ratio(count: u64, total: u64) -> f64 { count as f64 / total as f64 }
