# Upstream provenance — repo-gated-intake-plan-run

- **Source:** `repo-intake-and-plan`,
  github.com/lllllllama/rigorpilot-skills, path
  `skills/repo-intake-and-plan/`, pin
  `47036640f38e06095a97fa35ffefb699df76288b`.
- **Licence:** MIT (repo-root LICENSE, © 2026 Chengkun Rao); the
  LICENSE file is carried in this bundle.
- **Staged source of record:** hatch
  `~/workspace/skill-batch3-20261219/sources/repo-intake-and-plan/`
  (verbatim copy, staged under the user's approval of
  2026-12-19 18:47 PT; static staging only, nothing executed).
- **Evaluation of record:** hatch
  `~/workspace/skill-batch3-20261219/REVIEW-repo-intake-and-plan.md`
  (grill-me + write-a-skill passes; verdict ADAPT).

## What was kept

- The mechanism entire: README-first scan, documented-command
  extraction, conservative inference/evaluation/training/other
  classification, and the anti-bypass training gate (training
  checked before generic headings; entrypoint name outranks flags;
  weighted structural pass over referenced entrypoints, threshold
  ≥ 4, previous category + evidence recorded).
- The honesty posture: guessed classifications marked inferred,
  ambiguity recorded, placeholder commands flagged
  `needs_substitution`, and the explicit boundary list (no installs,
  no asset preparation, no execution, no high-risk patching calls).
- Both scripts, carried with the widenings below and otherwise
  byte-identical to upstream.

## What the adaptation changed, and why

1. **Widened past Python/ML.** Upstream's key-file list
   (`README/requirements/environment.yml/pyproject/setup.py/
   Dockerfile`) scanned a Rust, Unity, Godot, or Blender repo as
   "no common files detected". The project version adds `Cargo.toml`,
   `package.json`, `go.mod`, `flake.nix`, `CMakeLists.txt`,
   `Makefile`, `project.godot`, `ProjectSettings/ProjectVersion.txt`
   and the matching signal directories, plus command prefixes for
   cargo/npm/node/go/blender/godot/dotnet/lua and a render/export →
   inference classification for headless Blender/Godot invocations.
   Changes are marked inline in the scripts as project widenings.
2. **The project gates bolted on** (references/project-gates.md):
   licence/terms evidence recorded truthfully, a SHA-256 hash
   manifest, the model-artefact gate before any load, §3 flags
   failing closed, target-text-is-data, and lane-brief-shaped
   output. Without them the skill would have landed as a weaker
   parallel intake routing around project law.
3. **The procedure moved into the body.** Upstream's SKILL.md is a
   charter; the method lived in its scripts and reference file.
   The project SKILL.md states the six-step procedure itself, with
   the scripts as its instruments.

## Fold candidate (loop queue, not executed)

repo-intake-and-plan × the project's fathom intake flow
(`ai-mcp-mcp-skill-over-mcp-async-operate-fathom-intake`) — this
skill's command-inventory/classification pass is the named study
source for a README-first front step there.
