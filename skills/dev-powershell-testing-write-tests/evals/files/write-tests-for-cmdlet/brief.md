# Brief

`Get-DeviceRecord -Id <string>` (in the `DeviceLookup` module) returns
one typed device object for a valid id (1–64 chars, alphanumeric and
hyphens), accepts pipeline input, and supports `-WhatIf` in its
companion `Set-DeviceRecord`. Its data access goes through
`Get-DeviceFromApi`, whose recorded response shape is: a hashtable
with `id`, `name`, and `status` on success; a terminating HTTP error
record on failure; an empty result set for an unknown id. Write the
cmdlet's Pester tests.
