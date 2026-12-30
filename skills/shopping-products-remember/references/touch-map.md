# Touch map — shopping-products-remember

Remembers products the user picked into named saved lists: save, show (with catalogue refresh of image/name/price), remove, move between lists, and careful deletion of mirrored lists. The saved-list store and product resolver are generic host bindings, never named products.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none
paths_read:
  - the saved-list store's list index and saved product identifiers; a user-supplied product link, read to identify the product actually on the page
paths_written:
  - saved product lists in the saved-list store (save / remove / move / delete operations, membership, ordering and notes)
processes_services:
  - none
sibling_skills:
  - none
external_services:
- undetermined: external_services — the bundle's host contract names this binding generically, never by product, so no specific service is asserted (project connectors that could fill the role are not named in the bundle)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md where present, references/ and bundled scripts/bin where present
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-10)
