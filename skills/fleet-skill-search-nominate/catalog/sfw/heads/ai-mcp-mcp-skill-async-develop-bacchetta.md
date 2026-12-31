---
name: ai-mcp-mcp-skill-async-develop-bacchetta
description: >-
  Work on Bacchetta, Qompass AI's remote device provisioning MCP server
  (ai.qompass/bacchetta, version 0.3.0, 25 tools in eight groups):
  device inventory and diagnostics across Android, Windows and iOS,
  package install/update and reboot only through the pure decide()
  operator-approval gate, a real iOS MDM (check-in, command queue,
  SCEP identity, APNs push), the registry — an unchartered landed
  Snipe-IT-domain clean-room asset/custody/licence-seat layer — and
  the curriculum read tools serving an IT job-prep programme. Use
  when editing bacchetta code, docs or tests, adding a bacchetta_*
  tool, exercising the gate, checking STAGE0/STAGE1 fences, or
  syncing its version surfaces. Trigger keywords: bacchetta,
  ai.qompass/bacchetta, device provisioning, MDM, operator approval
  gate, BACCHETTA_HOME, registry custody, curriculum tools.
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires the primo mirror or a fresh clone of qompassai/bacchetta and the Rust toolchain; device actions run only through the server's operator-approval gate.
metadata:
  origin_lane: qompassai
  content_label: sfw
  phi_handling: phi-adjacent
---


# Bacchetta — device provisioning MCP (refreshed 2026-12-19, GQ-05)

Repo `qompassai/bacchetta` (renamed from `bosun` 2026-12-02; the old
name redirects — never author new `bosun` references outside history
files). MCP over stdio on rmcp, modern era only (2026-07-28):
sessions open with `server/discover`; a legacy `initialize` is
refused at the front door with typed error `-32022`.

**Install of record (primo): `/opt/bacchetta/bin/bacchetta`**,
specs pair at primo `/opt/bacchetta/specs/{server.json,agent-card.json}`,
mirror at primo `~/.GH/Qompass/bacchetta` (HEAD `7f300ee`, the card
regen on top of the 0.3.0 registry commit `7c3a8af`). There is no
`~/.local/bin/bacchetta` — the pre-refresh skill named that path;
it was wrong. The binary takes no `--version` flag: an unknown
argument is ignored and the server serves stdio, so never probe it
that way — version authority is the specs pair and the tree's
`Cargo.toml`s, all at **0.3.0**. Census of record:
`references/live-census-20261219.md`.

## The surface — 25 tools, eight groups

The pre-refresh skill claimed twelve tools in six groups. That was
the pre-0.3.0 surface. The installed card and the repo README agree
on 25 tools in eight role-shaped groups:

| Group | Tools | Access |
| --- | --- | --- |
| inventory | `bacchetta_device_list`, `bacchetta_device_get`, `bacchetta_device_register` | reads ungated; register gated |
| diagnostics | `bacchetta_device_diagnostics`, `bacchetta_package_list` | read-only, ungated |
| packages | `bacchetta_package_install`, `bacchetta_package_update` | gated mutations |
| power | `bacchetta_device_reboot` | gated mutation |
| mdm | `bacchetta_mdm_enrollment_profile`, `bacchetta_mdm_queue`, `bacchetta_mdm_send_push` | profile + push gated; queue read ungated |
| curriculum | `bacchetta_curriculum_obligations`, `bacchetta_curriculum_risks`, `bacchetta_curriculum_evidence`, `bacchetta_curriculum_tasks` | read-only, ungated |
| registry | `bacchetta_registry_assets`, `bacchetta_registry_asset`, `bacchetta_registry_alerts`, `bacchetta_registry_define`, `bacchetta_registry_enroll`, `bacchetta_registry_issue`, `bacchetta_registry_return`, `bacchetta_registry_transfer`, `bacchetta_registry_lifecycle` | reads ungated; mutations gated |
| gate | `bacchetta_gate_check` | read-only verdict |

### The registry — unchartered landed surface (not provisioning)

The nine `registry_*` tools are a second domain wearing this
binary: an accountability layer over the inventory — assets keyed
by cert fingerprint or asset tag, categories with fieldsets,
models, lifecycle (enrolled → ready ⇄ issued, ready ⇄
maintenance, → retired), gated custody issue/return/transfer,
licences with assignable expirable seats, kits issued and returned
as one act, an append-only hash-chained event log, and date-driven
alerts. It is a clean-room build of the Snipe-IT domain model
(landed 2026-12-16 as 0.3.0, commit `7c3a8af`; domain model and
workflows only — no Snipe-IT code, text, or schema; Snipe-IT is
AGPL-3.0; docs of record: `docs/registry.md`). Registry core only:
no web UI, no multi-tenancy, no LDAP/SCIM, no depreciation beyond
simple date fields. Whether asset registry is bacchetta's second
charter or a separate system is **an open user ruling** — until
ruled, record it in work as an unchartered landed surface, never
as part of the provisioning charter. State persists in
`registry.json` beside `inventory.json` under the same home
discipline; a corrupt file is an error, never a reset.

### The curriculum tools — a content programme, not provisioning

The four `curriculum_*` tools are read-only views over the IT
job-prep curriculum landed as docs in this repo
(`docs/curriculum/`, with `docs/curriculum/TOOLING.md` mapping each
module to its tool): obligations = the audit calendar and its
states, risks = the risk register, evidence = per-obligation
charter/report/remediation/closure presence, tasks = task-pack
checkbox totals. They serve that programme's artefacts; they are
not device-provisioning tools and no lane should present them as
such. (The employer's name appears nowhere in the curriculum —
user rule; keep it that way.)


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-develop-bacchetta/SKILL.md (~3474 est. tokens)
