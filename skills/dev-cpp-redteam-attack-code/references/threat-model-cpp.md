# C++ attack-surface table — dev-cpp-redteam-attack-code

The starter table for the threat-model step. One row per surface
in the code under engagement; delete rows that do not apply and
name the concrete functions/files in the engagement's own copy.

| Surface | Typical C++ form | First attack | Evidence of a finding |
|---|---|---|---|
| Bounds | unchecked `operator[]`, C arrays, pointer arithmetic, `memcpy` lengths | oversized and off-by-one inputs; size fields larger than payloads | ASan heap/stack-buffer-overflow report + reproducer |
| Lifetime | dangling pointers/references, `string_view`/`span` into reallocating containers, iterators across mutation, use-after-move | hold a view/iterator, force reallocation or erase, then read | ASan heap-use-after-free report + reproducer |
| Integer | size multiplication before allocation, signed/unsigned mixing, narrowing casts | value pairs whose product wraps; negative values into unsigned sizes | UBSan report or undersized-allocation crash + reproducer |
| Uninitialised | default-constructed reads, partially filled structs sent out | MSan where fully instrumented; valgrind-class check otherwise | MSan report + reproducer (or recorded MSan limit) |
| Race | shared mutable state, lazy init, caches without synchronisation | concurrent drivers under TSan; adversarial interleavings | TSan data-race report + reproducer |
| Parser / deserialisation | hand-rolled readers, length-prefixed formats, recursive structures | libFuzzer harness; truncated, oversized, and deeply nested inputs | minimised crash input + sanitizer report |
| Error paths | ignored return values, exceptions across boundaries, partial construction | inject I/O and allocation failure at seams | crash or corrupted state on the failure path + test |
| Type confusion | unchecked `reinterpret_cast`, C-style casts on polymorphic data, variant index misuse | inputs that steer the wrong branch/cast | sanitizer report or wrong-result proof + reproducer |

Rules of use: a row with no named function in the engagement
copy was not assessed — say so in the report. A row assessed and
clean is reported with what was run against it, never as proof
of absence.
