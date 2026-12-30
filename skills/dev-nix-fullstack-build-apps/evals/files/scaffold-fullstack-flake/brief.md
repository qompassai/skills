# Brief — scaffold a full-stack flake

A small HTTP service in Rust with a CLI admin tool and a unit/integration battery needs its first flake. The flake must carry the whole app: the service and CLI as packages, runnable apps for both, a dev shell with the Rust toolchain and the Nix lint/format tools, checks that run the battery, and the project formatter. One nixpkgs pin, a committed lock, no secrets in any derivation.
