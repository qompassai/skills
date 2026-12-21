# Measured basis — async tasks

- Seed battery §7.2 (the authoring machine `records/`,
  RECORD.md): the async phase is COMPLETE — T3/T4 cross-session
  collect succeeded 3/3 under all arms, and the phase's standing
  finding is that fathom task handles orphan on re-discover: a
  collecting session must go straight to `tasks/get` with the
  persisted handle. This skill's no-re-discover rule is that finding,
  operationalised.
- MCP Tasks surface law (project skill
  `ai-mcp-mcp-task-async-author-task-surfaces`): five-state lifecycle,
  server as sole decider, ttlMs/pollIntervalMs discipline.
