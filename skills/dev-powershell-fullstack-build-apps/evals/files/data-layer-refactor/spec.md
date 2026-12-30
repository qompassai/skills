# Spec

The `DeviceLookup` module's Public cmdlets all call one helper,
`Invoke-Api -Path <string>`, which builds a URI by string glue, sends
a bearer token read from a plaintext variable at the top of the file,
returns the raw JSON response, and ignores HTTP error statuses —
callers parse the JSON themselves and two of them silently show stale
data when the API fails. Refactor the data access to the project shape
without changing the exported cmdlet names or their output objects.
