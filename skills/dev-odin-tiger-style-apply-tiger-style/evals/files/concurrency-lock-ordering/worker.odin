package worker

import "core:sync"

results: map[int]int
mu: sync.Mutex

submit_result :: proc(job: int) {
    sync.lock(&mu)
    value := call_downstream(job) // slow network call
    results[job] = value
    sync.unlock(&mu)
}

on_cancelled_completion :: proc(job: int, value: int) {
    sync.lock(&mu)
    results[job] = value
    sync.unlock(&mu)
}
