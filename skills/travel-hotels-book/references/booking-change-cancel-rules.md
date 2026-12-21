# Booking, change, and cancel rules — the documented basis

## Approval gate

Searching and comparing need no approval. Booking, rebooking, changing,
or cancelling a stay each need the user's explicit approval for that
exact stay, rate, and terms first. Guest identity and payment details
are collected only after the user has chosen a rate shown with its
total and terms.

## Booking (SKILL.md §"Book the chosen stay")

- Book with the seller of the verified rate, through the seller booking
  route. A seller or payment method the user chose deliberately is
  respected; the tradeoff is explained instead of switching either
  silently.
- When the user wants a brand's elite benefits or points, book on the
  brand's own site so the stay earns them, with the saved guest's
  loyalty details applied.
- The final review shows the property and address, dates, occupancy,
  the exact room and rate, the full total, payment timing, any deposit
  or card hold, inclusions, benefits, and the cancellation deadline
  with its timezone. The rate is refreshed first; if the refresh
  worsens the terms, stop and review the change with the user before
  any approval.
- A structured in-conversation checkout is used only when fresh
  provider data marks that exact rate eligible for it; otherwise the
  booking continues on the seller's own site. Property, room, or terms
  are never switched to force a particular checkout route.
- After booking, confirm with the room, the amount still due at the
  property, and the cancellation deadline.

## Change or cancel (SKILL.md §"Change or cancel a stay")

- Change or cancel only through the seller that issued the booking;
  the seller and confirmation number come from the user or the
  confirmation message first.
- Use the seller's structured service when it can make the change;
  otherwise the seller's own website. If that site blocks the available
  web session, ask once about using the user's own web session; if
  there is none or the user declines, hand over the confirmation number
  and point to the seller's app or help centre.
- When the seller cannot move a booking to new dates, book the new stay
  first under its own approval, and cancel the old one only after the
  new booking is confirmed, under its own separate approval.
