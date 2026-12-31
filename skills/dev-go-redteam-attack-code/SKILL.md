---
name: dev-go-redteam-attack-code
description: >-
  Red-team the owner's own Go code: adversarial testing of Go
  services, CLIs, and libraries against the Go threat model —
  data races and goroutine/resource exhaustion, SSRF through
  http.Client, template injection in text/template and
  html/template misuse, unsafe and cgo memory surfaces, archive
  and path traversal, and unbounded-input denial of service.
  Builds a small attack harness per surface, runs it under the
  race detector and bounded fuzzing, and records evidence the
  engagement way. Use when attacking, hardening-reviewing, or
  building an adversarial test pass over Go code the owner owns.
  Trigger keywords: Go red team, race condition exploit, SSRF
  Go, template injection, unsafe package, cgo, goroutine
  exhaustion, zip slip.
license: MIT
compatibility: >
  Requires the Owner's own Go code as the target under a named authorised engagement, the Go toolchain with the race detector and bounded fuzzing available, and an isolated copy or throwaway state for every attack run. Attacks never run against a live service, another person's system, or a third-party codebase.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Go red team — attack your own Go code

One job: find where the owner's own Go breaks under adversarial
input before someone else does — sheepdog work: attack your own
flock's fences. Scope is the owner's code and systems under an
authorised engagement only; the engagement method (rules of
engagement, evidence handling, reporting) is composed from the
`security-*` family — `security-engagement-govern-run` for bounds,
`security-source-first-audit-run` for source-first review,
`security-wstg-run-checklist` where a web surface applies. This
skill carries the Go-specific threat model and harness. Code
standard for the fixes: `dev-go-tiger-style-apply-tiger-style`.

## Bounds before attacks

- Named target, named owner authorisation, named window — from
  the engagement record, never assumed. Anything outside the
  named target is out of scope even if reachable from it.
- Attacks run against a local or staging instance of the code,
  never a third party's deployment. Load and exhaustion tests
  run bounded (fixed request counts, fixed durations, fixed
  concurrency) with the bound written in the harness.
- Every finding is reproduced from a clean state before it is
  reported; a crash without a reproducer is a lead, not a finding.

## The Go threat model (attack surface by surface)

1. **Concurrency.** Data races that corrupt state or bypass
   checks (map written from two goroutines, check-then-act on
   shared state, lazy-init singletons). Goroutine and resource
   exhaustion: endpoints or parsers that spawn unbounded
   goroutines, unbounded reads (`io.ReadAll` on attacker bytes),
   missing server timeouts, slow-loris-shaped slow bodies.
2. **HTTP client / SSRF.** `http.Get`/`http.Client` calls on
   user-influenced URLs: internal addresses, redirect chains into
   internal space, DNS rebinding between check and dial, missing
   response-body bounds, no timeout. Also the server side:
   request smuggling shapes via malformed headers the stack
   passes through, and oversized headers/bodies.
3. **Templates.** `text/template` used where `html/template`
   belongs (no contextual escaping → XSS), template text built
   from user input in either package (template injection —
   the template itself is code), and `{{template}}` actions
   reaching unexpected fields/methods.
4. **unsafe and cgo.** Every `unsafe.Pointer` conversion is a
   memory-safety claim to falsify: alignment, lifetime, bounds.
   cgo boundaries: C-side buffer handling, freed-memory use,
   integer width mismatches, and build tags that silently enable
   cgo paths. `//go:linkname` and assembly get the same scrutiny.
5. **Files and archives.** Path traversal (`../`, absolute paths,
   symlink following) in file serving and extraction; zip/tar
   slip on archive entries; decompression bombs; permissions on
   created files; `os/exec` with attacker-influenced arguments
   or lookup paths (command injection, PATH hijack).
6. **Data and crypto misuse.** SQL built by concatenation,
   `math/rand` where `crypto/rand` is required, TLS verification
   disabled (`InsecureSkipVerify`), weak or home-rolled token
   comparison (non-constant-time), deserialisation of untrusted
   `encoding/gob` streams.

