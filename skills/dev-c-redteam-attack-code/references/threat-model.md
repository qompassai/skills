# C threat-model table — dev-c-redteam-attack-code

Attack classes for the user's own C code, in census order. Each
row: where it lives, what falsifies the safety claim, the harness
or check that tests it.

| Class | Typical site | Falsifier | Test route |
|---|---|---|---|
| Buffer overflow / over-read | parsers copying input-length-driven bytes | input longer than the destination bound | libFuzzer harness + ASan |
| Use-after-free / double-free | error paths, ownership transfers, callbacks | freed object touched on a second path | ASan build, targeted unit reproducer |
| Uninitialised read | partially filled structs/buffers returned as whole | output bytes depend on stack/heap residue | MSan where supported; valgrind |
| Integer / size overflow | count × size, length + header, signed conversions | wrapped size → small alloc, large copy | boundary seeds (max, max+1); UBSan |
| Format-string | logging/error calls with input as format | `%` sequences in attacker bytes reach printf-family | static pass (clang-tidy), crafted input test |
| Injection (path/shell) | fields concatenated into paths or commands | separators/traversal in a field change the target | crafted-input tests at the IO seam |
| Resource exhaustion | input-controlled counts driving alloc/loop/recursion | work or memory far past the named *_MAX bound | oversized-count seeds; bound falsification tests |
| Race / lifetime across threads | shared buffers, global state | interleaving corrupts or frees early | TSan build where the target is threaded |

Bounds discipline: every claim above is tested against the
contract and named limits in the code under
`dev-c-tiger-style-apply-tiger-style`; a bound with no test is a
claim awaiting falsification, which is this cell's work.
