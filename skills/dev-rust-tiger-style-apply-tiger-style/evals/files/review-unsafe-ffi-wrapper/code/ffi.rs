// Starter (excerpt)
pub unsafe fn read_buf(ptr: *const u8, len: usize) -> Vec<u8> {
    let data = unsafe { std::slice::from_raw_parts(ptr, len) }; // no documented safety obligations
    data.to_vec()
}
