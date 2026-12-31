# Artefact and smoke audit of a Gin release

Audit the staged Gin release: confirm vet and tests (httptest included) are green from their own runs, templ generate produces no diff, every claimed server artefact builds with CGO_ENABLED=0 and `file` matches (any CGO exception named with its driver and route), and the linux-amd64 artefact's smoke run answers its health and one primary route with bounded SIGTERM shutdown — or report any line that does not hold.
