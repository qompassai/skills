# Spec — handler tests through the real router

Write tests for the notes HTTP API: POST /notes (201 on a valid
note, 400 on malformed JSON and on unknown fields, 413 past the
4 KiB body bound) and GET /notes/{id} (200, and 404 for a
missing id). Test through httptest against the real router,
table-driven, got/want assertions.
