# Touch map — writing-owner-voice-draft

Drafts and revises prose in the user's measured voice: load the bundled voice profile and corpus fingerprint, pick the register by genre, draft structurally, and score any draft of 200+ words deterministically with the bundled stylometry checker before delivery.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - python3 — runs scripts/stylometry.py (stdlib-only fingerprint measurement) and scripts/check_voice.py <draft-file> (deterministic draft scorer, no LLM) from the bundle
paths_read:
  - $HOME/workspace/custom-skills/writing-owner-voice-draft/references/ (voice-profile.md, corpus-manifest.md, fingerprint.json, stylometry-raw.json) (hatch)
  - $HOME/workspace/voice-profile/corpus/ (hatch) — the user-authored corpus pieces named in the manifest; one source piece of record on primo: ~/.Documents/l2ecorrpub.pdf (publisher PDF of the CORR letter)
paths_written:
  - the draft/revision itself, at the path the task names
  - corpus-manifest amendments only when a new sole-authored corpus piece legitimately enters (authorship basis stated, fingerprint rebuilt) — agent-written text is never padded into the corpus
processes_services:
  - none
sibling_skills:
  - none
external_services:
  - none — the checker and fingerprint are local and deterministic; no external service is contacted

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md where present, references/ and bundled scripts/bin where present
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-10)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
