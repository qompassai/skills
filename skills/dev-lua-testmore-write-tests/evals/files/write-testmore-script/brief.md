# Task brief — a TestMore script for a harness module

Diver's `ai.harness.policy` module (transitions and admission
decisions for harness runs) has busted specs but no TestMore
coverage. The TAP tree is `tests/testmore/`, alongside the
shipped `harness-events.t` and `harness-types.t`.

Write `tests/testmore/harness-policy.t` in the tree's idiom:

- A header naming the module, what it specifies, and the
  validation/adversarial counts.
- Self-locating `package.path` setup that lands on the tree
  holding `lua/ai/harness/policy.lua` — and a run proving the
  location arithmetic is right.
- The minimal host stub the module needs, declared before the
  require.
- 5 validation assertions (documented transitions admitted,
  decision shape) and 5 adversarial assertions (invalid
  transitions refused, wrong-type inputs named as errors),
  every assertion named, with an exact plan.

State the exact command that runs the tree, and report its
output. If a wrapper script is mentioned anywhere as the
runner, verify it exists before citing it.
