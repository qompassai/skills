# Level-matched test selection

One suite must cover: a pure lib function's contract, a derivation's built output, and a NixOS module's runtime behaviour. Assign each claim to the cheapest mechanism that can actually falsify it — evaluation test, flake check, instantiation test, or VM test — and write the tests at those levels, in the estate half-validation / half-adversarial split.
