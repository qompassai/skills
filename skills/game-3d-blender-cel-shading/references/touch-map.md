# Touch Map — tools, MCPs, processes, paths

Everything `game-3d-blender-cel-shading` touches, so a reader (human or
agent) can find every instrument without searching.

## Machines and binaries

| Thing | Where |
|-------|-------|
| Blender of record | primo `/opt/Blender/bin/blender` — 5.3.0 (project full build; the IK-safe build). Headless: `--background --python <driver.py> -- <args>` |
| Proof seat (intake) | primo `~/.local/share/pax/anime-style-intake-20261223/` — driver + renders from the 2026-12-23 procedure proof |
| Intake record | hatch `~/workspace/anime-style-intake-20261223/RECORD.md` (sealed) — grill verdict, proof evidence, hashes |

## Connectors and MCPs

| Surface | Use |
|---------|-----|
| `custom.blender` connector (`~/workspace/custom-connectors/custom.blender/CONNECTOR.md`) | Census GLB/.blend, extract embedded images, render single frames headlessly with script auto-execution off — the safe first look at an unfamiliar .blend |
| Blender Python (`bpy`) via a driver script | The build route: materials, modifiers, rig, render. Driver discipline: `dev-python-blender-apply-tiger-style` |

## Related project skills

| Skill | Relation |
|-------|----------|
| `game-3d-drive-blender-authoring-loop` | The pipeline this lookdev feeds: mesh → rig → gated candidate. Cel materials are built before the loop's QA renders |
| `ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sprite-to-3d` | Lumen's parametric character factory — cel is a candidate finish for its exports in SFW contexts |
| `game-3d-fit-character-anatomy` | Anatomy fitting; its proportions are realistic-register — translate through this skill's §6 table before applying |
| `game-3d-rigify-blender` | Rigging discipline for characters this skill shades |
| `game-nsfw-3d-blender-cel-shading` | NSFW sibling (NTRanch tree only) — adult proportion language + character canon; never cross-post content between the siblings |

## Source of record (provenance)

- arjun988/blender-skills, skill `anime-style` v1.0.0, MIT
  (LICENSE: © blender-skills contributors; frontmatter author:
  https://github.com/arjun988). Listing of record:
  https://www.skills.sh/arjun988/blender-skills/anime-style
  (fetch attempted 2026-12-23, HTTP 403; the repo clone is the
  provenance artefact — see the intake record).
- Intake clone (READ-ONLY evidence; failed an execution-risk check —
  never execute, import, or copy from it):
  hatch `~/workspace/anime-style-intake-20261223/source/`
