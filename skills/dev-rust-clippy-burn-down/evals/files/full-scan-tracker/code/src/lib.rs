pub mod util;
pub fn greet(name: &str) -> String {
    let msg = format!("hello {}", name);
    return msg.clone();
}
pub fn add(a: i32, b: i32) -> i32 { return a + b; }
