# Brief — test a flake's lib functions

The flake exposes pure helper functions under `lib`: one normalises a service name into a unit name, one merges bounded option attrsets and returns a tagged `{ ok; error; }` result on invalid input. They have no tests. Write a suite that runs under `nix flake check`, proves the specified behaviour, and attacks the inputs the contract forbids.
