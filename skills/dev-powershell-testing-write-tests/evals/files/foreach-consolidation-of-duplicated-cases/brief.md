# Consolidate duplicated boundary cases

This suite repeats near-identical It blocks for null, empty, and boundary inputs across several cmdlets. Consolidate the repetition into -ForEach data-driven cases keyed by input and expected outcome, keeping every original case represented, the validation/adversarial split intact, and the per-case names readable in the run report.
