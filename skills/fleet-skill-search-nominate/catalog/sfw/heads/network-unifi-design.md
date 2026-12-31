---
name: network-unifi-design
description: >-
  Design and run a five-site network on UniFi Dream Machine
  Pro/Pro Max gateways: a non-overlapping subnet plan, zone-based
  firewall segmentation that isolates IoT/guest from clinical
  traffic, per-site IPsec tunnels to Azure, an explicit
  site-to-site decision, and the firmware/configuration
  discipline (staged updates, off-box backups, change log) that
  survives a one-person IT shop. Use when baselining a site,
  planning segmentation or VPN changes, or running the monthly
  firmware window. Companion to bacchetta curriculum Module 08.
metadata:
  origin_lane: qompassai
  content_label: sfw
  phi_handling: phi-adjacent
---


# Site Networking — UniFi (Five Sites) — Module 08

## Purpose

Each site's UDM Pro/Max is router, firewall, and controller in
one box — and a single point of failure. This skill applies one
identical, documented design at every site so behaviour is
boring, auditable, and recoverable. The checklist artefact is
`templates/unifi-site-checklist.md`.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/network-unifi-design/SKILL.md (~1430 est. tokens)
