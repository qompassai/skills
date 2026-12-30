# Spec

Existing ratatui app to be served over SSH to unknown client terminals. Requirements: bounded event draining per tick, no panic on 1x1 or zero-area layouts, unknown keys ignored, terminal restored on every exit including panic. Add the tests that prove each.
