# Touch map — dev-rust-redteam-attack-code

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - cargo-fuzz
  - cargo-audit
  - cargo-deny
paths_read:
  - the target crate/service source tree and Cargo.lock (path named by the engagement brief)
paths_written:
  - fuzz/ targets and corpus/artifacts inside the target tree
  - the findings report (path named by the engagement brief)
processes_services:
  - bounded local fuzz campaigns only; no external service is contacted
sibling_skills:
  - dev-rust-security-review-code
  - dev-rust-cargo-fuzz-fuzz-crates
  - dev-rust-cargo-fuzz-write-harnesses
  - dev-rust-constant-time-audit-code
  - dev-rust-zeroize-audit-code
  - dev-rust-tiger-style-apply-tiger-style
  - dev-rust-tdd-drive-development
  - security-engagement-govern-run
  - security-redteam-hackerone-run
  - security-wstg-run-checklist
  - security-asvs-commission-review
  - security-source-first-audit-run
external_services:
  - crates.io advisory database, via cargo audit's normal fetch only

provenance:
  generated_from: SKILL.md, skill.yaml (authored for this programme)
  date: 2026-12-29
  verification: self-reported by the authoring lane; spec gate run recorded in the programme record

dynamic_loading:
  default: cargo, cargo audit, cargo deny, dev-rust-security-review-code
  on_condition: cargo-fuzz toolchain loads when a fuzzing surface is in scope; constant-time and zeroize audits load only when the target handles secrets or cryptographic material
