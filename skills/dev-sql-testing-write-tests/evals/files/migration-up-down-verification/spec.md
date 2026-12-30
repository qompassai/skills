# Spec
Three numbered migrations build the current schema; each carries an undo. Verify: up from empty in order, shape at each step, down in reverse restoring each prior shape, plus out-of-order and re-run behaviour.
