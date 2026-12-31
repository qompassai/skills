---
name: fleet-skill-search-nominate
description: "Search the derived skill catalog and NOMINATE candidate skills for a task: the catalog is a sharded artefact generated from the fleet skill census (276 canonical skills), split into per-lane scopes that are never merged (Bloch law — a skill classified for one lane never appears in the other lane's shard). A search reads a small index plus one to three category shards and returns a ranked nomination list carrying the census's own metadata (name, description, member, side classification, path). This skill nominates only: it never executes, loads, or edits a skill. Zero-dependency Rust tool (skill-catalog). Use when starting a task and the right project skill is not already known, when several skills are confusable, or when checking whether a capability exists in the fleet at all. Explicitly NOT an MCP tool: no state, no enforcement, no daemon."
metadata:
  content_label: sfw
---


# Skill Search — the catalog nominates, you decide

## Purpose

One job: answer "which existing skill fits this task?" from evidence,
cheaply. The fleet has ~276 canonical skills; no agent can hold their
descriptions resident, and keyword search over the raw census is both
expensive and easy to game. This skill ships a **derived catalog** —
generated from the fleet skill census by the bundled `skill-catalog`
tool — plus the search protocol over it. The output is a **ranked
nomination list**, nothing more: the caller decides, then loads the
chosen skill through the normal skill mechanism.

**Nominate, never execute.** This skill does not run, load, edit,
create, or delete skills. It does not replace `muse.skill_search`
(which searches the live skill registry); it searches the census
snapshot the catalog was generated from, with Bloch scope separation
the registry search does not enforce.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-skill-search-nominate/SKILL.md (~2132 est. tokens)
