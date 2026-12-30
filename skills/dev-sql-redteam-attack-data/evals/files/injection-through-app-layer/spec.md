# Spec
Target: staging copy of appdb with canary table probe_canary (rows known). Surfaces: the search endpoint's name parameter, its sort parameter, the notes field stored then re-used by a report query, and PL/pgSQL function app.search_orders(text). Probes run as app_rw.
