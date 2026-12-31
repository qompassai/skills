# Single-layer change, scoped gate

One Data/ function in this module changes its paging behaviour. Carry the change through the module's own discipline: the data-layer tests that cover it (mocked boundary responses, error status, empty page, multi-page), the analyzer over the changed files, and the manifest/export checks — and report exactly what ran, what was reused, and what was not run.
