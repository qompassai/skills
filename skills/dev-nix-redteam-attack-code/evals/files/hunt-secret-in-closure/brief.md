# Brief — suspected secret in a closure

A deployed service's API token was passed to its flake as a plain argument during a rushed fix. The suspicion: the token is now sitting in the Nix store, readable by anyone on the machine. Prove or clear the suspicion against the built closure, find the mechanism if it is real, and cure it.
