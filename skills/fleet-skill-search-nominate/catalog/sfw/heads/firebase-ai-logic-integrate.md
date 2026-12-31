---
name: firebase-ai-logic-integrate
description: >-
  Integrates Firebase AI Logic (formerly Vertex AI for Firebase) into mobile and web apps (Android, iOS, Web, and Flutter) to call Gemini models from client code. Use when provisioning or initializing Firebase AI Logic, or adding Gemini features to an app: text generation, multimodal input, chat, streaming, structured output, hybrid on-device inference, App Check protection, or switching models with Remote Config.
metadata:
  author: Google LLC
  category: vendor-platforms
  version: 1.0.1
  content_label: sfw
---


> **Project note — provenance (not upstream content).** Reference skill vendored
> verbatim from Google's firebase/agent-skills repo (commit
> 99954a30898bb5ddc8152ee10e124dc3b4106bf7), Apache-2.0 (see LICENSE in this
> directory), vendored 2026-11-29 under the user's explicit approval.
> Everything below this note is upstream Google content, not project rulings.
> Project posture overrides upstream guidance where they conflict: Firebase
> work here is **Spark-plan-only** (no Blaze), and deploys, CLI logins,
> project creation, and other external/account actions are **user-gated** —
> prepare and verify locally; the user executes. Specific conflicts: the
> Agent Platform (Vertex AI) provider and the Nano Banana image-generation
> section both require the Blaze plan — out of scope under the Spark-only
> posture; the Gemini Developer API path is the project default.
>
> **Project note — `firebase-basics` is not in the project (2026-12-19,
> skill-evals Phase 2 findings cure).** The body below says to use the
> `firebase-basics` skill to check for Node.js/npm and to log in to the
> Firebase CLI. That is an upstream companion from Google's repo that
> was **not vendored into the project** — no skill by that name exists
> here (registry-verified). CLI login in this project is user-gated and
> follows `firebase-cli-setup` (the vendored, pinned firebase-tools
> route); check Node.js 20+ directly. Do not go looking for
> `firebase-basics`.

# Firebase AI Logic Basics

## Overview

Firebase AI Logic is a product of Firebase that allows developers to add gen AI
to their mobile and web apps using client-side SDKs. The app can directly call
Gemini models via Firebase AI Logic without the developer needing to manage a
dedicated backend. Firebase AI Logic was previously known as "Vertex AI for
Firebase".

It supports the two Gemini API providers:

- **Gemini Developer API**: It has a free tier ideal for prototyping, and
  pay-as-you-go for production
- **Agent Platform Gemini API** (formerly branded Vertex AI): Ideal for scale
  with enterprise-grade production readiness, requires Blaze pricing plan

Use the Gemini Developer API as a default, and only Agent Platform Gemini API
(formerly branded Vertex AI) if the application requires it.

______________________________________________________________________


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/firebase-ai-logic-integrate/SKILL.md (~3512 est. tokens)
