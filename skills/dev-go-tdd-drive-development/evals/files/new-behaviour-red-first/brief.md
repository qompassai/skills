# Brief — new behaviour, RED first

Agreed seam: the exported `ValidateName` function in
internal/domain. Next behaviour: an empty name is rejected with
the sentinel error ErrEmptyName; a name at the 64-byte limit is
accepted; 65 bytes is rejected with ErrNameTooLong. Implement
test-first, one cycle per behaviour increment.
