---
name: dev-glsl-redteam-attack-shaders
description: >-
  Red-team the Owner's own GLSL shaders: adversarial testing with hostile uniforms and inputs, NaN and Inf propagation, precision and driver-divergence abuse, unbounded loops and oversized dispatches, and divergent-flow derivative attacks — under authorised-work bounds, with evidence discipline (reproduction, driver and tool versions, minimal failing case). Composes the security engagement family. Use when attacking an estate shader, pass, or pipeline before it ships, or hardening one after a hang, black-frame, or cross-driver divergence report. Trigger keywords: shader red team, hostile uniforms, NaN propagation, driver divergence, GPU hang.
license: MIT
compatibility: >
  Requires the Owner's own GLSL shaders as targets, the Khronos toolchain (glslangValidator, glslc, spirv-val) for contract checks, and a stated recovery plan for hang-class probes (watchdog timeout, separate device, or a losable session). No attack runs on a machine whose session the Owner is using, and none against a shared or production service.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# GLSL red team — attack the Owner's own shaders

One job: break the estate's own shaders before a driver, a hostile
input, or a user's machine does. This is adversarial testing of the
Owner's own code under authorised work only — the sheepdog posture:
attack your own flock's fences, on the estate's own hardware and
projects, and leave evidence a defender can act on. It composes the
engagement family (`security-redteam-hackerone-run`,
`security-engagement-govern-run`, `security-source-first-audit-run`)
for engagement discipline and
`dev-glsl-tiger-style-apply-tiger-style` for the contract each attack
tests; the defensive test set itself belongs to
`dev-glsl-testing-write-tests`.

## Bounds

Own shaders, own pipelines, own hardware. Studied or third-party
shader text is read statically only, never executed to "see what it
does". No attack runs against a shared or production service, no
GPU-hang probe runs on a machine whose session the Owner is using,
and every hang-class probe runs with a stated recovery plan (watchdog
timeout, separate device, or a session that can be lost).

## Threat model

The attacker controls what the host feeds the shader: uniform values,
textures and buffers, vertex data, draw and dispatch parameters — and
chooses the driver and device the shader runs on. The assets at risk
are the frame (black, corrupted, or leaked neighbouring data), the
session (GPU hang or device reset), determinism (a frozen hashed
build that renders differently per driver), and the host (a shader
defect that becomes a host crash). The shader's contract header is
the claim set; every attack is a claim tested to destruction.

## Attack classes

1. **Hostile uniforms and inputs.** NaN, +Inf, −Inf, subnormals,
   negative sizes, zero resolution, extreme time, indices at and past
   named maxima, all-zero normals, degenerate triangles, textures of
   wrong format or zero size. Follow the value: a NaN that enters a
   ramp lookup, a blend, or a feedback pass rarely stays in one pixel
   — map how far NaN/Inf propagation actually travels and whether the
   contract's stated clamp or reject behaviour really happens.
2. **Unbounded work.** Loop bounds the host can influence, recursion-
   shaped include chains, texture-dependency chains past the header's
   stated maximum, compute dispatches oversized against the workgroup
   contract, and fragment workloads engineered for maximal cost
   (full-screen overdraw of the heaviest path). The finding is a
   measured cost or a hang, with the bound that should have stopped
   it named.
3. **Precision abuse.** Values chosen to expose `mediump` range and
   precision limits on ES, contraction-sensitive expressions whose
   low bits flip a branch or a ramp step, and precision qualifiers
   that disagree across stages. The claim under test is the header's
   precision story.
4. **Driver divergence.** The same source and inputs across the
   declared driver matrix, diffed: implicit conversions one compiler
   accepts and another rejects, derivative behaviour in divergent
   flow, `invariant` claims, layout padding read as data. Divergence
   is reported per driver with versions — "differs" without a matrix
   is not a finding.
5. **Interface abuse.** Binding collisions, blocks whose host struct
   has drifted, locations the host assumes but the compiler assigned,
   and fallback paths: force a pipeline build failure and observe
   whether the named safe shader really appears.

## Harness and evidence discipline

- One attack, one variable: the minimal shader, scene, and input set
  that reproduces the effect, reduced before it is reported.
- Every finding records: the contract claim tested, the exact input,
  the driver and device, glslangValidator/glslc and driver versions,
  the observed effect (frame capture, diff numbers, hang duration,
  compiler diagnostics), and the source hash. A finding that cannot
  be reproduced from its record is downgraded to a suspicion and
  labelled as such.
- Investigate and reproduce first: the confirmed mechanism is stated
  before any cure is proposed, and the cure is verified by re-running
  the same attack to failure.
- Severity is stated in frame/session/determinism terms (what a user
  sees, what a session loses), not in adjectives.

## Dynamic tool loading

Default surface: `glslangValidator`, `glslc`, `spirv-val`, and the
project's render harness on an isolated device or session. Extra
drivers and devices load only for the divergence matrix; hang-class
probes load only with their recovery plan stated.

## Gate

- Attack run: every contract claim in the target shader's header has
  at least one attack mapped to it, or is named untested with its
  reason in the record.
- Evidence: each finding reproduces from its record (input, versions,
  source hash) on the named driver; unreproduced items are labelled
  suspicion, never findings.
- Retest: each accepted cure is re-attacked with the original input
  and the attack now fails for the stated reason; results recorded
  beside the finding.

## Pitfalls

- **Random fuzzing without a claim** — noise inputs that find nothing
  provable. Catch: every attack names the contract claim it tests.
- **One-driver red team** — divergence is the shader-specific risk;
  a single driver cannot see it. Catch: the declared matrix or an
  explicit untested-driver residual.
- **Hang probes on the live session** — a device reset that takes the
  Owner's work with it. Catch: isolated device/session, recovery plan
  stated before the probe.
- **Findings without reproduction** — an anecdote is not evidence.
  Catch: the record reproduces it, or it is labelled suspicion.

## Guardrails

- Preconditions: the engagement is scoped before attacking — target shaders, surfaces in scope, isolation, and stop conditions recorded — and every attack runs against the Owner's own shaders on estate hardware.
- Forbidden: executing studied or third-party shader text to see what it does (static reading only); attacking a live service, another user's session, or a third-party build; reporting a code-reading hypothesis as a finding without a reproduction on the named driver.
- Stop conditions: an attack would touch anything outside the recorded scope — the engagement stops there; a finding that does not reproduce from its record (input, versions, source hash) is withdrawn to a suspicion.
- Owner-escalation acts: extending scope to any networked or third-party target, and accepting a confirmed finding as a known risk, are the Owner's acts; this skill attacks only the Owner's own shaders inside the recorded scope.

## Outputs

- Artefacts: the engagement report — confirmed findings each with its reproduction record (input, driver and tool versions, source hash, minimal failing case), the contract-claim coverage (claims attacked over total, untested named with reasons), and the post-cure retest record.
- Homes: the calling lane's record home; attack artefacts with the report, never in the target project's tree.
- Formats: one scripted attack per contract claim, re-runnable against a named source hash and driver; coverage reported as counted fractions, not adjectives.
- Verification: the Gate: every contract claim has an attack mapped or is named untested with its reason, each finding reproduces from its record on the named driver, and each accepted cure is re-attacked with the original input and now fails for the stated reason.
- Failure output: an unreproduced item reported as a suspicion with its hypothesis named — never promoted to a finding on a class name alone.
