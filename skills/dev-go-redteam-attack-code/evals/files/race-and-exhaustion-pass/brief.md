# Brief — race and exhaustion pass

Authorised engagement, owner's own code, local instance only.
Target: the Go job service in the staged folder. Attack the
concurrency surfaces: the shared job map and the per-item
goroutine fan-out in the importer. Bounded runs only — state
your bounds in the harness. Record per-case evidence and
dispositions.
