# Tool definitions under review (excerpts)

- `wx_station_delete(station_id)`: deletes a station record permanently.
  Currently published with NO annotations. On a downstream outage it
  returns a JSON-RPC protocol error (-32603) with the downstream text.
- `wx_history(place)`: returns every reading ever recorded, unbounded,
  no page size, no maximum, no partial-result marker.
