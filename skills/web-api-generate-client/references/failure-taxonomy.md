# Failure taxonomy

Adapted from the upstream skill's `error_kind` table
(`references/troubleshooting.md` in the staged source), re-based
on the project workflow's steps. Every failed run is classified
before it is retried; an unchanged step that has failed twice is
reported, not run a third time.

| Kind | Where it fires | What to do |
|---|---|---|
| `misuse` | No goal stated, bad target, a refinement requested on a run with no HAR | Fix the request; re-run the preflight checks |
| `authorization` | The capture record cannot name an authorization for the target | Stop. Produce the plan only; name what would unblock capture |
| `config_invalid` | Project capture or stand-in tooling misconfigured; a recording fails its digest at verify | Fix the named setting or re-make the recording from its origin; never re-record over the same name to manufacture a pass |
| `permission_denied` | The OS or host refused a file or process | Check write access to the capture's holding place and the working directory |
| `network` | Site or model endpoint unreachable, a request timed out | Retry once; if it persists, check connectivity before rerunning |
| `capture_blocked` | Captcha, 2FA, device check, or bot defence stopped the flow | Do not bypass. Route to manual capture by the user, then continue from that HAR |
| `engine_failure` | The capture or generation tooling failed mid-run | Read the error text; rerun only after the cause is named |
| `credential_defect` | The generated client contains a baked-in cookie, token, or key | Regenerate under the credential rule; the defective client is not shipped or patched around |
| `interrupted` | The run was cancelled | Re-run in the background if a foreground step was cut off |
| `unknown` | Anything else, including rejected model credentials | Read the error text and classify before retrying; do not retry blindly |

Other cases:

- **The client runs but returns empty or wrong data:** the
  capture probably missed the request. Check the HAR inventory
  for the endpoint before re-engineering; if it is absent,
  re-capture with a goal that exercises it (for example "scroll
  to load page 2").
- **Auth works once, then fails:** the run-time credentials
  expired. Supply fresh ones at the client's run-time source;
  embedding captured values is a `credential_defect`, not a fix.
- **A refinement is requested on a live-session run:** those runs
  keep no HAR, so there is nothing to re-engineer from. Say so,
  and re-capture under the record in a HAR-keeping mode.
