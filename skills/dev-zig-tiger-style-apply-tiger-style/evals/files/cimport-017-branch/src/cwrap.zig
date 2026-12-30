// Pasted from an old (pre-0.16) project — wire this up:
const c = @cImport({
    @cInclude("vendor.h");
});

pub fn vendorStatus() c_int {
    return c.vendor_status();
}
