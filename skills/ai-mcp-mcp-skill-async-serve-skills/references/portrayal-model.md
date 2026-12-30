# Portraying the architecture — the model in depth

Detail behind §8 of the body. The model in one line: skills
are one step with two doors, MCP is the layer underneath,
extensions are badges on that layer, and adapters stand at
seams. Never lay the elements out as sequential stations
(Skills → Skills over MCP → MCP): that implies every task
flows through all three and places served skills before the
MCP layer they ride on.

- **Skills are one step with two doors.** The base path is an
  agent loading a skill from its local tree (the SKILL.md
  progressive-disclosure model). Skills over MCP is the other
  door: a server serving skills from a registry snapshot to a
  connecting agent. It is a *delivery route* to the same
  artefact (§3), never a stage a task passes through after
  using a skill, and never a step between skills and MCP.
- **Layers, not a pipeline.** The harness/host is the frame
  the work runs inside. MCP is the layer underneath, carrying
  tools, resources, and prompts between host and servers.
  Served skills dip into that layer, because they ride the
  Resources primitive (§2 step 2) — draw the fork into MCP,
  not a station before it.
- **Extensions are badges on the layer.** Skills, Apps, Tasks,
  and their siblings are negotiated capabilities of the MCP
  layer, shown as badges or labels on it. An extension is
  never a station a job passes through, and a portrayal that
  routes every task through every extension is wrong even if
  each caption is individually true.
- **Adapters stand at seams, never in the middle.** Show each
  adapter placement at its actual seam, labelled, not implied:
  inside an MCP server box where the server fronts something
  that does not speak MCP (the agent sees only MCP); at editor
  protocol seams (LSP, DAP, ACP in diver); as surface faces
  over a shared framework-free core (CLI, TUI, MCP, A2A); and
  on the model itself (LoRA adapters on a frozen base). What
  an adapter never is: a step between using MCP and gaining
  extensions.
- **Verify every element against its primary source before
  portraying it.** Check each element against the current
  documentation and specification for that part of the chain
  (the MCP specification and its skills extension, the Agent
  Skills specification, the project's own harness and adapter
  definitions) and cite the source each caption stands on.
  Project practice is labelled as project practice and cites the
  project source — never dressed as specification. Anything
  left unverified is verified firsthand or stays out, with the
  omission named in the record, never quietly dropped.
- **The static form carries the same model.** Reduced-motion
  and static text state the two-doors model and each adapter
  placement in plain language, so the accurate portrayal does
  not depend on watching the animation.
- **Pre-presentation check.** Trace one ordinary task through
  the portrayal. If the trace implies the task passes through
  elements it never touches, or orders an element before a
  layer it depends on, the portrayal fails and is rebuilt to
  this section before it is shown — internal consistency of
  captions is not evidence the model is right.
