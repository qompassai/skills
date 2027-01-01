---
name: compliance-entra-build-baseline
description: >-
  Build and verify an Entra ID identity baseline for a small
  cloud-only healthcare nonprofit: the Conditional Access policy
  set (legacy-auth block, MFA for admins and all users, device
  trust, risk policies), break-glass discipline, privileged-access
  hygiene (separate admin accounts, PIM or compensating review),
  joiner/mover/leaver lifecycle, guest and service-principal
  inventories, and quarterly access reviews — all proven with
  reports, not impressions. Use when baselining a tenant,
  auditing MFA coverage, or preparing identity evidence for a
  risk assessment. Companion to bacchetta curriculum Module 06.
compatibility: Requires an Entra ID tenant with administrative read access and its actual licence SKUs verified first — Conditional Access needs Entra ID P1, risk policies and PIM need P2.
metadata:
  origin_lane: qompassai
  domain: infrastructure
  content_label: sensitive-data, privileged-ops
  phi_handling: phi-adjacent
---

# Entra ID & Identity Baseline — Module 06

## Purpose

In a cloud-only organisation, identity is the perimeter: every
other control eventually asks Entra "who is this and should
they?" This skill makes that evaluation trustworthy and proves it
with exports and reports. The checklist artefact is
`templates/entra-baseline-checklist.md`.

## Licence reality first

Verify the tenant's actual SKUs before designing: Conditional
Access needs **Entra ID P1** (in Microsoft 365 Business
Premium/E3/E5); risk-based policies and PIM need **P2**. Write
every licence gap into the risk register with either a budget ask
or named compensating controls — a gap recorded is governance; a
gap discovered by an auditor is a finding.

## The baseline policy set

Roll out in **report-only mode**, watch a week of sign-in logs,
then enforce. Security Defaults and CA are alternatives — if CA
is in use, Security Defaults must be off, and the tenant must
never sit in a gap between the two.

| # | Policy | Control | Licence |
|---|---|---|---|
| CA-01 | Block legacy authentication (all users excl. break-glass) | Block — legacy clients bypass MFA | P1 |
| CA-02 | Require MFA — admin roles | MFA, phishing-resistant strength preferred (passkey/FIDO2, CBA) | P1 |
| CA-03 | Require MFA — all users, all cloud apps (excl. break-glass) | MFA | P1 |
| CA-04 | Admin device trust | Compliant or hybrid-joined device for admin roles | P1 + Intune |
| CA-05 | Block unknown/unmanaged device platforms | Block | P1 |
| CA-06 | Sign-in risk | High risk → block or MFA + password change | P2 |
| CA-07 | User risk | High user risk → secure password reset with MFA | P2 |
| CA-08 | Admin portal MFA | MFA for Microsoft admin portals | P1 |

## Break-glass discipline

Two cloud-only `.onmicrosoft.com` emergency-access accounts,
permanent Global Admin, phishing-resistant credentials stored
sealed/offline, **excluded from every CA policy** (a CA
misconfiguration must not be able to lock you out of the tenant),
and **alarmed** — any sign-in pages the IT lead. Test quarterly;
an untested break-glass account is a hope, not a control.

## Privileged access

- Separate admin accounts: daily accounts hold no roles; admin
  accounts do no email or web.
- PIM (P2): eligible-not-active assignments, approval + MFA on
  activation, time-boxed. Without P2: a small permanent-admin
  list reviewed monthly, gap in the register.
- No standing Global Admins beyond break-glass plus one named
  human pair.

## Lifecycle & hygiene (where small orgs actually fail)

- **Joiner/mover/leaver:** creation tied to HR notice; role
  changes re-approved; **leaver disablement same day** —
  terminated-employee access is a recurring OCR settlement theme.
- **Authentication methods:** phishing-resistant for admins,
  Authenticator for all; SMS disabled for admins (SIM-swap).
  Drive the registration campaign report to 100%.
- **Guests:** quarterly inventory; every guest has a sponsor and
  an expiry. Stale vendor guests are a quiet backdoor.
- **Service principals / app registrations:** inventory them; an
  over-privileged app with a never-expiring secret is an admin
  you forgot. Prefer certificates or managed identities; expiry
  alerts on all secrets.
- **Access reviews:** quarterly for groups/roles with ePHI-system
  access; reviewers are the data owners, not IT alone. Output
  filed as SRA evidence.

## Verification, not vibes

- MFA registration report: registered / capable / enforced, per
  user — produce the number.
- Sign-in logs filtered to legacy client apps: must be **zero**
  after CA-01.
- CA policy export (Graph PowerShell) filed quarterly and diffed
  against this baseline.
- Risky users/sign-ins reviewed weekly (P2) or by documented
  compensating manual review.

## Gates

- Legacy-auth sign-ins = 0; MFA registration = 100% of active
  users.
- Break-glass pair exists, is CA-excluded, alarmed, and tested
  within the quarter.
- Permanent Global Admin list is the named minimum; guest and
  service-principal inventories are current within the quarter.
- Licence gaps are register rows, not surprises.

## Guardrails

- Preconditions: the tenant's actual SKUs are verified before any policy is designed, and the current state is proven with exports and reports, not impressions.
- Forbidden: designing a policy the tenant's licences cannot enforce and reporting it as a control; leaving a break-glass account unalarmed, untested or outside its CA exclusion discipline; treating a licence gap as a footnote instead of a risk register row.
- Stop conditions: an export disagrees with the recorded state, or a policy's licence requirement cannot be met — stop and file the gap as a register row rather than building on the assumption.
- Owner-escalation acts: granting permanent Global Admin, changing the break-glass pair, and accepting a licence gap are Owner acts under their tenant authorization; this skill builds and proves the baseline as authorized.

## Outputs

- Artefacts: the identity baseline of record — the Conditional Access policy set as built, MFA and legacy-auth reports, break-glass test evidence, privileged-access and guest and service-principal inventories, and quarterly access reviews.
- Homes: the tenant for the policies themselves; reports and inventories filed in the evidence tree the audit calendar names.
- Formats: exports and reports in the tenant's own shapes, with counts and dates quoted exactly as returned, never as impressions.
- Verification: legacy-auth sign-ins read back at zero and MFA registration at full coverage from the reports; inventories are current within the quarter they claim.
- Failure output: the gap or disagreement named with its register row — a baseline that could not be proven is reported as unproven, never as built.
