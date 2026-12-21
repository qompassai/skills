# Presentation and map rules — the documented basis

## Answer shape (SKILL.md §"Present a useful choice")

- For the nearest place of a kind, or one fact about one place, answer
  about that place, adding another only when it is closed or does not
  fit. For a recommendation, name two or three places. For a broad
  request, name a few as a starting point.
- Open with one short framing line; each place goes on its own line as
  a bold name followed by a sentence on why it fits. When every named
  place has a comparable average rating, order them highest first.
- The answer is one message with nothing after the map view.

## Map discipline

- Show one map view whenever a chosen place has an identifier and
  coordinates, even for a single named place. Build it from the details
  record for each place — identifier, canonical name, and coordinates
  all from that same record; never infer an identifier or geocode a
  name to fill a gap, and omit any place whose details or coordinates
  are missing.
- Places named in the text come first, in the order named, then other
  relevant returned places that have both identifier and coordinates.
  Present the map view once; do not narrate it.
- The map view carries each place's address, rating, price level, and
  photos, so those, identifiers, and coordinates stay out of the text.
  When named places share a name, add each one's street after its name
  so the text tells them apart.
- If map creation fails, answer without one; do not retry or substitute
  a hand-built map graphic.

## No-map fallback and distances

- When no map view can be shown, give each place's verified address and
  only a link a service returned for it. Never construct a link or
  write your own turn-by-turn directions.
- For directions, travel times, or how far a place is, get the distance
  and time from a routed trip to that place instead of from the place
  map view. A search result's distance-from-search-point figure is
  only rough; give it as a rough distance, if at all, and never turn
  it into a travel time.

## Handoff

Searching and presenting are free. No place is booked, held, or paid
for under this skill; a reservation request passes the place and the
user's constraints to the restaurant-reservation workflow for a
restaurant, or to the relevant booking workflow otherwise.
