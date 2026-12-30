# Touch map — learning-linkedin-study

LinkedIn Learning study system: shortlists courses against a goal from the public catalog, turns a chosen course's sections into study notes and drills, and tracks progress in a local tracker file; enrolment and playback stay the user's own browser actions.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none (no binary is invoked; catalog search is web search / the user's signed-in browsing)
paths_read:
  - $HOME/workspace/learning/<track>/TRACKER.md (machine: hatch) — read at the start of a session to resume
  - course material the user provides in-session: syllabus, the user's notes, transcripts / exercise files (machine: hatch, paths per course)
  - an existing track home where one exists (e.g. Salesforce programme files, machine: hatch; exact path per programme)
paths_written:
  - $HOME/workspace/learning/<track>/<course-slug>.md — study notes with drills (machine: hatch)
  - $HOME/workspace/learning/<track>/TRACKER.md — progress / weak-spots tracker, updated each session (machine: hatch)
processes_services:
  - none (no LinkedIn login, enrolment or playback automation, by the bundle's boundary)
sibling_skills:
  - learning-owner-teach (SK-0467) — the non-course lane; topics move between the two skills by the boundary in both bundles
external_services:
  - LinkedIn Learning (linkedin.com / LinkedIn Learning catalog) — public catalog pages without auth; the signed-in catalog, enrolment and playback are the user's own account session, never automated by this skill

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill.yaml, evals/files/* (goal, tracker and syllabus fixtures)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-09)
