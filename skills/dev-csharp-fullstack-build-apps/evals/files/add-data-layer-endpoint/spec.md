# Spec
Add `GET /items/{id}`: returns one item by id as a DTO, 404 when absent. Data lives in the existing EF Core context. The id is untrusted input.
