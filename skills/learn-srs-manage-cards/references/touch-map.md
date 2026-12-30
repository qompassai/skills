# Touch map — learn-srs-manage-cards

Manage Anki flashcards (author, list, search, update, delete, review-and-rate) through the bundled scripts/anki.sh wrapper over the AnkiConnect add-on's local HTTP API in a running Anki desktop.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - scripts/anki.sh — bundled wrapper in this skill (machine: hatch), invoked as `$ANKI <action> [args...]`; a bash script using curl and jq to POST JSON (API version 6) to AnkiConnect
  - curl — sends the AnkiConnect request
  - jq — builds and parses the JSON bodies
paths_read:
  - the user's Anki collection via AnkiConnect — decks, models/fields, notes and due cards (collection path is Anki's own, not named in the bundle)
paths_written:
  - notes added/updated/deleted and card ratings in the user's Anki collection via AnkiConnect, each mutating action shown in full and explicitly approved first; a final sync action is part of the authoring workflow
processes_services:
  - Anki desktop process with the AnkiConnect add-on enabled, serving its local HTTP API at http://localhost:8765 (ANKI_URL overridable) — on the machine running Anki, per task
sibling_skills:
  - none named in the bundle
external_services:
  - none — AnkiConnect is a local add-on API on localhost; no hosted service is contacted

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, scripts/anki.sh, references/ankiconnect-actions.md, references/addon-dialect.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: curl
      provisioned_by: flake
      flake_attrs: curl
    - binary: jq
      provisioned_by: flake
      flake_attrs: jq
