---
name: fleet-skill-search-nominate
description: "Search the derived skill catalog and NOMINATE candidate skills for a task: the catalog is a sharded artefact generated from the fleet skill census (276 canonical skills), split into SFW and NSFW scopes that are never merged (Bloch law — an NSFW-classified skill never appears in the SFW shard). A search reads a small index plus one to three category shards and returns a ranked nomination list carrying the census's own metadata (name, description, member, side classification, path). This skill nominates only: it never executes, loads, or edits a skill. Zero-dependency Rust tool (skill-catalog). Use when starting a task and the right project skill is not already known, when several skills are confusable, or when checking whether a capability exists in the fleet at all. Explicitly NOT an MCP tool: no state, no enforcement, no daemon."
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

- full text: ~/workspace/custom-skills/fleet-skill-search-nominate/SKILL.md (~2112 est. tokens)
- Cargo.lock — 157 bytes
- Cargo.toml — 312 bytes
- catalog/nsfw/_index.md — 2965 bytes
- catalog/nsfw/catalog.json — 90472 bytes
- catalog/nsfw/character-animation-1.md — 9009 bytes
- catalog/nsfw/character-animation-2.md — 785 bytes
- catalog/nsfw/code-craft.md — 525 bytes
- catalog/nsfw/extraction-corpus.md — 1089 bytes
- catalog/nsfw/fleet-members.md — 2750 bytes
- catalog/nsfw/game-building.md — 2290 bytes
- catalog/nsfw/heads/ai-mcp-mcp-skill-over-mcp-async-operate-ache.md — 7499 bytes
- catalog/nsfw/heads/ai-mcp-mcp-skill-over-mcp-async-operate-ardor.md — 4870 bytes
- catalog/nsfw/heads/ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates.md — 4561 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-cinematic-locked-3d.md — 2419 bytes
- catalog/nsfw/heads/game-nsfw-character-bind-cup-grade.md — 5763 bytes
- catalog/nsfw/heads/daddy-style-discipline-apply.md — 2015 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-dialogue-ensemble-scenes.md — 2216 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-drawn-pose-cadence.md — 2116 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-emissive-3d.md — 1958 bytes
- catalog/nsfw/heads/game-nsfw-character-run-finish-tranche.md — 4453 bytes
- catalog/nsfw/heads/game-nsfw-character-build-fleet-parametric.md — 2933 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-frame-exact-long-loop.md — 2481 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-full-cadence-scenes.md — 1945 bytes
- catalog/nsfw/heads/game-title-build-hands-on.md — 1821 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-held-cel-animation.md — 1720 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-held-composition-2d.md — 2466 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-house-style-3d-ensemble.md — 2366 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-image-chain-sequences.md — 1826 bytes
- catalog/nsfw/heads/game-nsfw-character-produce-kotama-style.md — 3421 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-long-cycle-full-cadence.md — 3266 bytes
- catalog/nsfw/heads/ai-mcp-mcp-skill-over-mcp-async-operate-mesmer.md — 7261 bytes
- catalog/nsfw/heads/game-nsfw-authoring-author-moondeep-animation.md — 4307 bytes
- catalog/nsfw/heads/game-title-build-moondeep.md — 2729 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-multi-animator-3d-set.md — 2376 bytes
- catalog/nsfw/heads/ai-mcp-mcp-skill-over-mcp-async-operate-netorare.md — 4720 bytes
- catalog/nsfw/heads/game-corpus-night-school-study.md — 2103 bytes
- catalog/nsfw/heads/game-corpus-admit-ntr.md — 2536 bytes
- catalog/nsfw/heads/game-motion-use-pattern-cards.md — 2626 bytes
- catalog/nsfw/heads/game-design-plan-with-phorge.md — 3811 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-pixel-art-micro-loops.md — 2162 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-pixel-staging.md — 1935 bytes
- catalog/nsfw/heads/game-title-build-moondeep-plate-packages.md — 2726 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-seamless-micro-loops.md — 1715 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-short-cycle-vignettes.md — 2081 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-smooth-3d-interpolation.md — 2355 bytes
- catalog/nsfw/heads/game-title-develop-strobe.md — 1929 bytes
- catalog/nsfw/heads/game-title-strobe-publish.md — 2215 bytes
- catalog/nsfw/heads/ai-mcp-mcp-skill-over-mcp-async-drive-torogao.md — 2507 bytes
- catalog/nsfw/heads/game-engine-operate-torogao-editor.md — 2294 bytes
- catalog/nsfw/heads/game-nsfw-library-operate-torori-catalogue.md — 3653 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-tweened-panel-motion.md — 1980 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-tweened-puppet-loops.md — 2167 bytes
- catalog/nsfw/heads/game-nsfw-voice-build-voice-pipeline.md — 2414 bytes
- catalog/nsfw/heads/game-nsfw-grammar-author-voiced-long-form-scenes.md — 2072 bytes
- catalog/nsfw/heads/game-engine-iterate-wan-parity.md — 1999 bytes
- catalog/nsfw/media-production.md — 1430 bytes
- catalog/nsfw/publishing-release.md — 1053 bytes
- catalog/nsfw/research-writing.md — 849 bytes
- catalog/sfw/_index.md — 5194 bytes
- catalog/sfw/catalog.json — 456586 bytes
- catalog/sfw/character-animation-1.md — 9102 bytes
- catalog/sfw/character-animation-2.md — 8758 bytes
- catalog/sfw/code-craft-1.md — 9083 bytes
- catalog/sfw/code-craft-2.md — 9024 bytes
- catalog/sfw/extraction-corpus.md — 7927 bytes
- catalog/sfw/fleet-members-1.md — 9229 bytes
- catalog/sfw/fleet-members-2.md — 4443 bytes
- catalog/sfw/game-building.md — 8414 bytes
- catalog/sfw/heads/api-and-interface-design.md — 833 bytes
- catalog/sfw/heads/firebase-ai-logic-basics.md — 2747 bytes
- catalog/sfw/heads/firebase-basics.md — 7823 bytes
- catalog/sfw/heads/firebase-firestore.md — 6200 bytes
- catalog/sfw/heads/firebase-security-rules-auditor.md — 4943 bytes
- catalog/sfw/heads/firestore-rules-creation.md — 6885 bytes
- catalog/sfw/heads/github-personal.md — 438 bytes
- catalog/sfw/heads/diver-acp-maintain.md — 1492 bytes
- catalog/sfw/heads/a2a-agent-cards-author.md — 6716 bytes
- catalog/sfw/heads/security-file-intake-screen.md — 3316 bytes
- catalog/sfw/heads/security-agent-guard-commands.md — 2334 bytes
- catalog/sfw/heads/dev-agentscript-agentforce-author-agents.md — 2871 bytes
- catalog/sfw/heads/game-scene-animate-ambient-life.md — 2343 bytes
- catalog/sfw/heads/game-authoring-animate-a-character.md — 5875 bytes
- catalog/sfw/heads/game-motion-extract-grammar-atlas.md — 2819 bytes
- catalog/sfw/heads/media-art-direction-run-loop.md — 2577 bytes
- catalog/sfw/heads/game-re-run-assetripper-rung.md — 1943 bytes
- catalog/sfw/heads/ai-mcp-mcp-skill-async-develop-bacchetta.md — 2238 bytes
- catalog/sfw/heads/game-3d-rigify-blender.md — 2449 bytes
- catalog/sfw/heads/ai-mcp-mcp-skill-over-mcp-async-operate-bloch.md — 1905 bytes
- catalog/sfw/heads/fleet-brainstorm-elicit-design.md — 1802 bytes
- catalog/sfw/heads/game-re-read-bundle-native.md — 1957 bytes
- catalog/sfw/heads/bunker-binary-cache-operate.md — 2185 bytes
- catalog/sfw/heads/game-character-produce-character-art.md — 3192 bytes
- catalog/sfw/heads/media-transcription-transcribe.md — 5059 bytes
- catalog/sfw/heads/game-authoring-generate-companion-idle-animation.md — 2720 bytes
- catalog/sfw/heads/dev-rust-cargo-publish-crates.md — 2345 bytes
- catalog/sfw/heads/fleet-skills-generate-formal-verification.md — 2550 bytes
- … and 218 more files (index keeps 96)
