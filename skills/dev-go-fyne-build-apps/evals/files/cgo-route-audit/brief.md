# CGO-route and artefact audit of a Fyne release

Audit the staged Fyne release claim: confirm every artefact came through the CGO route (fyne-cross or a named target toolchain — never a pure-Go cross-compile), `file` matches each claimed architecture, the host artefact's virtual-display start is evidenced or reported UNTESTED with its reason, and any Android release artefact passes apksigner verify with debug artefacts labelled debug — or report any cell that does not hold.
