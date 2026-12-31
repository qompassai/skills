---
name: dev-lua-moonwalk-debug
description: 'Debug any Lua work with Moonwalk (the user''s Lua DAP debugger) inside headless Neovim nightly running his latest diver config. Includes the self-improvement loop: fix Moonwalk itself when it is at fault, rebuild, reinstall, and re-run.'
compatibility: >
  Requires Moonwalk (the user's Lua DAP debugger): its adapter binary at ~/workspace/repos/moonwalk/publish/bin/moonwalk, the harness tree at ~/workspace/moonwalk-live/, a refreshed diver clone, and a Neovim nightly binary resolved before the session — the former tools/neovim-nightly install under the workspace is gone from hatch, so a session stops until a nightly is named. Standalone lua/luac is syntax only.
metadata:
  content_label: sfw
---


# Moonwalk Debug

## Purpose

Moonwalk is the default debugger for **all** Lua work: diver modules, test
suites, debuggees, anything Lua. No ad-hoc print-debugging as a substitute —
use probe mode (below) instead, so even cheap debugging is captured and
verifiable. Debug sessions always run the Lua under test inside headless
Neovim nightly with the user's most up-to-date diver config, so `vim.*` is real
and the code under test is the code he will run.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-lua-moonwalk-debug/SKILL.md (~1964 est. tokens)
