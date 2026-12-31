# Project record — sccache/distcc

Read firsthand 2026-12-30 on hatch: `~/TOOLS.md` sections "Primo
Android/Rust builds — SOURCE_DATE_EPOCH='' trap", "Primo sccache /
cargo compile parallelism — hard cap 8" (sccache 0.19.0, jobs=8
config / fish trial 4, broker inherits config, systemd env carries
RUSTC_WRAPPER=sccache), "Primo systemd user-manager CUDA-flag trap",
and "Hatch Rust toolchain" (hatch Redis refusal, RUSTC_WRAPPER=
bypass); `~/AGENTS.md` primo heavy-compute section (cold-cache trial
discharged 2026-12-08, ~2.25 GiB delta, Redis-over-SCCACHE_DIR lesson,
MemAvailable-delta accounting because sccache compiles escape the
process group; trial record hatch
`~/workspace/primo-heavy-trial-20261208/RECORD.md`).
Negative finding: no distcc mention in TOOLS.md, AGENTS.md, or
MEMORY.md, and no distcc/sccache/gnupg/sops skill name in the hatch
custom-skills corpus or in the audit's registry/repo name lists —
the project has no distcc usage of record. Primo live config was not
re-read in this run (primo SSH reset by the egress proxy,
2026-12-30); coordinator: verify `sccache --show-stats` Cache
location and the cargo config jobs value on primo before enrolment.
