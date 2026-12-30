const std = @import("std");

pub fn loadConfig(allocator: std.mem.Allocator, path: []const u8) anyerror![]u8 {
    const data = std.fs.cwd().readFileAlloc(allocator, path, 1 << 20) catch unreachable;
    const parsed = try parse(allocator, data);
    const first = parsed.items[0].?; // hope the file had at least one entry
    _ = first;
    return data; // caller is told to free with a different allocator in the docs
}

fn parse(allocator: std.mem.Allocator, data: []u8) anyerror!std.ArrayList([]u8) {
    _ = allocator;
    _ = data;
    return std.ArrayList([]u8).empty;
}
