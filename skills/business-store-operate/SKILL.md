---
name: business-store-operate
description: >
  Run an online store day to day: catalog, inventory, orders, refunds, and
  fulfillment. Use for store operations, product changes, stock changes,
  order handling, partial refunds, print-on-demand listings, and freight.
compatibility: Requires a storefront system binding for the one named store; the payment processor, print-on-demand and digital storefront bindings are optional per operation.
metadata:
  origin_lane: platform-skills-adaptation-20261217
  domain: business-ops
  content_label: sensitive-data, privileged-ops
  adapted_from: "platform-bundled skill 'store-operations', method-only, 2026-12-17"
---

# Store Operations

## Host contract

This skill is model-agnostic: it runs on any host model that supplies the capabilities and bindings below. A binding is an adapter point — a role the host fills with its own service or tool; roles are named generically, never by product.

Assumed capabilities:
- Reasoning over store records and spotting mismatched totals or states
- Reading current state before proposing a change
- Drafting exact change summaries for approval

Bindings:
- **Storefront system** (required): provides products, collections, variants, inventory, orders, customers, discounts, and store analytics, with record identifiers and version or idempotency support where available.
- **Payment processor** (optional): provides payments, refunds, and dispute records for reconciliation.
- **Print-on-demand provider** (optional): provides base products, print providers, artwork handling, and production orders.
- **Digital storefront** (optional): provides digital products, sales, and payout records when the store sells downloads.

Approval discipline: show the exact change and get the merchant's approval before creating, editing, publishing, or deleting products, changing stock or prices, issuing any refund, or submitting any fulfillment or freight order that can charge the merchant. Cancellation, refund, and fulfillment each need their own approval.

## Provenance

Re-authored 2026-12-17 by lane platform-skills-adaptation-20261217 from the platform-bundled skill `store-operations`, method-only: the workflow, checks, and gates were restated in estate form and no source text was copied. Platform bindings in the source were replaced by the adapter points in the host contract. Audit entry: AUDIT.md `store-operations` in the lane programme home (hatch `~/workspace/platform-skills-adaptation-20261217/`).

## Identify before you act

- Identify the store and the exact product, variant, order, or customer first.
- Read the current record before acting; never work from memory of it.
- Keep distinct states distinct: visibility, stock on hand, reserved stock,
  payment status, and fulfillment status describe different things.
- Updating inventory does not mean an order shipped, and a payment does
  not mean an order was fulfilled.

## Change the catalog and inventory

- Change only what the merchant asked for.
- Preserve other variants, prices, tax settings, and shipping settings.
- A request to create a product does not authorize a promotion or any
  other catalog change.
- For a bulk change, review the complete intended set first.
- When the result is uncertain, try one item first, then proceed.
- Keep a per-item result for every bulk change.
- Use record versions and idempotency keys where the system provides them,
  so a retry does not duplicate a change.

## Print-on-demand listings

- Choose the base product, print provider, and variants together.
- Check production cost plus shipping cost against the selling price
  before the listing goes live.
- Do not publish a listing whose margin you have not checked.

## Handle orders, refunds, and fulfillment

- Treat cancellation, refunds, and fulfillment as separate actions.
- For a partial refund, confirm the exact amount and the exact items.
- Before submitting a fulfillment or freight order, show the cost, the
  provider, the destination address, and the delivery estimate.
- Compare freight quotes only on the same cargo, dates, and terms.
- Confirm a freight booking only from the provider's own record.
- Route customer messages about orders through the store's normal
  customer-outreach method, keeping the order record linked.

## Verify and report

- After a timeout or a lost response, read the record before repeating
  a change, because the first attempt may have succeeded.
- Retry only items confirmed unchanged, and report partial success
  plainly when only part of a set landed.
- Check totals, currencies, fees, and refunds against the merchant's
  own records.
- Link or name the records you changed in your report.

## Alternatives and discrepancy handling

- For complex variant changes, exporting the catalog and using a bulk
  import can be safer than many single edits; keep product and order
  identifiers intact through the round trip.
- Try a price or listing change on a few products before rolling it
  out to the whole catalog.
- For an inventory or delivery discrepancy, compare warehouse records,
  payment-processor records, and carrier records with the storefront,
  and report only what those records support.
- If no binding covers an operation, say so and name the missing role
  rather than improvising a route.

## Guardrails

- Preconditions: the store and the exact product, variant, order or customer are identified, and the current record is read before any change is proposed — never work from memory of a record.
- Forbidden: creating, editing, publishing or deleting products, changing stock or prices, issuing any refund, or submitting a fulfillment or freight order that can charge the merchant without showing the exact change and getting the merchant's approval for it; treating visibility, stock on hand and reserved stock as one state; letting a partial refund or cancellation stand in for the separate approval each of cancellation, refund and fulfillment needs.
- Stop conditions: the live record differs from the record the change was drafted against, or totals and states do not reconcile — stop and re-read rather than applying a stale change.
- Owner-escalation acts: each of cancellation, refund and fulfillment is the merchant's own approval act; this skill prepares exact change summaries and applies only what was approved.

## Outputs

- Artefacts: the store acts of record — the exact change summaries as approved, the applied changes read back, order and refund handling results, and discrepancy reports where records disagree.
- Homes: the storefront system for store objects; summaries and reports land in the home the task names.
- Formats: change summaries naming record identifiers, before and after values, and amounts with currency; reports quoting the store's own state names, not paraphrases.
- Verification: every applied change is read back from the storefront and reconciled against its approved summary; a refund reconciles against the payment record for the same order.
- Failure output: the discrepancy or refused change named with the record it failed on, and the store left unchanged, stated plainly.
