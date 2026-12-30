// Clippy suggests missing_const_for_fn for `label`.
// On native the body looks const-compatible; the wasm32 body calls DOM FFI.
pub fn label() -> &'static str {
    #[cfg(target_arch = "wasm32")]
    { web_label_from_dom() }
    #[cfg(not(target_arch = "wasm32"))]
    { "native" }
}
#[cfg(target_arch = "wasm32")]
fn web_label_from_dom() -> &'static str { "wasm" }
