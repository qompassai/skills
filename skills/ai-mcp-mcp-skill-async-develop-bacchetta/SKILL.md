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
  domain: infrastructure
  language: rust
  content_label: sensitive-data, privileged-ops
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
charter or a separate system is **an open Owner ruling** — until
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
Owner rule; keep it that way.)

## The gate (the product's centre)

Every mutation passes `gate::decide` — a pure function (no I/O, no
clock, no ambient authority). A mutation is allowed only when:

1. the target device **declares the capability** the action needs
   (checked first — an operator cannot approve a device into a
   capability its platform does not have), and
2. the call carries an operator approval
   (`operator_approval.approved_by`, non-empty).

Denials are typed (`capability_not_declared`,
`operator_approval_required`, `device_not_found`, …) and return
before the store or any backend is touched. Reads (inventory
get/list, diagnostics, package list, MDM queue, registry reads,
curriculum reads, `bacchetta_gate_check`) are ungated because they
change nothing. Never add a mutation that reaches a backend without
a `decide()` verdict, and never let an approval be inferred from
ambient state — it travels with the call.

The registry expansion held this discipline: its six new gate
actions (`registry_define`, `registry_enroll`, `custody_issue`,
`custody_return`, `custody_transfer`, `registry_lifecycle`) are
registry-internal — operator approval required, no device
capability — and on an allow the server builds the stored
Acceptance (approver, verified flag, canonical plan, plan hash,
timestamp), which is the gate's approval artefact on the event log.

Stage 1's verified approval channel: when the server holds an
approval key (`$BACCHETTA_HOME/approval.key`, 0600), an approval
counts only with a token minted by `bacchetta approve` — HMAC-bound
to the action, the device, the approver, and a ≤ 1 hour expiry —
passed as `operator_approval.token` and verified before the gate
runs. Keyless deployments keep the presented-object semantics.

## Stage state — read STAGE0/STAGE1 as history, gate still open

`STAGE0.md` / `STAGE1.md` in the tree are pre-rename records: both
are titled "Bosun", describe work in `~/.GH/Qompass/bosun` and
`BOSUN_MDM_*` env, and are history-of-record, not current
documentation — the live env family is `BACCHETTA_*` and the live
subcommands are `bacchetta mdm-serve`, `bacchetta ca-init`,
`bacchetta approve`. What they carry that is still live: the
**Stage 1 completion gate is OPEN**. The MDM server-side build is
landed and proven against a simulated device (check-in, command
queue, SCEP step, APNs push); the two real-iPhone round-trips
(`DeviceInformation`, then `InstallApplication`, by push +
check-in) remain, behind the Owner's push-certificate steps. Do
not describe the MDM as exercised against a real device. Android
and Windows backends are likewise implemented but **not yet
exercised against a live device** (Stage 2).

Capability model (from the README, served inside each device
record): Android (ADB) and Windows (SSH + winget) declare the full
set; iOS unenrolled declares nothing, enrolled-unsupervised
declares diagnostics + installed-app query, enrolled-supervised
additionally declares package install/update and OS update
scheduling; iOS does not declare the transport-style reboot.

Boundary charter (Android overlap — Owner ruling, M-11
Pair 3 Option A, 2026-12-20): **bacchetta owns enrolled
fleet devices** — provisioning, inventory, diagnostics,
package management and power over devices under
management, every mutation through `decide()` with a
named operator approval. Fathom-android owns artefacts
and unenrolled/attached devices under RE census: static
APK inventory, device census as artefact evidence, and
install/launch/pull/logcat in service of an extraction
or verification gate. The discriminator is **enrolment
+ purpose**: a device bacchetta manages is bacchetta's
even when the question is diagnostic; a device attached
for a title/artefact investigation is fathom's even when
the verb is install. The two gates are different
disciplines for different risks (operator approval vs
RE-seat policy) — never treat them as interchangeable.
Caveat of record: fathom-android's on-device behaviour
is refusal-contract-proven only (no device attached
during its evals); revisit this line if the first
live-device fathom lane shows the two surfaces
contending for the same handset in practice.

