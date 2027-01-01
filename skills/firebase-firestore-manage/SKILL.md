---
name: firebase-firestore-manage
description: >-
  Sets up, manages, queries, and configures Cloud Firestore databases (Standard/Enterprise edition), including data modeling, security rules, indexes, and SDK integrations (Web, Admin, Python, iOS, Android, Flutter). Use when adding or migrating app databases, creating/listing Firestore databases, defining data models/indexes, writing SDK queries, or integrating Firestore SDKs. For authoring or modifying Firestore Security Rules (firestore.rules), delegate to the firestore-rules-author subagent if subagent delegation is available, or use firestore-rules-creation otherwise. Don't use for Data Connect, BigQuery, or standalone Hosting, Auth, Storage/GCS, Crashlytics, or Functions tasks.
compatibility: This skill is best used with the Firebase CLI, but does not require it. Firebase CLI can be accessed through `npx -y firebase-tools@latest`.
metadata:
  author: Google LLC
  category: vendor-platforms
  domain: infrastructure
  content_label: privileged-ops
---

> **Estate note — provenance (not upstream content).** Reference skill vendored
> verbatim from Google's firebase/agent-skills repo (commit
> 99954a30898bb5ddc8152ee10e124dc3b4106bf7), Apache-2.0 (see LICENSE in this
> directory), vendored 2026-11-29 under the Owner's explicit approval.
> Everything below this note is upstream Google content, not estate rulings.
> Estate posture overrides upstream guidance where they conflict: Firebase
> work here is **Spark-plan-only** (no Blaze), and deploys, CLI logins,
> project creation, and other external/account actions are **Owner-gated** —
> prepare and verify locally; the Owner executes. Specific conflict: the
> IMPORTANT block below instructs deploying `firestore.rules` via the CLI —
> deploys are Owner-gated here; verify rules locally (emulator / dry-run) and
> hand the deploy to the Owner.
>
> **Estate caution — edition choice is unvetted (update lane U-SF,
> 2026-12-01; A-SF §2).** Upstream §1B below defaults a new database to
> **Enterprise edition** (`--edition="enterprise"`). That default is NOT
> estate doctrine: no estate run has ever created or chosen a Firestore
> database through this workflow, and nothing in the estate record has
> vetted Enterprise edition against this estate's Spark-plan-only
> posture. The one estate database in service (Canon-Lock) came with the
> scaffold cell — the scaffold/Spark shape — not from this default. Do
> not assume a default edition: stop and surface the edition choice as
> an Owner question before any database creation.
>
> **Estate note — dead delegation target (U-SF, 2026-12-01; A-SF §4;
> name cured 2026-12-19, skill-evals Phase 2 findings cure).**
> The `firestore-rules-author` subagent named in the description and the
> IMPORTANT block below does not exist in this estate. For rules
> authoring, follow the estate's rules-authoring skill directly:
> `firestore-rules-creation` is the upstream name of the skill vendored
> into the estate as **`dev-firestore-rules-firebase-author-rules`**
> (same upstream repo/commit; its estate note carries the full
> disposition of the delegation target).

# Cloud Firestore Database and Operations

> [!IMPORTANT] **Security Rules Authoring (`firestore.rules`)** Whenever setting
> up a Firestore-backed app or creating/modifying `firestore.rules`, configure
> `"firestore": { "rules": "firestore.rules" }` in `firebase.json` and deploy
> `firestore.rules`
> (`npx -y firebase-tools@latest deploy --only firestore:rules`), even if server
> routes use the Admin SDK:
>
> - **If subagent delegation AND the `firestore-rules-author` subagent are
>   available**: delegate authoring `firestore.rules` to the
>   `firestore-rules-author` subagent rather than writing `firestore.rules`
>   directly in the main agent.
> - **If subagent delegation is unavailable** (e.g., subagents not enabled in
>   the IDE) **OR `firestore-rules-author` is not installed**: read and follow
>   the `firestore-rules-creation` skill to write `firestore.rules` directly.

Before setting up dependencies, writing data models, or configuring security
rules, you MUST always identify the Firestore instance edition.

## 1. Instance Selection and Edition Detection

Run the following command to list current Firestore databases:

```bash
npx -y firebase-tools@latest firestore:databases:list
```

