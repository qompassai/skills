---
name: ai-mcp-mcp-skill-over-mcp-async-operate-decepticon
description: >-
  Operate Decepticon (BitterSecurity, Apache-2.0), the autonomous
  red-team agent: operator-approved targets and read-only Rules of
  Engagement, Soundwave planning vs OPPLAN execution, specialist
  agents by kill-chain phase, two-network Kali sandbox, and its MCP
  server and operator skill. Written authorization only. Use when
  planning or running a Decepticon engagement. Trigger keywords:
  Decepticon, autonomous red team, RoE, OPPLAN, Soundwave, Sliver.
---

# Decepticon operations — governed autonomous red teaming

**Authorization scope: Decepticon runs only with an
operator-approved target and written Rules of Engagement — its own
README disclaims any use without explicit written authorisation,
and its operator skill states the rule this skill adopts verbatim
in substance: tools and skill retrieval do not grant target
authorization.**

## What it is, as shipped (not as marketed)

Decepticon (github.com/BitterSecurity/Decepticon, **Apache-2.0**)
is an autonomous red-team agent: reconnaissance, exploitation,
privilege escalation, lateral movement, and C2 executed by
specialist LLM agents rather than a scanner. The installable form
today is a **Python CLI + Docker Compose stack** (LangGraph-based).
The project's own roadmap is unusually candid, and this skill
teaches the candid version:

- A Rust port is in progress; the Rust runtime is an opt-in source
  preview, not the installable release.
- The desktop app is **not released**; there is no mobile app.
- Some CLI behaviour described in the README is current-`main`,
  unreleased — a source merge does not update installed images.
- Its XBOW benchmark numbers (102/104) are self-reported; cite
  them as the project's claim, not as a measured result.

Check `decepticon --version`, `--help`, `status --json`, and
`doctor --json` before acting on any engagement — the installed
release may differ from `main`, and the in-repo operator skill
forbids inventing shell forms (there is no `decepticon scan`).

## Governance model — the part to learn first

- **RoE is a read-only, operator-provisioned artefact.** Every
  engagement starts from an operator-approved target plus Rules of
  Engagement the agents cannot modify.
- **Planning is separated from execution.** Soundwave (a standalone
  planner graph) discusses the engagement and produces planning
  documents alongside the RoE; the execution orchestrator owns the
  **OPPLAN**. Plan mode is optional for Red engagements — but the
  separation is the lesson: the thing that plans is not the thing
  that acts.
- **Fresh context per objective; state lives outside the agents.**
  Findings persist to the workspace (`findings/FIND-*.md`,
  `report/`) and a Neo4j knowledge graph — not to agent memory.
  Report engagement progress only from those artefacts; a running
  container does not establish progress.
- **Specialists by kill-chain phase**: an orchestrator dispatches
  to recon, exploit, post-exploit, and domain specialists (Active
  Directory, cloud, reversing, smart contracts, OSINT, wireless,
  ICS, forensics, supply chain, and more), plus a separate
  vulnerability-research pipeline (scanner → detector → verifier →
  patcher → exploiter, state passed only via the knowledge graph).

## Isolation model

- **Two networks, no routing between them**: the management plane
  (`decepticon-net` — LiteLLM model gateway, PostgreSQL, Neo4j,
  the skill service, LangGraph) and the sandbox plane
  (`sandbox-net` — the Kali sandbox, C2 server, targets).
  LangGraph drives the sandbox via the Docker socket — protect
  that socket like a root credential, because it is one.
- All commands run in the hardened Kali sandbox; interactive tools
  (msfconsole, sliver-client, evil-winrm) run in **persistent tmux
  sessions with automatic prompt detection** — the mechanism that
  makes interactive offensive CLIs agent-drivable.
- Heavy specialist infrastructure (BloodHound CE, Sliver C2,
  Ghidra) is **spawned on demand** by the orchestrator and only
  then — it is not part of the always-on stack.
- Model access is tiered (eco / max / test profiles with
  credentials-aware fallback chains across providers, including
  local Ollama). Know which provider each tier sends engagement
  data to before the engagement starts — that is a data-handling
  decision, not a performance knob.

## Modes and integration

- `/mode red` for engagements; `/mode blue` is a local defensive
  investigation mode (Blue Cell sensor/log ingress) — see the
  defence companion for how the two sides meet. The project's
  attack → defend → verify "Offensive Vaccine" loop is a
  **roadmap item via a separate pre-release project**, not a
  shipped feature; do not plan around it.
- Decepticon registers as an **MCP server** for Claude Code and
  Codex (`decepticon mcp serve`), and `decepticon skill install`
  installs its operator skill. Registering the MCP server grants
  reach, not authorization — the RoE still governs every target.

## Defence cross-reference

`dev-lua-autonomous-agent-defend` covers detecting this class
of platform on a network you defend: sandbox-shaped egress,
spawned C2 infrastructure, tmux-driven tool cadence, and the
telemetry an autonomous chain leaves that a human operator's
doesn't.

## Companions

- `dev-lua-artex-operate` — the other platform in this set;
  ARTEX's evidence model is stricter, Decepticon's governance
  model is stricter; choose per engagement.
- `dev-lua-autonomous-agent-defend` — the defence pair.
- `dev-lua-pentest-script-engagements` — manual methodology and the
  engagement discipline both platforms inherit.

## Intake addendum 2026-12-24 — Engagement guard checklist

Guard pattern adapted clean-room from ARTEX-Ultra's guard layer (AGPL-3.0 — pattern only; the codebase is not adapted: fork-of-a-fork, no releases, a reported guard bypass), link intake 2026-12-24. Record: link intake 2026-12-24.

Engagement guard checklist (applies inside this skill's RoE/sandbox discipline): (1) Policy-gate every tool call at runtime against the engagement's Rules of Engagement before execution — plan-time approval alone does not authorise a call the RoE has since excluded. (2) Fingerprint the target for honeypot / hostile-target signals before engagement, and re-check on anomaly. (3) Keep credentials out of the agent process environment; broker them per call. (4) Treat detection content (Sigma / Suricata / MITRE rule sets) as quarantined intake: versioned, reviewed, and admitted before use — never fetched live mid-engagement. Defensive counterpart: `dev_lua_autonomous_agent_defend`.
