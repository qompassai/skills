# Touch map — media-voice-speak

Spoken-audio skill: send the user a voice note or message, narrate text for a document or scheduled task, or read supplied text aloud as an audio file, in one voice or as a short labelled-voice dialogue. Host-contract skill — its bindings are roles, not named products.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none named (synthesis is one call per message/script through the host's speech-synthesis binding, not a binary this bundle invokes)
paths_read:
  - undetermined: the synthesis service's supported-language list and voice catalogue — checked through its binding before every render; the bundle names no product, host or local path
  - the text to be spoken, from the request / conversation / supplied passage (no fixed path)
paths_written:
  - undetermined: the finished audio file — its path and size are reported by the synthesis binding, and delivery attaches it to the user's conversation or passes it through a document's / scheduled task's own output steps; no fixed path is named in the bundle
processes_services:
  - none (no local unit, process or port; a live voice conversation is explicitly not run by this skill)
sibling_skills:
  - media-podcasts-produce (SK-0481) — named in the bundle as the podcast production method for researched multi-voice episodes, the different task
  - media-transcription-transcribe (SK-0491) — transcription of an existing recording, named in the bundle as a different task from this skill
external_services:
  - undetermined: external_services — the bundle names binding roles only (speech synthesis service, supported-language list, audio delivery route), never a product or host, so no service can be stated truthfully

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, evals/files/* (message, dialogue, passage and render-log fixtures)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-09)
