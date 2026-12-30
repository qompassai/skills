# Spec
Add GET /notes?cursor=&limit= to the existing app: returns the caller's notes, newest first, page size bounded. Malformed cursors and oversized limits are client errors, not crashes.
