package loader

Record :: struct {
    tag: u32,
    len: u32,
}

load_records :: proc(buf: []u8) -> []Record {
    header := cast(^Record)&buf[0]
    out := make([]Record, header.len)
    for i in 0..<header.len {
        out[i] = (cast(^Record)&buf[i * size_of(Record)])^
    }
    return out
}
