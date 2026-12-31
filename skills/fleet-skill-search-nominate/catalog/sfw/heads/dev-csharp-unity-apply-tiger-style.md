---
name: dev-csharp-unity-apply-tiger-style
description: "Drive Unity from the CLI and Editor batchmode in the user's Tiger Style: the unity CLI (1.0.0-beta.13) and Editor 6000.6.6f1 routes with explicit contracts, the batchmode shutdown-crash discipline (judge by logs and outputs, never exit code alone), named deterministic converters with deterministic .meta GUIDs, URP-only content, static-only RE rules for Unity Mono and IL2CPP games, and honest broker reality (tackle IDEA-0003 and the custom.unity connector; no Seahawk for Unity). Use when working with Unity projects, .unitypackage files, batchmode builds or tests, Editor C# scripts, blendshapes and facial rigs, or studied Unity games. See references/TIGER_STYLE_UNITY.md for the full guide and references/unity-cli.md and references/unity-editor-api.md for the command and API tables."
compatibility: >
  Requires the unity CLI 1.0.0-beta.13 and Unity Editor 6000.6.6f1 as the build target on primo (Editor 7000.0.0a10 is installed but is a 7.0 alpha and never a build target), the desktop session variables (DISPLAY, XDG_RUNTIME_DIR) set explicitly in every batchmode invocation, and the sibling C# Tiger Style skill applied first to every C# file produced or reviewed. Static-only RE rules govern studied Unity games.
metadata:
  content_label: sfw
---


# Tiger Style Unity

> **Prerequisite:** `tiger-style-csharp` (sibling skill) — apply it
> first to every C# file this skill produces or reviews, including
> `-executeMethod` entry points and Editor scripts.
>
> **Terminology:** platform terms follow the project register at
> `~/workspace/engine-terminology-20261103/TERMINOLOGY.md` (D-655) —
> Unity's words in Unity text, crosswalks resolved there.

## Purpose

Automate Unity the way its installed tooling supports it: the `unity`
CLI for project, Editor, build, and test management, and Editor
batchmode for everything inside a project. Clicking the Editor is the
last resort, never the pipeline. Safety order, always: **Safety >
Performance > Developer Experience.**

Version basis: **unity CLI 1.0.0-beta.13** (`~/.local/bin/unity`,
run-verified 2026-11-02) and **Unity Editor 6000.6.6f1** (the build
target; installed and verified). Editor **7000.0.0a10** is also
installed; it is a 7.0 alpha and is **not** a build target — never
route work to it. Every claim carries an evidence mark. **R** means
verified by run on primo on 2026-11-02 (the command is named at the
point of use). **S** means static read of an installed file on
2026-11-02 (the file is named). **D** means official documentation —
for Unity this is usually Azoth's verbatim citation of the 6000.6
offline manual or the CLI text the installed CLI itself ships
(`unity skill show`); the staged offline-docs tree Azoth cited no
longer exists on primo, so those citations cannot be re-read there
and stay **D**, never **S**. **A** means an Azoth draft claim kept
with attribution. **U** means UNVERIFIED. The full reasoning is in
[references/TIGER_STYLE_UNITY.md](references/TIGER_STYLE_UNITY.md).
The verified tables are in `references/unity-cli.md` and
`references/unity-editor-api.md`. This file is the operational core.
When it and the full guide disagree, the full guide wins.

Official sources (alphabetical):

- CLI reference and exit codes: the installed CLI itself —
  `unity --help`, `unity <command> --help`, `unity commands --json`,
  and `unity skill show` (all beta.13, read on primo).
- Editor scripting API: the installed Editor's XML docs under
  `~/Unity/Hub/Editor/6000.6.6f1/Editor/Data/Managed/UnityEngine/`.
- Facial mechanisms: `FACIAL-RIGGING.md` in the engine-tiger-guides
  workdir — settled there; this skill cross-references it and never
  re-derives it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-csharp-unity-apply-tiger-style/SKILL.md (~5487 est. tokens)