## HIPAA — the cited doc is not in the tree

The pre-refresh skill carried a HIPAA applicability section citing
`docs/hipaa-applicability.md` as its doc of record. **That file
does not exist in the live tree** (searched 2026-12-19; `docs/`
holds `capabilities.md`, `curriculum/`, `registry.md`). Do not cite
it, and do not present the old summary (BAA preconditions, Claude
Code / hosted-connector eligibility) as bacchetta's record — a
lane that needs a HIPAA applicability position for a deployment
must re-derive it from primary sources in its own act. What stands
without that doc: whether bacchetta's data (inventory,
diagnostics, MDM, registry custody) is PHI is the deployment's
classification, and no tool input schema should carry identified
individuals' health information on the assumption a schema is a
protected store.

## Surface discipline

- Every tool annotated from birth; every input schema an object with
  an explicit `properties` key. No `outputSchema` is published while
  backend result shapes are unstable — an unenforced schema is
  decoration; the departure is deliberate and closes when Stage 1/2
  live exercises pin the shapes.
- Operator environment is `BACCHETTA_*` (`BACCHETTA_HOME`,
  `BACCHETTA_MDM_*`, `BACCHETTA_APPROVAL_KEY_FILE`). Renamed
  approvals use the `bacchetta-approval-v1` token domain and
  `bacchetta-cmd-` MDM command UUID prefix; pre-rename tokens were
  ≤1 h TTL, so none strand.
- The deployed binary is replaced only by a named act — a repo
  landing does not silently update `/opt/bacchetta/bin/bacchetta`.

## Version surfaces

Current version **0.3.0** everywhere it moves: root package + the
three member crates (`bacchetta-ui-core`, `bacchetta-tui`,
`bacchetta-gui`) — all four `Cargo.toml`s — the `server.json`
top-level `version`, and `.well-known/agent-card.json`, moving
together in one commit, with a CHANGELOG entry. One deliberate
exception: `server.json` `packages[0].version` still reads `0.2.0`
in the live specs pair — that field is the MCP Registry package
entry and moves only on republication, a separate Owner-authorized
act (the registry-core record documents the pattern; it is not
drift). The published crate carries a `repository` field pointing
at the GitHub repo. Development register (SemVer 0.x).
A repo version landing is **not** a crates.io or MCP Registry
republication — those are separate Owner-authorized acts (the
Registry republication additionally needs a live
`mcp-publisher login`; an expired saved JWT is a named blocker,
not a defect). Surface-sync procedure: `ai-mcp-mcp-skill-async-verify-publish`;
crates route: `dev-rust-cargo-publish-crates`.

## Working rules

- Measure the suite on a pristine clone of the live head before
  and after a change (`cargo test --workspace`, counted
  mechanically); state expected arithmetic before the after run.
- Land via the Git Data API (non-force) with remote read-back;
  never plain `git push`. Primo's mirror is parked — work in a
  fresh clone and clean it up at lane end.

## Guardrails

- Preconditions: the work starts from a pristine clone of the live head, measured before any change; STAGE0/STAGE1 fences are read as history with the gate still open.
- Forbidden: package install/update or reboot outside the pure `decide()` operator-approval gate; plain `git push` (landing is via the Git Data API, non-force, with read-back); authoring new `bosun` references outside history files.
- Stop conditions: the gate refuses, a version surface disagrees with the tree, or the HIPAA-cited doc's absence blocks the claim being made — stop and name it.
- Owner-escalation acts: device actions against real devices, registry republication, and crates publishing stay Owner-gated.

## Outputs

- Artefacts: code, docs, and test changes in the bacchetta tree, with every version surface (Cargo.toml / server.json / agent-card) synced in the same change.
- Homes: a fresh clone of `qompassai/bacchetta` for the lane; primo's mirror is parked and is not the work tree.
- Formats: Rust (rmcp, modern era only) and the repo's existing doc shapes.
- Verification: `cargo test --workspace` counted mechanically on the pristine clone before and after, with the expected arithmetic stated before the after run.
- Failure output: the failing test or gate verdict verbatim, with counts; no landing on a red suite.
