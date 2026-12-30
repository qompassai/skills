# Touch map — media-podcasts-produce

Podcast production skill: research, script and produce an episode, briefing or narrated summary with one or more voices, then deliver, publish or schedule it only within the scope the user authorised. Host-contract skill — its bindings are roles, not named products.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none
paths_read:
  - undetermined: the episode catalogue — past episodes with topics, series, cast and publication state, read through the host's catalogue binding to avoid repeating ground; no product or path is named
  - undetermined: the speech-synthesis voice library — eligible voices, identifiers and supported narration languages, through its binding
paths_written:
  - undetermined: the produced episode — the producer binding validates and synthesises the script, generates cover art and records the episode in the catalogue, returning its path and duration; no fixed path is named in the bundle
  - undetermined: a published episode / syndication feed and any recurring-episode scheduler job — only through the optional publishing / scheduler bindings and only on the user's explicit ask
processes_services:
  - undetermined: a recurring episode job under the optional scheduler binding — its unit / schedule is the host's, not named in the bundle; no local unit or port is stated
sibling_skills:
  - media-voice-speak (SK-0496) — named in the bundle as the plain spoken-audio method to use instead for a single voice message or verbatim reading
external_services:
  - undetermined: external_services — the bundle names binding roles only (episode producer, catalogue, voice library, optional publishing service, scheduler, music/audio library), never a product or host, so no service can be stated truthfully

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, evals/files/* (episode briefs and casting notes)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-09)
