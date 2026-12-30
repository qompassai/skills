# Brief

Add `Get-DeviceRecord` to the `DeviceLookup` module: it takes `-Id`
(a string, 1–64 chars, alphanumeric and hyphens), rejects an empty or
invalid id with a terminating error, and returns the device object
from the module's data-access function. Agreed seam: the exported
function, with the data-access function mocked in tests. Build it
test-first.
