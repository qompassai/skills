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
  content_label: sfw
  phi_handling: phi-adjacent
---


# Entra ID & Identity Baseline — Module 06

## Purpose

In a cloud-only organisation, identity is the perimeter: every
other control eventually asks Entra "who is this and should
they?" This skill makes that evaluation trustworthy and proves it
with exports and reports. The checklist artefact is
`templates/entra-baseline-checklist.md`.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/compliance-entra-build-baseline/SKILL.md (~1687 est. tokens)