### A. Instance Found

1. For each database found, inspect its edition and details:

   ```bash
   npx -y firebase-tools@latest firestore:databases:get <database-id>
   ```

1. Ask the user which database instance they wish to target or if they would
   prefer to create a new instance.

1. Once the target instance is established:

   - If the **`edition`** is `STANDARD`, follow the guides under
     `references/standard/`.
   - If the **`edition`** is `ENTERPRISE` or native mode, follow the guides
     under `references/enterprise/`.

### B. No Instance Found (or New Requested)

If no databases exist or the user requests a new one, default to provisioning an
**Enterprise** edition database and ask the user what location to use. Run
`npx -y firebase-tools@latest firestore:locations` to get the list of options.
Suggest colocating with other resources if applicable.

Once the location is determined, create the database:

```bash
npx -y firebase-tools@latest firestore:databases:create <database-id> --edition="enterprise" --location="<selected-location>"
```

Proceed with using the guides under `references/enterprise/`.

______________________________________________________________________

## 2. Specialized Guides

Based on the identified or created instance edition, open and read the
corresponding reference guides:

### Standard Edition (`references/standard/`)

- **Provisioning**: Read [provisioning.md](references/standard/provisioning.md)
- **Security Rules**: See the `firestore-rules-creation` skill
- **SDK Usage**: Read [web_sdk_usage.md](references/standard/web_sdk_usage.md),
  [android_sdk_usage.md](references/standard/android_sdk_usage.md),
  [ios_setup.md](references/standard/ios_setup.md), or
  [flutter_setup.md](references/standard/flutter_setup.md)
- **Indexes**: Read [indexes.md](references/standard/indexes.md)

### Enterprise Edition / Native Mode (`references/enterprise/`)

- **Provisioning**: Read
  [provisioning.md](references/enterprise/provisioning.md)

- **Data Model**: Read [data_model.md](references/enterprise/data_model.md)

- **Security Rules**: See the `firestore-rules-creation` skill

- **SDK Usage**:

  > [!CRITICAL] **Mandatory Reference Reading** Before writing or modifying any
  > application code for Firestore Enterprise Edition, you **MUST** read at
  > least one of the relevant reference documents below for the target
  > platform/language to understand specific architectural requirements and
  > pipeline initialization patterns.

  Read [web_sdk_usage.md](references/enterprise/web_sdk_usage.md),
  [python_sdk_usage.md](references/enterprise/python_sdk_usage.md),
  [android_sdk_usage.md](references/enterprise/android_sdk_usage.md),
  [ios_setup.md](references/enterprise/ios_setup.md), or
  [flutter_setup.md](references/enterprise/flutter_setup.md)

- **Indexes**: Read [indexes.md](references/enterprise/indexes.md)

## Guardrails (estate addition — not upstream content)

- Preconditions: the target Firebase project and the database edition are named before any work; the edition choice for a new database is an Owner question (see the estate caution at the head of this skill), never the upstream Enterprise default.
- Forbidden: deploys of any kind as an agent act — including the firestore.rules deploy the upstream IMPORTANT block instructs; moving off the Spark plan; persisting credentials outside primo `pass`.
- Stop conditions: the next step is a deploy, a CLI login, a project creation, or an unvetted edition choice — verify locally (emulator / dry-run) and stop at the Owner act.
- Owner-escalation acts: deploys, CLI logins, project creation, and any Blaze-plan move are the Owner's acts; this skill prepares and verifies locally.

## Outputs (estate addition — not upstream content)

- Artefacts: the data model, index definitions, security-rules drafts, and SDK query/integration code the task asked for, following the matching standard/ or enterprise/ reference set for the named edition.
- Homes: the user's app project; rules and configuration drafts stay in the project tree for the Owner's deploy, never in this skill bundle.
- Formats: Firestore SDK code in the target platform's native form; rules in firestore.rules syntax; index definitions in the CLI's JSON form.
- Verification: rules verified locally (emulator / dry-run) before any handoff; the edition and project the work rests on are named with the result; no key material appears in delivered code.
- Failure output: the blocked step named with its posture reason (Owner-gated deploy/login/creation, unvetted edition) — never a deploy reported as done on a prepared command alone.

