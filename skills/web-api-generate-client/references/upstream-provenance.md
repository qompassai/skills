# Upstream provenance

- **Source:** github.com/kalil0321/reverse-api-engineer, path
  `skills/reverse-api-engineer/`, commit
  `562e11efdb6d468d4d105b661ffe4ef4332bae2b` (repo HEAD at review;
  package version 0.17.0).
- **Licence:** MIT (repo-root LICENSE, © 2025 kalil0321). The
  licence text is carried in this bundle as `LICENSE`. This bundle
  is a modified work; changes are listed below.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-reverse-api-engineer.md`
  (verdict ADAPT, onto project tooling); staging copy with SHA-256
  inventory in
  `~/workspace/skill-batch4-20261219/sources/reverse-api-engineer/FETCH.md`.
- **Build precondition discharged:** the review had never read the
  `rae` CLI source (`src/reverse_api/`). Before this build, all 60
  files of that tree (~16,100 lines of Python plus the prompt
  templates and the Node cursor bridge) were read in full, static
  read only, nothing executed. The full record is
  [upstream-source-review.md](upstream-source-review.md). Headline:
  the review's capability account is confirmed, and its one
  load-bearing safety claim — taken from the upstream skill's
  `sessions.md`, that generated clients read credentials from the
  environment and never hardcode them — is **directly contradicted
  by the CLI's own generation prompts**, which mandate hardcoding
  all captured credentials. The adaptation proceeds on the review's
  terms, with that inversion named and reversed.

## Kept

The workflow shape: preflight dry-run before any capture, reuse of
prior captures instead of re-browsing, iteration on a held HAR,
generated code read and verified before it runs, cost reported
after a run, and the failure taxonomy's shape (classified errors,
no blind retries).

## Project changes

1. **The upstream CLI is not adopted.** Capture runs through the
   project browser route and HAR inspection through fathom's web
   stand-in tools (`inspect_web_capture` and the stand-in
   lifecycle). No unreviewed third-party binary, `npx`-launched
   MCP server, or model SDK becomes a dependency. Adopting the
   upstream CLI itself would need a separate user intake ruling.
2. **The credential rule is inverted back to the safe side.**
   Upstream's prompts order the model to hardcode all captured
   credentials, cookies, tokens and session data into generated
   clients ("No env vars, no config files, no manual setup
   required") and to implement automatic re-authentication. The
   project rule is the one the upstream skill prose claimed:
   credentials come from the environment or a user-controlled
   file at run time; a client with a baked-in secret is a defect.
3. **An authorization gate is added.** Upstream's boundaries are
   three bullets ("only capture sites the user is allowed to
   access"). The project skill opens a capture record naming the
   target, the authorization, the scope, the mode, and the HAR's
   retention before any capture; without one, the product is a
   plan only.
4. **HAR discipline is specified.** Upstream records HARs at full
   fidelity (response bodies embedded) with no redaction anywhere
   in the source and no retention rule, and persists tool results
   — HAR excerpts included — verbatim into on-disk run logs. The
   project rules are in
   [capture-discipline.md](capture-discipline.md): never pasted
   into chats/issues/commits, held per the record, deleted on its
   retention line.
5. **No live-authenticated-browser capture by default, no
   evasion.** Upstream's default provider attaches its agent —
   running with permission checks bypassed — to the user's live
   Chrome with their logins, and ships anti-detection stealth
   (fingerprint spoofing, `playwright-stealth`, an instructed
   TLS-fingerprint-cloaking fallback). The project default is a
   fresh capture context or the user's own manual capture;
   captcha/2FA/bot defences are never bypassed.
6. **No auto-install, no floating packages.** Upstream
   auto-installs its browser CLI globally (`npm install -g
   agent-browser@0`), starts servers from `npx -y …@latest`,
   auto-installs the Cursor bridge's npm dependencies, and its
   prompts instruct installing missing system packages for
   generated projects. The project workflow installs nothing as a
   side effect of a run; a generated client's dependencies are
   installed only with the user's word.
7. **Verification is an act.** Upstream's `report_client_verified`
   tool records any call and verifies nothing itself. The project
   rule: verified means read in full and run against the target
   with real data observed, by the agent doing the handover.
8. **Naming:** the upstream CLI's short name is `rae`, which
   collides with REA (morluto) in the project catalogue. This skill
   takes a function name with no shared short form, and neither
   name is used as a route.
