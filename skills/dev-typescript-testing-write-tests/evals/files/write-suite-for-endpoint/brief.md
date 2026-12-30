# Brief
POST /notes creates a note: title required, at most TITLE_MAX characters; body optional. Returns 201 with the note, 400 on an invalid payload, 409 on an exact duplicate submission.
