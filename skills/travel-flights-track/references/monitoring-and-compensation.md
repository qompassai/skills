# Monitoring lifecycle and compensation — the documented basis

## Authority limits

Monitoring never authorises changing, cancelling, or rebooking a
ticket, contacting a provider, accepting terms, or spending money.
Filing a compensation claim, and any rebooking, needs the user's
explicit approval first. A one-time status check does not create a
watch, a goal, or a tracked item.

## Starting a watch (SKILL.md §"Start monitoring a booked trip")

- Start when the user asks for ongoing updates on a booked flight, or
  when the host hands off a validated booking for an upcoming flight;
  after a host handoff, start without asking. A boarding pass, ticket,
  or confirmation the user shares, and a request such as "tell me if
  my flight is delayed", also authorise monitoring.
- Find the trip's owner before scheduling: reuse a matching existing
  goal, else a matching active tracked item, else create one tracked
  item. Never create a shadow goal, a duplicate tracked item, a travel
  database, or a price-check entry.
- Confirmation references, ticket numbers, and provider identifiers
  stay out of user-visible owner text.

## Job bodies stand alone

Each scheduled job's body is written so it stands alone — the scheduled
worker sees neither this skill nor the conversation. It includes the
owner, the state file location, the exact legs and booked baseline,
the exact commands each run needs, the monitoring rules version and
its per-run check, the comparison and alert rules, the gate-comparison
rule, the deduplication rule, failure handling, cadence changes, and
stop conditions. Each job is read back after creating or updating it.

## Stopping

- Complete or disable monitoring only after the last arrival time has
  passed, or every remaining leg is confirmed cancelled or refunded.
- When a cancellation is confirmed and no replacement exists, mark the
  trip cancelled in its state and stop all of the trip's monitoring
  jobs.
- When a journey ended disrupted, run its compensation check before
  moving past it or stopping the trip.

## Compensation checks (SKILL.md §"Check compensation")

- A journey is the legs of one booking, in order, from one place the
  traveller stays to the next; a connection is inside a journey and a
  stay ends it. Each journey is checked separately.
- Check when a journey ends disrupted — a confirmed airline
  cancellation, a diversion, a missed connection, or an arrival at its
  final destination at least 2 hours 45 minutes late — when the user
  asks whether an airline owes money, compensation, or a refund, and
  for past flights in the travel history when the user asks.
- Legs are identified by flight number, local departure date, and
  airports; where flights actually taken differ from those booked,
  every leg actually flown is supplied, in order.
- A "likely" outcome is presented as likely owed, never guaranteed:
  the airline decides the cause first, and exempt causes such as
  weather or air traffic control can defeat a claim.
- Claims are filed only with the user's approval, through the airline's
  own claim route, and the claim reference is kept with the trip.
