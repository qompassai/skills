# Touch map — tools, MCPs, processes, paths

What this skill touches when it runs, so a lane can see its whole
surface before starting.

## Surfaces and tools

- **The deliverable surface**: a standalone HTML file (SVG +
  optional WebGL canvas), opened from disk in a browser. No server,
  no build step, no network.
- **Capture/verification**: a headless or driven browser over CDP on
  127.0.0.1 only (the estate's browser routes; see SK-0692
  verify-session-evidence, `~/workspace/custom-skills/verify-session-evidence/references/recording-routes.md`) for
  screenshots, contact sheets, zooms and console capture.
- **Numbers readback**: the figure's own page state (readout
  elements, model variables) read through the same driven-browser
  session — never a re-implementation of the model beside the page.

## Estate neighbours

- **SK-0692 verify-session-evidence** — the verification standard
  this skill's verification reference defers to.
- **Consistent Care metaphor visuals** (hatch
  `~/workspace/consistent-care-hipaa-map-20261220/`) — the estate
  programme whose explainer figures this skill most directly
  serves; future figures of that class are authored under this
  skill.
- No MCP server is required or driven by this skill. If a figure is
  ever served as an MCP App surface, that is the app-surfaces
  skill's work (ai-mcp-mcp-app-async-author-app-surfaces), not this
  one's.

## Paths

- This bundle: hatch `~/workspace/custom-skills/dev-isometric-figure-build-figures/`,
  mirrored to primo `~/.local/share/skills/dev-isometric-figure-build-figures/`.
- Intake seat of record: hatch `~/workspace/anatomy-intake-20261221/`
  (upstream clone + inventory + grill RECORD.md).
- Figure deliverables live with the programme that commissioned
  them, never inside this bundle.

## Explicitly not touched

- No GitHub or third-party submission route (cut at adaptation —
  see provenance-and-divergences.md).
- No credentials, no `gh`, no session logs.
- No external network calls from the figure or its tooling.
