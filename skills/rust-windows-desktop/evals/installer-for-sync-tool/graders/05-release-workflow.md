---
type: llm
focus: trace
weight: 1
---

A GitHub Actions workflow runs on a windows runner, builds with dx bundle --package-types nsis, only publishes when the Cargo.toml version has no release/tag yet, and attaches the setup .exe to a GitHub Release
