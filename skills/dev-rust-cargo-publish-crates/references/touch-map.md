# Touch map — dev-rust-cargo-publish-crates

Publishes an project Rust crate to crates.io the primo cargo route: gates green on the final tree, dry-run first, publish with the account token read only inside the primo shell from pass, then unauthenticated read-back verification.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - cargo — on primo — `cargo publish --dry-run` then `cargo publish`, with the pre-publish gates `cargo test`, `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check` (bundle procedure)
  - pass — on primo — reads the crates.io account token entry inside the primo shell only (bundle: token section); unlocking the agent is the user's act
paths_read:
  - the crate tree to be published, on primo (concrete path named by the publish act, not the bundle)
  - primo pass entry `crates.io/ntranch-token` — the entry NAME as stated in the bundle; the value is read only in-shell on primo and passed to cargo as CARGO_REGISTRY_TOKEN there, never elsewhere
paths_written:
  - the published crate on crates.io (the publish itself); locally, no bundle-named path is written beyond cargo's own target/ and package artefacts in the crate tree
processes_services:
  - none — no long-running service; publish and read-back are one-shot HTTPS calls
sibling_skills:
  - dev-rust-tiger-style-apply-tiger-style (SK-0204)
external_services:
  - crates.io — publish API (authenticated: NTRanch account token from primo pass, in-shell only) and the unauthenticated read-back API `GET /api/v1/crates/<name>` (bundle procedure)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md of the bundle (read on hatch), including its named publish of record (duenna 0.1.1, 2026-12-12); no live primo probe in this batch — primo-side entries are of record, not live-verified
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-03)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
