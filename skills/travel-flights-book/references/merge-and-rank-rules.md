# Merge and rank rules — the documented basis

## One merged list (SKILL.md §"Search all sources, merge once")

- Every flight source the session has runs at once, together with the
  comparison-site read; results merge into one list of trips with their
  booking routes. The traveller sees one list, never one source's
  results alone.
- A seller the user names is searched alone. When no inventory service
  is available, the comparison-site read is the search and its trips
  join the same merge.
- Merge on the real itinerary: the same flights offered by several
  sources are one trip, with each source's price and booking route
  kept. Legs or slices from different offers are never combined into a
  price no one sells; a trip's price is the whole trip for all
  passengers.
- Keep each segment's carrier and flight numbers, the operating carrier
  for codeshares, airport-local departure and arrival times, and the
  source's own duration strings — subtracting airport-local clocks
  across timezones gives wrong durations.
- Recheck a chosen offer before booking; only a fresh check settles the
  price and availability put to the user for approval.

## Currency discipline

The trip's currency is settled before searching: the currency the
traveller named, else the currency of the country they book from. Every
source gets it, and prices are compared only in it.

## Ranking (SKILL.md §"Rank and present")

- Rank by the trip's real cost and fit: total price including the bags
  and seats this trip needs, then travel time, stops, and arrival
  against any deadline the trip sets.
- Present the merged list in recommendation order, with the tradeoff of
  the leading alternative stated in prose.
- Say which sources were searched and name any source that did not
  answer, briefly, without repeating the search to retry it.
