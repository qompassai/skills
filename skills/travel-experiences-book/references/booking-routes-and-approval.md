# Booking routes and approval — the documented basis

## Approval gate

Booking and paying for an experience needs the user's exact approval of
the experience, date and time, party, and final price first. Searching
and shortlisting need no approval.

## Route selection (SKILL.md §"Book and confirm")

How a pick books depends on its partner, and the search output says
which route applies:

- a partner that books in conversation books through its booking service;
- a partner that books on its own site books on the pick's page there.

## Confirmation gates

- Before paying, refresh the pick's availability and price for the
  chosen date, time, and party, and show a final review of those facts
  and the material terms.
- If the refreshed terms are worse than those approved, stop and get
  fresh approval.
- If the booking result is uncertain, verify the booking state before
  retrying, so the user is not charged twice.
- Return the booking confirmation, the experience, date and time,
  party, and total once the provider confirms them.
- Record the chosen provider and slot with the trip it belongs to, so a
  later change or cancellation starts from the actual booking.
