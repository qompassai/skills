---
tags: [rust-windows-desktop]
max_turns: 200
timeout_seconds: 5400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

we hand out fsync-rs as a zip on the shared drive and people keep running it from Downloads, plus a console window pops up next to it. I want a real installer: setup.exe that puts it in the start menu with our icon (we don't have one yet, make something simple), shows up in Apps so it can be uninstalled, and a GitHub Actions workflow that builds it on every version bump and attaches it to a release. App is in fsync-rs/. Company name is Harbor Accounting LLP.

Input files: fsync-rs/
