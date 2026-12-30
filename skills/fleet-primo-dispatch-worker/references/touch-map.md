# Touch map — fleet-primo-dispatch-worker

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pass
  - git (consolidated task worktrees)
  - pax-seat (primo ~/.local/bin/pax-seat, worktree and stage modes; verify current modes on primo)
paths_read:
  - $HOME/AGENTS.md (machine: per-machine binding; source of the lane-killers)
  - $HOME/workspace/bin/primo-ssh (machine: hatch; the route for every primo check)
  - $HOME/workspace/engram-weights-as-code-review-20261208/REVIEW-AND-PLAN.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/night-hardening-20261208/T-B/MATRIX.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/night-hardening-20261208/T-B/harness/ (machine: hatch or primo (mirror trees exist on both))
  - /opt/muse/skills/custom-connector-setup/SKILL.md (linked for connector setup)
paths_written:
  - /tmp/pax-<name>-out.txt (machine: primo; lane output, read for the max-turns diagnostic)
paths_seated:
  - primo repo mirrors (one clone per repo; one consolidated git worktree per task, max agents inside it)
  - one shared cargo target per repo, with hash-verified staged binaries in each agent's private bin/<agent>/ inside the task worktree
processes_services:
  - none named in the bundle text
sibling_skills:
  - fleet-record-gate-check (SK-0263)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
    - binary: git
      provisioned_by: primo system install, not the flake
    - binary: pax-seat
      provisioned_by: primo project install at ~/.local/bin/pax-seat, not the flake
