# Provenance — what was consulted, what was not

Recorded 2026-12-08, at the build, per project provenance honesty.

**Written from:** the mechanism descriptions in
`records/` (§§1.1, 2.2, 3.1–3.4)
— the project's own review of Chen, Mao, Ge, Ren et al., "nanolize
Code with Agents", arXiv:2612.10354v1. The protocol names, statuses,
and refusal conditions are the review's adaptation design, not the
paper's text.

**Consulted at page level only:** the public repository page of
`github.com/NVlabs/nanolize` — by the review pass, for licence and
structure census (LICENSE: Apache-2.0; distribution shape: an agent
plugin carrying three skills and an MCP server). The review did not
enumerate the project's tools or read its prompts.

**Not consulted:** the NVlabs/nanolize source code, prompts, skills,
or MCP implementation — not read, not downloaded, not cloned for this
build. The toolset in `../scripts/` is an independent implementation
of the review's mechanism descriptions, in the project's own shapes
(stdlib Python, the project check-suite contract). Apache-2.0 would
permit code adoption; the project's clean-room habit and its phlow /
rmcp-era constraints make the upstream implementation a reference of
record, not a base. Whether the project ever adopts the tool itself is
a separate user ruling the review deliberately did not pre-empt.

**Project sources composed with:** the verifier clause and its
2026-12-08 sentinel-pair extension (AGENTS.md; kit 
`records/` §1.5);
fathom's spec-as-firewall programme shape; the skill-first,
server-on-evidence doctrine (graduation after two completed runs).
