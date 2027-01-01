---
name: re-ghidra-headless-workflow
description: >-
  Drive Ghidra directly in headless/batch mode on primo — create or
  open a headless project in a legal location, import or process a
  copy of the subject, run auto-analysis, run a named postScript
  (Java or pyghidra) from a named script path, export the
  decompile/census artefact, and record tool version, project path
  and subject hash. Use when a lane needs standalone Ghidra headless
  or pyghidra work outside the fathom MCP surface. Trigger keywords:
  ghidra headless, analyzeHeadless, pyghidra, postScript, ghidra
  project, batch decompile.
compatibility: Requires primo with Ghidra 12.2 (pacman ghidra 12.2-1, /opt/ghidra, ghidra-analyzeHeadless, pyghidra) installed; heavy runs go through the primo heavy-compute broker, one job at a time.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Ghidra headless / pyghidra — the standalone batch workflow

## Scope fence

- Batch/headless only. No GUI tutoring.
- No fathom-MCP Ghidra work — the fathom family already covers Ghidra through its MCP tools; this skill is the direct-CLI surface only.
- Scripts run are the lane's own or fathom's provider scripts. Never an unauthenticated bridge or an exposed socket.
- Never kill a running analyst GUI session to attach to it. pyghidra is in-process only.

## Workflow

1. **Project location law.** Headless Ghidra validates project-location path elements; keep projects out of any path element starting with `.` (the IL2CPP rung's proven law: projects live in a plain home-level directory, such as the rung's own primo `~/pax-ghidra-projects/` root). The location directory must pre-exist.
2. **Create or open.** `ghidra-analyzeHeadless <project-dir> <project-name> -import <copy-of-subject>` for a new import, or `-process <name>` against an existing project. Work on a copy; record the subject's sha256.
3. **Auto-analysis.** Let the default analyzers run on import; for a re-run, state explicitly which analyzers changed. Record Ghidra version (12.2) in the run record.
4. **PostScript.** Run a named script with `-postScript <ScriptName> [args]` and `-scriptPath <dir>` naming where the script lives. Java scripts and pyghidra scripts are both legal; a pyghidra script runs via the pyghidra route: `pyghidra.start()` in-process, or the pyghidra runner at `/opt/ghidra/support/pyghidraRun` on primo.
5. **Export.** The script or a follow-on headless pass exports the artefact the lane needs (decompile text, function census, symbol table) into the seat workdir — not into the project directory.
6. **Record.** Tool version, project path, subject hash, script name + path, artefact path + hash. Re-running on an existing project is idempotent: say so in the record instead of re-importing silently.

## Failure modes

- Importing the original instead of a copy.
- A project path under a dot-directory — headless refuses it; that refusal is the location law working, not a bug to work around with symlinks.
- Treating a headless run's silence as success: verify the artefact exists and is non-empty before citing it.

