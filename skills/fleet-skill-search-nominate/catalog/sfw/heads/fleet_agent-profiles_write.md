---
name: fleet-agent-profiles-write
description: >-
  The transferable machinery behind generated agent profiles, stripped
  of any profiling product: a schema-validated profile writer as the
  only write path (versioned metadata schema, deterministic portable
  slugs, safe path segments with containment checks, a manifest built
  from the same metadata), a single host table as the one source of
  install locations, and per-host install tests that prove a generated
  profile lands where each host actually looks. Use when authoring or
  generating project agent profiles or skill bundles that must be
  written once and installed, tested, and updated across several agent
  hosts without hand-edited files. Trigger keywords: profile writer,
  generated skill, schema-validated profile, per-host install, host
  table, skill manifest, portable slug.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: fleet-ops
  content_label: sfw
---


# Profile machinery — schema-validated writing, one host table, tested installs

Some profile systems earn their keep not from what the profiles say
but from how they are made: every generated profile passes through
one writer, one schema, and one host table, and every host route is
covered by an install test. This skill carries that mechanism into
the project as a pattern for agent and skill profile authoring. It
carries nothing else from its source.

**Category choice.** `fleet-ops`: the job is agent infrastructure —
authoring, installing, and testing the profiles and skill bundles
the fleet's hosts load. The artefact is an installed, verified
profile, which is fleet operations, not content.

**Provenance.** Adapted clean-room from titanwings/distilly
(github.com/titanwings/distilly, MIT, (c) 2026 titanwings; seat
LICENSE verified 2026-12-16 in the linkwalk2 tranche-4 build).
**Scope limit, stated plainly:** only the mechanism transfers. The
source product builds profiles of people from their messages and
posts; **no part of that product transfers** — no person-profiling
content, no source-material collectors, no credential handling, and
no profile of any real person is authored, stored, or described
under this skill. Project profiles under this pattern describe
agents, skills, and configurations — artefacts, not people.
**Non-transfers:** the upstream code is not copied or run; its
collectors, hosted services, and installers are not adopted; the
mechanisms below are specified for native project re-implementation.

## 1. One writer, no hand-built files

Generated profiles are written by exactly one writer module. Agents
and humans request a write; they never assemble the files by hand
and never edit a generated file in place — a correction goes through
the writer as a new version, so every artefact on disk is one the
schema produced.

The writer owns:

- the fixed artefact set per profile (the entry document, its
  supporting documents, the metadata file, and the manifest), named
  from the metadata by one naming function — never invented per call;
- frontmatter and metadata assembly, including legacy-field mirroring
  when an older schema generation must keep reading the profile;
- the lifecycle fields (created, updated, version, status, and a
  corrections counter that increments on every corrective rewrite,
  so silent drift is visible in the metadata itself).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-agent-profiles-write/SKILL.md (~2058 est. tokens)
