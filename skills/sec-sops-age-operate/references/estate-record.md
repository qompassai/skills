# Project record — sops/age

Read firsthand 2026-12-30 on hatch: `game-light-show-publish/SKILL.md`
(primo sops answer store; fail-closed injection when the store or age
key is unavailable) and `signet-tooling-develop/SKILL.md` (age/SOPS
byte-compatibility as a format reference). Negative finding, stated
honestly: a grep for sops over hatch `~/workspace/custom-skills`,
`~/TOOLS.md`, `~/AGENTS.md`, and `~/MEMORY.md` found no other sops
usage and no `.sops.yaml`. Primo-side search was blocked in this run
(primo SSH reset by the egress proxy, 2026-12-30 20:04-20:15 PT);
coordinator: run `grep -R -l sops --include=.sops.yaml` over primo
project configs before enrolment and amend this file if a site appears.
No secret value or key material was read or copied.
