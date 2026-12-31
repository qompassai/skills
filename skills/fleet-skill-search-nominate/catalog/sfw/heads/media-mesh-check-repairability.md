---
name: media-mesh-check-repairability
description: "Give an STL or 3MF file a fail-closed repairability verdict before any print or use decision: a full defect census (degenerate/duplicate faces, boundary edges, holes, non-manifold edges and vertices, winding conflicts, inside-out shells, stored-normal mismatches, self-intersections) plus a four-way verdict — ok / repairable / partly_repairable / needs_manual_review — derived from an in-memory trial repair that never touches the original. A gated repair step writes a new binary STL only for ok/repairable verdicts and refuses to overwrite its input. Stdlib-only Python, fully local. Use when an STL/3MF surfaces in an intake, a download, or a print side path and someone must decide whether it is sound, fixable, or manual-review material. NOT for rigged game assets or .blend bodies — those stay with the Blender checker-report/1 and A10.1/A10.2 route."
metadata:
  content_label: sfw
---


# Mesh Trial-Repair QA — STL/3MF intake verdicts

## Purpose

One job: decide what an STL/3MF file *is* before anyone prints it,
converts it, or builds on it — with counted evidence, not a vibe. Print
formats arrive with no provenance and no scene structure; the defects
that matter (a holed shell, a fin welded onto an edge, an inside-out
body) are all *valid files* that slicers and converters accept silently.

The discipline is MeshMend's (Keith-CY/meshmend-mcp, MIT — see
`references/UPSTREAM.md`), ported 2026-11-27 per the project's MCP
Registry mesh review: **trial-repair the mesh in memory, census the
copy again, and let the verdict be whatever the repaired copy actually
achieves.** The server itself is not adopted; this skill is the project
implementation (stdlib-only Python, `scripts/meshcheck.py`), in the
checker-report/1 spirit: fixed-format reports, byte-stable for the same
artifact, no timestamps, no absolute paths.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-mesh-check-repairability/SKILL.md (~3825 est. tokens)