The full per-surface probe table is in
[references/threat-model.md](references/threat-model.md).

## The harness

- One small Go module per engagement target, kept outside the
  target tree: attack cases are ordinary Go tests and programs
  using `net/http/httptest` or a locally run binary, the race
  detector, and bounded native fuzzing (`testing.F`) for parser
  and decoder surfaces.
- Each attack is a named case with: the surface, the input, the
  bound it runs under, the expected-safe behaviour, and the
  observed behaviour. Concurrency attacks run under
  `go test -race` and at stated goroutine counts.
- Fixes are verified by re-running the same case to safe, plus
  the target's own gate (`go test ./...`) — an attack that no
  longer reproduces and a suite that still passes.

## Evidence discipline

- Record per case: target commit, harness command verbatim,
  bounds, observed output (status, race report, crash, leaked
  data class — never the leaked secret itself), and disposition
  (confirmed / not reproduced / fixed-verified).
- Secrets or personal data reached during an attack are named
  by class and location only, never copied into the record.
- The engagement record closes ADOPT-style: every surface in the
  threat model is either attacked with a recorded result or
  named as not-applicable with its reason. Residual line always.

## Gate

- Harness builds: `go vet` clean, `gofmt -l .` empty.
- Every attack case runs bounded and its result is recorded;
  concurrency cases under `go test -race`.
- Confirmed findings each carry a clean-state reproducer.
- Fix verification: the same case re-run to safe and the
  target's `go test ./... -count=1` passing.

## Pitfalls

- **Attacking outside the named scope.** Reachability is not
  authorisation. Catch: the engagement record names the target;
  stop and re-scope rather than wander.
- **Unbounded exhaustion tests.** An unbounded load test is an
  outage you caused. Catch: fixed counts/durations/concurrency
  written in the harness before it runs.
- **Race claimed without the detector.** "Looks racy" is a lead.
  Catch: a `-race` report or a deterministic reproducer, or the
  finding is recorded as not reproduced.
- **Reporting the secret.** Copying reached credentials into the
  record multiplies the exposure. Catch: class and location only.
- **Fix asserted, not re-attacked.** Catch: the same case re-run
  to safe is part of the finding's closure.

## Guardrails

- Preconditions: the engagement is scoped before attacking — named target, named Owner authorisation, named window, from the engagement record, never assumed — and every attack runs on the isolated copy.
- Forbidden: attacking anything outside the named target even if reachable from it; unbounded fuzzing or exhaustion probes against shared infrastructure; reporting a code-reading hypothesis as a finding without a clean-state reproducer; fixing code outside the engagement's remit instead of reporting the finding.
- Stop conditions: an attack would touch a real service, another person's system, or anything outside the recorded scope — the engagement stops there; a finding that does not reproduce from a clean state is withdrawn to a suspicion.
- Owner-escalation acts: extending scope to any networked or third-party target, and accepting a confirmed finding as a known risk, are the Owner's acts; this skill attacks only the Owner's own code inside the recorded scope.

## Outputs

- Artefacts: the engagement report — confirmed findings each with a clean-state reproducer artefact, the attack-surface coverage (races/exhaustion, SSRF, template injection, unsafe/cgo, traversal, unbounded input — attacked over total), and the fix-verification re-run record.
- Homes: the calling lane's record home; harness and reproducer artefacts with the report, never in the target project's tree.
- Formats: a small attack harness per surface, run bounded under the race detector and bounded fuzzing per the Gate; every confirmed finding re-run after its fix to safe.
- Verification: the Gate: the harness builds clean (vet, gofmt), every attack case runs bounded with its result recorded (concurrency cases under -race), confirmed findings each carry a clean-state reproducer, and fix verification re-runs the same case to safe with the target's go test ./... -count=1 passing.
- Failure output: an unreproduced item reported as a suspicion with its hypothesis named — never promoted to a finding on a class name alone.
