---
name: home-listings-search
description: >
  Find and compare homes to buy or rent in the market the user is looking in,
  deduplicate listings across portals, compare full monthly cost and travel
  time, and plan open-house visits or request private tours. Use for home
  search, rental search, listing comparison, open house, and tour planning.
metadata:
  domain: business-ops
---

# Home Search

## Host contract

This skill is model-agnostic: it runs on any host model that supplies the capabilities and bindings below. A binding is an adapter point — a role the host fills with its own service or tool; roles are named generically, never by product.

Assumed capabilities:
- Reasoning over the user's stated requirements and tradeoffs
- Reading and comparing structured listing data and page text
- Drafting a short, evidence-led shortlist with links and reasons

Bindings:
- **Listing search** (required): search the main listing portals and the listing agent's or property manager's own page for the market in question, returning current listings with price, status, and viewing details.
- **Route and travel-time service** (required): door-to-door travel times between addresses, used for commute and visit-day comparisons instead of straight-line distance.
- **Places lookup** (optional): schools, groceries, parks, and transit near a listing.
- **Calendar** (optional): read free time and create visit events when the user asks for a planned visit day.
- **Web page reader** (optional): re-check a listing's current status, price, and viewing times on the portal and the agent's own page.

Approval discipline: searching and comparing need no approval. Booking a private tour, creating calendar events, and any step toward an offer or purchase need the user's explicit approval first; a tour confirmation never authorises an offer.

## Provenance

Re-authored 2026-12-17 by pass records/ from the platform-bundled skill `home-search`, method-only: the workflow, checks, and gates were restated in project form and no source text was copied. Platform bindings in the source were replaced by the adapter points in the host contract. Audit entry: AUDIT.md `home-search` in the task programme home (the authoring machine `records/`).

## Establish what counts as a fit

- Start from the area, budget, property needs, and timing the user gave, and begin a useful search with them.
- Ask for more only when missing detail would prevent useful work or change the choices.
- Separate firm requirements from preferences that a strong home might justify relaxing, and say which is which.
- Note whether the search is to buy or to rent; the cost comparison differs between the two.

## Search and deduplicate

- Search the market where the home is, through the listing search binding: the main portals for that country and city, plus the agent's own page.
- Learn how that market quotes price, rent, and fees before comparing — weekly versus monthly rent, agent fees, key money, and similar local conventions change what a figure means.
- Merge duplicates of the same property appearing on several portals into one entry, keeping the most complete and most recent facts.
- For each candidate record the asking price or rent, availability status, layout, condition, recurring charges, and location.
- Keep facts taken from the listing apart from your estimates and from information that is simply missing; label each kind plainly.

## Compare on full cost and travel

- Compare monthly cost as well as headline price: a higher asking price can still mean a lower monthly cost once financing, taxes, insurance, and association or service charges are counted.
- Include taxes, insurance, and recurring charges when they are available, and label every figure that is an estimate.
- For a commute or another regular journey, compare travel time from the route service, not distance.
- Where portals disagree on price, status, or viewing times, check the original listing or the agent; a stale portal entry does not prove a home is available.
- Use local public records and mapping tools for property taxes and parcel boundaries where available, and keep those findings apart from the seller's claims.

## Present the shortlist

- Show a few homes, each present for a reason: lower total cost, less travel, more usable space, or a better fit on a firm requirement.
- Link each property and say briefly why it fits and what its main tradeoff is.
- Do not invent a listing, a price, or a viewing time; if a fact is unverified, say so next to the candidate it belongs to.

## Arrange visits

- An open house needs no booking; a private tour needs confirmation from the agent or booking service before it counts as arranged.
- Keep the number and timing of bookings inside what the user asked for.
- Plan a visit day only when the user asks. Using the calendar binding, check free time first, then choose up to three open houses, or the number the user wants.
- Get driving times from the starting point to the first home and between homes from the route service, and keep each visit on its real day.
- Schedule each visit for about thirty minutes inside its open-house window, starting after the drive to it.
- Create one event per visit, titled with the street address, carrying the full address as its location and only the listing link as its description, plus a separate drive event sized to the drive time with no description.
- Check for existing events before creating any, invite other people only when the user asks, and create tour events only after the tour itself is confirmed.

## Follow-up

- In a fast-moving market, offer a recurring check for new matching listings; set one up only with the user's agreement, and state its cadence when you offer it.
- When the user's criteria change, re-run the comparison rather than patching the old shortlist, and say what changed.

## Guardrails

- Preconditions: the area, budget, property needs, and timing are established, with firm requirements separated from preferences, and buy-versus-rent noted before comparing.
- Forbidden: inventing a listing, a price, or a viewing time; presenting an unverified fact without saying so beside its candidate; counting a private tour as arranged before the agent or booking service confirms it; treating a tour confirmation as authorising an offer.
- Stop conditions: portals disagree on price, status, or viewing times and the original listing or agent cannot settle it — stop and report the disagreement; a stale portal entry does not prove a home is available.
- user-escalation: booking a private tour, creating calendar events, and any step toward an offer or purchase need the user's explicit approval first.

## Outputs

- Artefacts: the shortlist — a few homes, each with its listing link, the reason it fits, and its main tradeoff — over deduplicated candidates carrying price or rent, availability status, layout, condition, recurring charges, and location; and, when the user asks, a planned visit day.
- Homes: the conversation with the user; visit events live on the user's calendar (one event per visit titled with the street address, full address as location, listing link as its only description, plus a separate drive event), created only after the tour itself is confirmed.
- Formats: full monthly cost beside headline price, with estimates labelled as estimates and listing facts kept apart from missing information; travel compared as route-service times, not distance.
- Verification: duplicates merged across portals keeping the most complete and recent facts, portal disagreements checked against the original listing or the agent, and existing calendar events checked before any are created.
- Failure output: the named unverified fact beside its candidate — never an invented listing, price, or viewing time.
