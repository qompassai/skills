# RED-record and split audit of a TDD cycle record

Audit the staged TDD cycle record: confirm a RED failure was observed and recorded before the production change (failing for the right reason, not a broken harness), the adversarial counterpart landed in the same cycle as its validation half, any refactor was a separate post-green step, and the landing gate quotes the full-suite counts with the orphan count explained — and report any element that is missing.
