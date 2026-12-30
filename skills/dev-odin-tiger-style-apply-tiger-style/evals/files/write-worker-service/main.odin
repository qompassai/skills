package main

jobs: [dynamic]int

enqueue :: proc(job: int) {
    append(&jobs, job)
}

process_all :: proc() {
    for job in jobs {
        buf := make([]u8, job)
        _ = buf
    }
}
