---
name: dev-systemd-tiger-style-apply-tiger-style
description: >
  Write or review systemd units in the user's Tiger Style: safety-first standard for service, timer, and companion unit files with explicit contracts, bounded work, and disciplined ownership. Applies whenever units are written, regenerated, refactored, reviewed, or debugged - from user services and timers on the workstation to system services on servers. Toolchain pairing: systemd-analyze (verify + security) as the gate toolchain, systemd_ls for LSP (diagnostics, completions) in Neovim; no canonical formatter and no DAP adapter exist for unit files, and this guide says so rather than inventing one. Covers unit anatomy and dependency contracts, ExecStart honesty, restart budgets, the sandboxing checklist as measured by systemd-analyze security, resource bounds, journal logging discipline, timer correctness, and half-adversarial test splits. Trigger keywords: unit file, drop-in, daemon-reload, sandboxing, ProtectSystem, DynamicUser, OnCalendar. See references/TIGER_STYLE_SYSTEMD.md for the full guide.
license: Apache-2.0
compatibility: >
  Requires a systemd-managed Linux host. The target's own version and man pages are the authority for directive availability: upstream current is 262, deployed versions vary widely by distribution, so verify with systemctl --version and man systemd.exec on the target before relying on a directive. Gates use systemd-analyze (verify + security). Built for Neovim with the user's diver config (lsp/systemd_ls); usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: systemd
    lsp: systemd_ls
    formatter: none
    dap: not-applicable
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style systemd

## Purpose

Apply the user's Tiger Style standard to systemd unit files: `.service`,
`.timer`, and the companion units they pull in. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_SYSTEMD.md](references/TIGER_STYLE_SYSTEMD.md);
this file is the operational core. When the two disagree, the full guide
wins.

A unit file is a contract the service manager enforces at 3 a.m. without
you. Write it so the contract is explicit: what runs, as whom, with what
authority, inside what bounds, and what happens when it fails.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-systemd-tiger-style-apply-tiger-style/SKILL.md (~2767 est. tokens)
- references/CORE_CONTRACTS.md — 18411 bytes
- references/DOCUMENTATION_FORMATS.md — 4558 bytes
- references/SANDBOX_AND_FILESYSTEM.md — 10171 bytes
- references/TESTING_AND_REFERENCE_UNITS.md — 11976 bytes
- references/TIGER_STYLE_SYSTEMD.md — 20073 bytes
- references/UNIT_MECHANICS.md — 22391 bytes
- skill.yaml — 1235 bytes
