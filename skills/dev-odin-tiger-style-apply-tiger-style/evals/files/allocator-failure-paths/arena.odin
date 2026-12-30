package arena

build_table :: proc(n: int) -> []u8 {
    context.allocator = context.temp_allocator
    table := make([]u8, n)
    assert(table != nil)
    context.allocator = heap_allocator()
    extra := make([]u8, n * 2)
    _ = extra
    return table
}
