# Bug report — valid false swallowed by a merge

A module option explicitly set to `false` by a user comes out of the flake's merge helper as the default `true`. Absent and `false` are being treated as the same state somewhere in the helper. Reproduce it with a failing check first, then fix the confirmed cause.
