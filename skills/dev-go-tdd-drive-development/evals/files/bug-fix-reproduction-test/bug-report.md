# Bug report — worker pool drops jobs on shutdown

Under load, closing the importer early loses queued jobs
silently: the process exits 0 with fewer records written than
accepted. Suspected cause: workers exit on queue close without
draining. Reproduce first, then fix. The package has goroutines
and shared state.
