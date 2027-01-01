---
name: dev-rust-fintech-build-money-handling
description: >-
  Build money-handling Rust in the estate shape: monetary values are
  never floating point — a currency-tagged newtype over an exact
  decimal (rust_decimal) with an explicit, named rounding policy at
  every operation that can round; transactions are immutable,
  append-only records whose debits and credits must balance to zero
  before commit (money is never created or destroyed by a transfer);
  and every state change carries a structured audit entry with a
  trace id. Covers the money type, the balanced-transaction gate,
  rounding policy, and the checked procedure for adding a money
  operation to a core crate. Use when writing or reviewing Rust that
  moves, prices, ledgers, or settles money. Trigger keywords:
  fintech, money, amount, currency, decimal, rust_decimal, ledger,
  double entry, rounding, audit trail, transaction.
compatibility: >-
  Requires cargo/rustc and rust_decimal for monetary values; no floating-point money anywhere in the route. Runs on any estate Rust host (Linux first); ledger and audit artefacts are plain files in the project tree.
metadata:
  origin_lane: skills-sh-rust-100-batch5-20261218
  domain: software-development
  language: rust
  content_label: sensitive-data
---

# Rust FinTech — money, ledgers, and audit (estate shape)

One job: money code in this estate cannot lose, invent, or silently
round value. Three rules carry the whole skill, and each is enforced
by a type or a gate, never by convention alone:

1. **No float for money.** `f32`/`f64` cannot represent common
   decimal amounts exactly, so a float anywhere in a money path is a
   defect, not a style choice. Monetary values are a newtype over an
   exact decimal type (`rust_decimal::Decimal` is the crate of
   record for this shape; census its current stable version and pin
   it with the estate exact-requirement discipline before first
   use — never copy a version number from an example).
2. **Rounding is a named policy, applied once, at a named place.**
   Every operation that can produce more precision than the currency
   carries (division, percentage, FX conversion) takes an explicit
   rounding mode (e.g. half-even / bankers, half-up) as part of its
   contract. Accumulate exactly; round at the boundary where the
   value becomes a payable/receivable amount — never per intermediate
   step unless the domain rule says so in writing.
3. **A transaction balances or it does not commit.** Model a
   transfer as a set of postings (debits and credits) in one
   currency per posting; the transaction type's constructor sums the
   postings with checked decimal arithmetic and returns a typed error
   unless the net is exactly zero. There is no API that mutates a
   committed transaction: corrections are new, compensating
   transactions that reference the original's id (an append-only,
   event-style ledger), so the audit trail is the data itself.

## The shape of record

- **Money type:** `struct Money { amount: Decimal, currency: Currency }`
  in the framework-free core crate (the estate core/surface split:
  no web/CLI framework types in the core). `Currency` is a closed
  enum of the currencies the system actually settles, not a free
  string. Arithmetic between different currencies is not implemented
  — it is a compile error by absence; conversion is an explicit
  operation that takes a rate and a rounding policy and produces an
  audit entry.
- **Bounds (Tiger Style):** every external amount is validated at the
  boundary — finite decimal, scale no finer than the currency's
  minor unit unless the type is explicitly a sub-unit accumulator,
  and magnitude under a named per-domain maximum
  (`amount_abs_max`). Overflow in decimal arithmetic is a typed
  error, never a wrap or a panic.
- **Errors:** a typed core error enum distinguishes at least
  `CurrencyMismatch`, `UnbalancedTransaction`, `AmountOutOfBounds`,
  `RoundingRequired` (an operation would round but no policy was
  supplied), and `Overflow`. Callers decide recovery from the
  variant; error text is for humans, variants are for code.
- **Audit:** each committed transaction records id, timestamp source,
  actor, postings, and a trace/correlation id, written in the same
  atomic step as the balance change. Structured logging (the
  `tracing` conventions of the hosting surface) mirrors the audit
  record; the log is never the only copy of the trail.
- **Determinism:** ledger replay from the append-only record must
  reproduce balances exactly — no wall-clock, float, or hash-map
  iteration order may influence a posted amount.

## Checked procedure: add a money operation

1. State the operation in the core first: inputs as `Money` (or a
   validated sub-unit accumulator), the rounding policy it needs,
   and the typed errors it can return. If it needs no rounding, say
   why in the doc comment.
2. Write the failing tests first: exact-representation cases
   (0.1 + 0.2 class), the rounding boundary cases for the named
   policy (half-way values both directions), currency mismatch,
   unbalanced postings, and the magnitude bound.
3. Implement with checked decimal arithmetic only; any `as` cast to
   or from a float in the money path fails review on sight.
4. If the operation posts to the ledger, route it through the
   balancing constructor — no side doors that write postings
   directly.
5. Run the core gate: `cargo build --locked` + `cargo test --locked`
   for the core crate (on primo: under the heavy broker, cargo/test
   class, declared peak 12 GiB).

## Pitfalls / failure catalogue

- **Float at the edges** — parsing `"19.99"` through `f64` before
  converting to decimal reintroduces the error the type exists to
  prevent. Parse decimal from string/integer minor units directly.
- **Silent per-step rounding** — rounding every line item when the
  domain rounds the total (or vice versa) creates real, small,
  systematic discrepancies. The rounding point is a domain decision;
  record which one the code implements.
- **Mutable "fix-ups" to committed entries** — editing history
  destroys the audit trail. Compensating transactions only.
- **Stringly currency** — a `String` currency field lets mismatched
  arithmetic through. Closed enum; conversion is explicit.
- **Trusting a rate** — an FX or fee rate from outside is untrusted
  input: validate its bounds and record the rate used on the audit
  entry, or the transaction cannot be reproduced later.

## Gate list

- Core tests cover: exact decimal representation, both rounding
  directions at the half-way point, unbalanced-transaction refusal,
  currency-mismatch refusal, bound refusal, and ledger replay
  reproducing balances byte-for-byte.
- Grep gate: no `f32`/`f64` in the core money module.
- Discoverability: `muse.skill_search` for "fintech" or "rust_decimal"
  returns `dev-rust-fintech-build-money-handling`.

## Outputs

- Artefact: the money operation added to the core crate, its balanced-transaction record and its audit entry, landed in the project tree the procedure names.
- Verification: the balance-to-zero gate output and the audit-entry check for the operation's trace id; a change without that output on the record is not done.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
