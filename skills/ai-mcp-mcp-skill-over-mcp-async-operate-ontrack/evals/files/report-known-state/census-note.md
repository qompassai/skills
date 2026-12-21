# Live-state note (as read by the skill's pass, 2026-12-19)

- the workstation /opt/ontrack/specs/server.json + agent-card.json: ontrack-mcp 0.2.0, identity ai.qompass/ontrack, 6 tools over the pipeline parse → geocode → distance matrix → TSP solve → export.
- Bounds and backends: MAX_STOPS 64 (typed refusal above); matrix backends haversine (default, offline, deterministic), osrm, google (key-configured only); open/closed route choice; depot_index default 0.
- Faces: MCP stdio (era 2026-07-28 only), loopback Streamable HTTP + bearer for the mobile bridge, MCP Apps status board via app_status. The release process belongs to ontrack-release-publish (), a different skill.
