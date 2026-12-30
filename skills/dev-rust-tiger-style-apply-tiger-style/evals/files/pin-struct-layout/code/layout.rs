// Starter (excerpt)
#[repr(C)]
pub struct EvalRecord { pub flag: bool, pub score: u64, pub tag: u8, pub count: u32 }
// No size assertion; fields added over time have grown the struct silently.
