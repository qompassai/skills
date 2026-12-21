# Traveller data handling and booking gates — the documented basis

## Traveller data (SKILL.md §"Start from what is already known")

- The saved travel profile is read before the first search and before
  collecting traveller details. What the user says in the conversation
  takes precedence; the saved preferences used are named so the user
  can correct one.
- A health, accessibility, dietary, or religious need stays out of the
  travel profile.
- A loyalty, trusted-traveller, or redress number belongs in the
  traveller's secure record, referenced by identifier rather than
  copied out. The numbers are never written into task text or answers;
  a traveller reference is passed to any delegated booking step so the
  runtime appends the saved details for it.
- Children are priced by their age on the final travel date; missing
  ages are asked once, not guessed.

## Approval gate

Booking, paying, or cancelling a flight needs the user's exact approval
of the final review — itinerary, travellers, fare brand, total, and
fare rules — first. Searching, merging, and ranking need no approval.

## Booking gates (SKILL.md §"Book through the offer's route")

- Booking follows each trip's route from the merged list: a service
  offer books through that service; an airline's own fare books on the
  airline's website in a visible web session starting from the source's
  booking page; a traveller-booked link is a hand-off, not a booking.
- The final review shows the exact itinerary, traveller count, cabin
  and fare brand, seats, bags, total, the loyalty programme on each
  traveller's booking, any credits or points applied, the amount to be
  charged, and the fare rules.
- A seat is selected, assigned, or paid — three different states:
  assigned only when the seller's confirmation shows it, paid only when
  the receipt does.
- If booking stops for a requote, or the refreshed price is worse than
  approved, stop and get fresh approval.
- The confirmation is the airline's booking reference, the status of
  each ticket, and the amount charged. A hold or pending ticketing is
  not a completed booking.
